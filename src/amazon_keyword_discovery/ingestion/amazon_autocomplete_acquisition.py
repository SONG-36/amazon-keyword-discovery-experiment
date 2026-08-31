"""Acquire Amazon Autocomplete responses from SerpApi into run-owned snapshots."""

from collections.abc import Callable
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from amazon_keyword_discovery.ingestion.amazon_autocomplete_adapter import (
    adapt_amazon_autocomplete,
)
from amazon_keyword_discovery.ingestion.raw_json_reader import read_json
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)

SERPAPI_SEARCH_ENDPOINT = "https://serpapi.com/search.json"
_MARKET_TO_AMAZON_DOMAIN = {"US": "amazon.com"}


@dataclass(frozen=True)
class AmazonAutocompleteRequest:
    """A credential-free provider request description."""

    endpoint: str
    parameters: dict[str, str]


@dataclass(frozen=True)
class AmazonAutocompleteHttpResponse:
    """The HTTP facts needed before persisting the original response body."""

    status_code: int
    body: bytes


@dataclass(frozen=True)
class AmazonAutocompleteAcquisitionResult:
    """Identifiers and integrity facts produced by one live acquisition."""

    run_id: str
    acquisition_unit_id: str
    snapshot_id: str
    raw_reference: str
    http_status_code: int
    content_size_bytes: int
    content_sha256: str
    status: str
    occurrence_count: int


class AmazonAutocompleteRequestError(RuntimeError):
    """Report a provider transport failure without exposing credential-bearing URLs."""

    def __init__(self, message: str, *, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


AmazonAutocompleteFetcher = Callable[
    [AmazonAutocompleteRequest, str, float],
    AmazonAutocompleteHttpResponse,
]


def build_amazon_autocomplete_request(
    *,
    product_seed: str,
    market: str,
) -> AmazonAutocompleteRequest:
    """Build the evidenced SerpApi request parameters without authentication data."""
    if not product_seed:
        raise ValueError("product_seed must not be empty")
    try:
        amazon_domain = _MARKET_TO_AMAZON_DOMAIN[market]
    except KeyError:
        raise ValueError(f"unsupported market for Amazon Autocomplete: {market!r}") from None

    return AmazonAutocompleteRequest(
        endpoint=SERPAPI_SEARCH_ENDPOINT,
        parameters={
            "engine": "amazon_autocomplete",
            "k": product_seed,
            "amazon_domain": amazon_domain,
        },
    )


def fetch_amazon_autocomplete(
    request: AmazonAutocompleteRequest,
    api_key: str,
    timeout_seconds: float,
) -> AmazonAutocompleteHttpResponse:
    """Execute one SerpApi request and return the untouched HTTP response bytes."""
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
            return AmazonAutocompleteHttpResponse(
                status_code=response.status,
                body=response.read(),
            )
    except HTTPError as error:
        raise AmazonAutocompleteRequestError(
            f"Amazon Autocomplete provider returned HTTP {error.code}",
            status_code=error.code,
        ) from None
    except (URLError, TimeoutError):
        raise AmazonAutocompleteRequestError(
            "Amazon Autocomplete provider transport failed"
        ) from None


def acquire_amazon_autocomplete(
    store: FilesystemResearchRunStore,
    *,
    run_id: str,
    api_key: str,
    timeout_seconds: float = 30.0,
    fetcher: AmazonAutocompleteFetcher = fetch_amazon_autocomplete,
) -> AmazonAutocompleteAcquisitionResult:
    """Acquire and persist one response using the Product Seed and market on a Run."""
    run = store.load_run(run_id)
    request = build_amazon_autocomplete_request(
        product_seed=run.product_seed,
        market=run.market,
    )
    acquisition = store.create_acquisition_unit(
        run_id=run.run_id,
        platform="AMAZON",
        source="SERPAPI",
        capability="AMAZON_AUTOCOMPLETE",
        request_context={
            "endpoint": request.endpoint,
            "engine": request.parameters["engine"],
            "query": request.parameters["k"],
            "market": run.market,
            "amazon_domain": request.parameters["amazon_domain"],
        },
    )

    try:
        response = fetcher(request, api_key, timeout_seconds)
        if not 200 <= response.status_code < 300:
            raise AmazonAutocompleteRequestError(
                f"Amazon Autocomplete provider returned HTTP {response.status_code}",
                status_code=response.status_code,
            )
        snapshot = store.save_raw_snapshot(
            run_id=run.run_id,
            acquisition_unit_id=acquisition.acquisition_unit_id,
            body=response.body,
        )
        raw_path = store.locate_raw_snapshot(snapshot.raw_reference)
        occurrences = adapt_amazon_autocomplete(
            read_json(raw_path),
            raw_reference=snapshot.raw_reference,
        )
        outcome_status = "EMPTY" if not occurrences else "SUCCESS"
        store.record_acquisition_outcome(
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
                    if isinstance(error, AmazonAutocompleteRequestError)
                    else None
                ),
                failure_context={"error_type": type(error).__name__},
            )
        raise

    return AmazonAutocompleteAcquisitionResult(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        snapshot_id=snapshot.snapshot_id,
        raw_reference=snapshot.raw_reference,
        http_status_code=response.status_code,
        content_size_bytes=snapshot.content_size_bytes,
        content_sha256=snapshot.content_sha256,
        status=outcome_status,
        occurrence_count=len(occurrences),
    )
