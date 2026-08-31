"""Acquire TikTok TT-15 responses from Scrape Creators into run-owned assets."""

from collections.abc import Callable
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from amazon_keyword_discovery.evidence.evidence_batch_store import (
    FilesystemEvidenceBatchStore,
)
from amazon_keyword_discovery.evidence.tiktok_search_suggestions_mapper import (
    map_tiktok_search_suggestions_evidence,
)
from amazon_keyword_discovery.ingestion.raw_json_reader import read_json
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)
from amazon_keyword_discovery.ingestion.tiktok_search_suggestions_adapter import (
    adapt_tiktok_search_suggestions,
)

SCRAPE_CREATORS_ENDPOINT = (
    "https://api.scrapecreators.com/v1/tiktok/search/suggestions"
)


@dataclass(frozen=True)
class TikTokSearchSuggestionsRequest:
    """A credential-free provider request description."""

    endpoint: str
    parameters: dict[str, str]


@dataclass(frozen=True)
class TikTokSearchSuggestionsHttpResponse:
    """The HTTP facts needed before persisting the original response body."""

    status_code: int
    body: bytes


@dataclass(frozen=True)
class TikTokSearchSuggestionsAcquisitionResult:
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


class TikTokSearchSuggestionsRequestError(RuntimeError):
    """Report a provider transport failure without exposing credentials."""

    def __init__(self, message: str, *, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


TikTokSearchSuggestionsFetcher = Callable[
    [TikTokSearchSuggestionsRequest, str, float],
    TikTokSearchSuggestionsHttpResponse,
]


def build_tiktok_search_suggestions_request(
    *,
    product_seed: str,
    market: str,
) -> TikTokSearchSuggestionsRequest:
    """Build TT-15 without inventing an unsupported provider market control."""
    if not product_seed:
        raise ValueError("product_seed must not be empty")
    if not market:
        raise ValueError("market must not be empty")
    return TikTokSearchSuggestionsRequest(
        endpoint=SCRAPE_CREATORS_ENDPOINT,
        parameters={"query": product_seed},
    )


def fetch_tiktok_search_suggestions(
    request: TikTokSearchSuggestionsRequest,
    api_key: str,
    timeout_seconds: float,
) -> TikTokSearchSuggestionsHttpResponse:
    """Execute one Scrape Creators request and return untouched response bytes."""
    if not api_key:
        raise ValueError("api_key must not be empty")

    query = urlencode(request.parameters)
    http_request = Request(
        f"{request.endpoint}?{query}",
        headers={"Accept": "application/json", "x-api-key": api_key},
        method="GET",
    )
    try:
        with urlopen(http_request, timeout=timeout_seconds) as response:
            return TikTokSearchSuggestionsHttpResponse(
                status_code=response.status,
                body=response.read(),
            )
    except HTTPError as error:
        raise TikTokSearchSuggestionsRequestError(
            f"TikTok TT-15 provider returned HTTP {error.code}",
            status_code=error.code,
        ) from None
    except (URLError, TimeoutError):
        raise TikTokSearchSuggestionsRequestError(
            "TikTok TT-15 provider transport failed"
        ) from None


def acquire_tiktok_search_suggestions(
    store: FilesystemResearchRunStore,
    *,
    run_id: str,
    api_key: str,
    timeout_seconds: float = 30.0,
    fetcher: TikTokSearchSuggestionsFetcher = fetch_tiktok_search_suggestions,
) -> TikTokSearchSuggestionsAcquisitionResult:
    """Persist Raw first, reopen it, then adapt, map and persist Evidence."""
    run = store.load_run(run_id)
    request = build_tiktok_search_suggestions_request(
        product_seed=run.product_seed,
        market=run.market,
    )
    acquisition = store.create_acquisition_unit(
        run_id=run.run_id,
        platform="TIKTOK",
        source="SCRAPE_CREATORS",
        capability="TIKTOK_SEARCH_SUGGESTIONS",
        request_context={
            "endpoint": request.endpoint,
            "query": request.parameters["query"],
            "research_market": run.market,
        },
    )

    try:
        response = fetcher(request, api_key, timeout_seconds)
        if not 200 <= response.status_code < 300:
            raise TikTokSearchSuggestionsRequestError(
                f"TikTok TT-15 provider returned HTTP {response.status_code}",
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
        occurrences = adapt_tiktok_search_suggestions(
            read_json(raw_path),
            raw_reference=reopened_snapshot.raw_reference,
        )
        evidence = map_tiktok_search_suggestions_evidence(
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
                    if isinstance(error, TikTokSearchSuggestionsRequestError)
                    else None
                ),
                failure_context={"error_type": type(error).__name__},
            )
        raise

    return TikTokSearchSuggestionsAcquisitionResult(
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
