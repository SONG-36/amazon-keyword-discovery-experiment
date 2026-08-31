from pathlib import Path

import pytest

from amazon_keyword_discovery.evidence.evidence_batch_store import (
    FilesystemEvidenceBatchStore,
)
from amazon_keyword_discovery.ingestion.google_autocomplete_acquisition import (
    GoogleAutocompleteHttpResponse,
    GoogleAutocompleteRequest,
    GoogleAutocompleteRequestError,
    acquire_google_autocomplete,
    build_google_autocomplete_request,
)
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)
from amazon_keyword_discovery.ingestion.tiktok_search_suggestions_acquisition import (
    TikTokSearchSuggestionsHttpResponse,
    TikTokSearchSuggestionsRequest,
    TikTokSearchSuggestionsRequestError,
    acquire_tiktok_search_suggestions,
    build_tiktok_search_suggestions_request,
)


def _assert_secret_not_persisted(runtime_root: Path, secret: str) -> None:
    secret_bytes = secret.encode()
    for path in runtime_root.rglob("*"):
        if path.is_file():
            assert secret_bytes not in path.read_bytes()


def test_google_request_uses_product_seed_and_supported_localization() -> None:
    request = build_google_autocomplete_request(
        product_seed="Portable Carpet Cleaner",
        market="US",
    )

    assert request.endpoint == "https://serpapi.com/search.json"
    assert request.parameters == {
        "engine": "google_autocomplete",
        "q": "Portable Carpet Cleaner",
        "gl": "us",
        "hl": "en",
    }
    assert "api_key" not in request.parameters


def test_google_request_rejects_unmapped_market() -> None:
    with pytest.raises(ValueError, match="unsupported market"):
        build_google_autocomplete_request(product_seed="Steam Cleaner", market="GB")


def test_tiktok_request_does_not_invent_provider_market_control() -> None:
    request = build_tiktok_search_suggestions_request(
        product_seed="Portable Carpet Cleaner",
        market="US",
    )

    assert request.endpoint == (
        "https://api.scrapecreators.com/v1/tiktok/search/suggestions"
    )
    assert request.parameters == {"query": "Portable Carpet Cleaner"}
    assert "market" not in request.parameters
    assert "region" not in request.parameters


def test_google_acquisition_is_raw_first_and_persists_common_evidence(
    tmp_path: Path,
) -> None:
    runtime_root = tmp_path / "runtime"
    store = FilesystemResearchRunStore(runtime_root)
    run = store.create_run(product_seed="Portable Carpet Cleaner", market="US")
    body = (
        b'{"search_parameters":{"engine":"google_autocomplete",'
        b'"q":"Portable Carpet Cleaner","gl":"us","hl":"en"},'
        b'"suggestions":[{"value":" Portable Carpet Cleaner Rental ",'
        b'"type":"QUERY","relevance":700}]}'
    )
    secret = "GOOGLE_TEST_CREDENTIAL_MUST_NOT_PERSIST"

    def fake_fetcher(
        request: GoogleAutocompleteRequest,
        api_key: str,
        timeout_seconds: float,
    ) -> GoogleAutocompleteHttpResponse:
        assert request.parameters["q"] == "Portable Carpet Cleaner"
        assert api_key == secret
        assert timeout_seconds == 12.0
        return GoogleAutocompleteHttpResponse(status_code=200, body=body)

    result = acquire_google_autocomplete(
        store,
        run_id=run.run_id,
        api_key=secret,
        timeout_seconds=12.0,
        fetcher=fake_fetcher,
    )

    reopened_store = FilesystemResearchRunStore(runtime_root)
    acquisition = reopened_store.load_acquisition_unit(
        run.run_id,
        result.acquisition_unit_id,
    )
    snapshot = reopened_store.load_raw_snapshot(
        run.run_id,
        result.acquisition_unit_id,
        result.snapshot_id,
    )
    batch = FilesystemEvidenceBatchStore(reopened_store).load_batch(
        result.evidence_reference
    )

    assert reopened_store.locate_raw_snapshot(snapshot.raw_reference).read_bytes() == body
    assert result.status == "SUCCESS"
    assert result.occurrence_count == result.evidence_count == 1
    assert acquisition.status == "SUCCESS"
    assert acquisition.request_context == {
        "endpoint": "https://serpapi.com/search.json",
        "engine": "google_autocomplete",
        "query": "Portable Carpet Cleaner",
        "research_market": "US",
        "gl": "us",
        "hl": "en",
    }
    assert batch.records[0].original_text == " Portable Carpet Cleaner Rental "
    assert batch.records[0].evidence_type == "SEARCH_SUGGESTION"
    assert batch.records[0].query_context == "Portable Carpet Cleaner"
    _assert_secret_not_persisted(runtime_root, secret)


def test_tiktok_acquisition_uses_request_provenance_and_persists_evidence(
    tmp_path: Path,
) -> None:
    runtime_root = tmp_path / "runtime"
    store = FilesystemResearchRunStore(runtime_root)
    run = store.create_run(product_seed="Portable Carpet Cleaner", market="US")
    body = (
        b'{"success":true,"suggestions":[{"text":"carpet cleaner machine",'
        b'"language":"en","position":0,"score":0.0125}]}'
    )
    secret = "TIKTOK_TEST_CREDENTIAL_MUST_NOT_PERSIST"

    def fake_fetcher(
        request: TikTokSearchSuggestionsRequest,
        api_key: str,
        timeout_seconds: float,
    ) -> TikTokSearchSuggestionsHttpResponse:
        assert request.parameters == {"query": "Portable Carpet Cleaner"}
        assert api_key == secret
        assert timeout_seconds == 12.0
        return TikTokSearchSuggestionsHttpResponse(status_code=200, body=body)

    result = acquire_tiktok_search_suggestions(
        store,
        run_id=run.run_id,
        api_key=secret,
        timeout_seconds=12.0,
        fetcher=fake_fetcher,
    )

    reopened_store = FilesystemResearchRunStore(runtime_root)
    acquisition = reopened_store.load_acquisition_unit(
        run.run_id,
        result.acquisition_unit_id,
    )
    snapshot = reopened_store.load_raw_snapshot(
        run.run_id,
        result.acquisition_unit_id,
        result.snapshot_id,
    )
    batch = FilesystemEvidenceBatchStore(reopened_store).load_batch(
        result.evidence_reference
    )

    assert reopened_store.locate_raw_snapshot(snapshot.raw_reference).read_bytes() == body
    assert result.status == "SUCCESS"
    assert result.occurrence_count == result.evidence_count == 1
    assert acquisition.request_context == {
        "endpoint": "https://api.scrapecreators.com/v1/tiktok/search/suggestions",
        "query": "Portable Carpet Cleaner",
        "research_market": "US",
    }
    assert "region" not in acquisition.request_context
    assert batch.records[0].original_text == "carpet cleaner machine"
    assert batch.records[0].query_context == "Portable Carpet Cleaner"
    assert batch.records[0].source_path == "$.suggestions[0].text"
    _assert_secret_not_persisted(runtime_root, secret)


@pytest.mark.parametrize("provider", ["google", "tiktok"])
def test_provider_failure_isolated_without_snapshot_or_evidence(
    tmp_path: Path,
    provider: str,
) -> None:
    store = FilesystemResearchRunStore(tmp_path / "runtime")
    run = store.create_run(product_seed="Electric Foam Sprayer", market="US")

    if provider == "google":

        def google_fetcher(
            request: GoogleAutocompleteRequest,
            api_key: str,
            timeout_seconds: float,
        ) -> GoogleAutocompleteHttpResponse:
            return GoogleAutocompleteHttpResponse(status_code=503, body=b"unavailable")

        with pytest.raises(GoogleAutocompleteRequestError, match="HTTP 503"):
            acquire_google_autocomplete(
                store,
                run_id=run.run_id,
                api_key="TEST_ONLY",
                fetcher=google_fetcher,
            )
    else:

        def tiktok_fetcher(
            request: TikTokSearchSuggestionsRequest,
            api_key: str,
            timeout_seconds: float,
        ) -> TikTokSearchSuggestionsHttpResponse:
            return TikTokSearchSuggestionsHttpResponse(status_code=503, body=b"unavailable")

        with pytest.raises(TikTokSearchSuggestionsRequestError, match="HTTP 503"):
            acquire_tiktok_search_suggestions(
                store,
                run_id=run.run_id,
                api_key="TEST_ONLY",
                fetcher=tiktok_fetcher,
            )

    acquisition = store.list_acquisition_units(run.run_id)[0]
    assert acquisition.status == "FAILED"
    assert acquisition.http_status_code == 503
    assert acquisition.record_count is None
    assert store.list_raw_snapshots(run.run_id, acquisition.acquisition_unit_id) == ()
    assert not (store.runtime_root / run.run_id / "evidence").exists()
