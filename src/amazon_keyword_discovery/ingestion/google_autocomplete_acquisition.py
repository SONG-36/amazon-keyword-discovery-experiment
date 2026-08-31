"""Acquire Google Autocomplete responses from SerpApi into run-owned assets."""

from collections.abc import Callable
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from amazon_keyword_discovery.evidence.evidence_batch_store import (
    FilesystemEvidenceBatchStore,
)
from amazon_keyword_discovery.evidence.google_autocomplete_mapper import (
    map_google_autocomplete_evidence,
)
from amazon_keyword_discovery.ingestion.google_autocomplete_adapter import (
    adapt_google_autocomplete,
)
from amazon_keyword_discovery.ingestion.raw_json_reader import read_json
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)

SERPAPI_SEARCH_ENDPOINT = "https://serpapi.com/search.json"
_MARKET_TO_GOOGLE_CONTEXT = {"US": {"gl": "us", "hl": "en"}}


@dataclass(frozen=True)
class GoogleAutocompleteRequest:
    """A credential-free provider request description."""

    endpoint: str
    parameters: dict[str, str]


@dataclass(frozen=True)
class GoogleAutocompleteHttpResponse:
    """The HTTP facts needed before persisting the original response body."""

    status_code: int
    body: bytes


@dataclass(frozen=True)
class GoogleAutocompleteAcquisitionResult:
    """Lineage and integrity facts produced by one live acquisition."""

    run_id: str
    acquisition_unit_id: str
    snapshot_id: str
    raw_reference: str
    evidence_reference: str
    http_status_code: int
    content_size_bytes: int
    content_sha256: str
    status: str
    occurrence_count: int
    evidence_count: int


class GoogleAutocompleteRequestError(RuntimeError):
    """Report a provider transport failure without exposing credentials."""

    def __init__(self, message: str, *, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


GoogleAutocompleteFetcher = Callable[
    [GoogleAutocompleteRequest, str, float],
    GoogleAutocompleteHttpResponse,
]


def build_google_autocomplete_request(
    *,
    product_seed: str,
    market: str,
) -> GoogleAutocompleteRequest:
    """Build the evidenced SerpApi request without authentication data."""
    if not product_seed:
        raise ValueError("product_seed must not be empty")
    try:
        localization = _MARKET_TO_GOOGLE_CONTEXT[market]
    except KeyError:
        raise ValueError(f"unsupported market for Google Autocomplete: {market!r}") from None

    return GoogleAutocompleteRequest(
        endpoint=SERPAPI_SEARCH_ENDPOINT,
        parameters={
            "engine": "google_autocomplete",
            "q": product_seed,
            "gl": localization["gl"],
            "hl": localization["hl"],
        },
    )


def fetch_google_autocomplete(
    request: GoogleAutocompleteRequest,
    api_key: str,
    timeout_seconds: float,
) -> GoogleAutocompleteHttpResponse:
    """Execute one SerpApi request and return untouched response bytes."""
    if not api_key:
        raise ValueError("api_key must not be empty")

    query = urlencode({**request.parameters, "api_key": api_key})
    http_request = Request(
        f"{request.endpoint}?{query}",
        headers={"Accept": "application/json"},
        method="GET",
    )
    try:
        with urlopen(http_request, timeout=timeout_seconds) as response:
            return GoogleAutocompleteHttpResponse(
                status_code=response.status,
                body=response.read(),
            )
    except HTTPError as error:
        raise GoogleAutocompleteRequestError(
            f"Google Autocomplete provider returned HTTP {error.code}",
            status_code=error.code,
        ) from None
    except (URLError, TimeoutError):
        raise GoogleAutocompleteRequestError(
            "Google Autocomplete provider transport failed"
        ) from None


def acquire_google_autocomplete(
    store: FilesystemResearchRunStore,
    *,
    run_id: str,
    api_key: str,
    timeout_seconds: float = 30.0,
    fetcher: GoogleAutocompleteFetcher = fetch_google_autocomplete,
) -> GoogleAutocompleteAcquisitionResult:
    """Persist Raw first, reopen it, then adapt, map and persist Evidence."""
    run = store.load_run(run_id)
    request = build_google_autocomplete_request(
        product_seed=run.product_seed,
        market=run.market,
    )
    acquisition = store.create_acquisition_unit(
        run_id=run.run_id,
        platform="GOOGLE",
        source="SERPAPI",
        capability="GOOGLE_AUTOCOMPLETE",
        request_context={
            "endpoint": request.endpoint,
            "engine": request.parameters["engine"],
            "query": request.parameters["q"],
            "research_market": run.market,
            "gl": request.parameters["gl"],
            "hl": request.parameters["hl"],
        },
    )

    try:
        response = fetcher(request, api_key, timeout_seconds)
        if not 200 <= response.status_code < 300:
            raise GoogleAutocompleteRequestError(
                f"Google Autocomplete provider returned HTTP {response.status_code}",
                status_code=response.status_code,
            )
        snapshot = store.save_raw_snapshot(
            run_id=run.run_id,
            acquisition_unit_id=acquisition.acquisition_unit_id,
            body=response.body,
        )

        reopened_store = FilesystemResearchRunStore(store.runtime_root)
        reopened_run = reopened_store.load_run(run.run_id)
        reopened_acquisition = reopened_store.load_acquisition_unit(
            run.run_id,
            acquisition.acquisition_unit_id,
        )
        reopened_snapshot = reopened_store.load_raw_snapshot(
            run.run_id,
            acquisition.acquisition_unit_id,
            snapshot.snapshot_id,
        )
        raw_path = reopened_store.locate_raw_snapshot(reopened_snapshot.raw_reference)
        occurrences = adapt_google_autocomplete(
            read_json(raw_path),
            raw_reference=reopened_snapshot.raw_reference,
        )
        evidence = map_google_autocomplete_evidence(
            occurrences,
            run=reopened_run,
            acquisition=reopened_acquisition,
            snapshot=reopened_snapshot,
        )
        batch = FilesystemEvidenceBatchStore(reopened_store).save_batch(
            run_id=run.run_id,
            acquisition_unit_id=acquisition.acquisition_unit_id,
            snapshot_id=snapshot.snapshot_id,
            records=evidence,
        )
        outcome_status = "EMPTY" if not occurrences else "SUCCESS"
        reopened_store.record_acquisition_outcome(
            run_id=run.run_id,
            acquisition_unit_id=acquisition.acquisition_unit_id,
            status=outcome_status,
            http_status_code=response.status_code,
            record_count=len(occurrences),
        )
    except Exception as error:
        current = store.load_acquisition_unit(
            run.run_id,
            acquisition.acquisition_unit_id,
        )
        if current.status == "CREATED":
            store.record_acquisition_outcome(
                run_id=run.run_id,
                acquisition_unit_id=acquisition.acquisition_unit_id,
                status="FAILED",
                http_status_code=(
                    error.status_code
                    if isinstance(error, GoogleAutocompleteRequestError)
                    else None
                ),
                failure_context={"error_type": type(error).__name__},
            )
        raise

    return GoogleAutocompleteAcquisitionResult(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        snapshot_id=snapshot.snapshot_id,
        raw_reference=snapshot.raw_reference,
        evidence_reference=batch.evidence_reference,
        http_status_code=response.status_code,
        content_size_bytes=snapshot.content_size_bytes,
        content_sha256=snapshot.content_sha256,
        status=outcome_status,
        occurrence_count=len(occurrences),
        evidence_count=len(evidence),
    )
