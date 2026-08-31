from pathlib import Path
from urllib.error import HTTPError

import pytest

from amazon_keyword_discovery.ingestion.amazon_autocomplete_acquisition import (
    AmazonAutocompleteHttpResponse,
    AmazonAutocompleteRequest,
    AmazonAutocompleteRequestError,
    acquire_amazon_autocomplete,
    build_amazon_autocomplete_request,
    fetch_amazon_autocomplete,
)
from amazon_keyword_discovery.ingestion.amazon_autocomplete_adapter import (
    adapt_amazon_autocomplete,
)
from amazon_keyword_discovery.ingestion.raw_json_reader import read_json
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)


def test_build_request_uses_product_seed_and_provisional_market_mapping() -> None:
    request = build_amazon_autocomplete_request(
        product_seed="Portable Carpet Cleaner",
        market="US",
    )

    assert request.endpoint == "https://serpapi.com/search.json"
    assert request.parameters == {
        "engine": "amazon_autocomplete",
        "k": "Portable Carpet Cleaner",
        "amazon_domain": "amazon.com",
    }
    assert "api_key" not in request.parameters


def test_build_request_rejects_unmapped_market() -> None:
    with pytest.raises(ValueError, match="unsupported market"):
        build_amazon_autocomplete_request(
            product_seed="Electric Foam Sprayer",
            market="GB",
        )


def test_acquisition_persists_original_response_and_sanitized_context(
    tmp_path: Path,
) -> None:
    runtime_root = tmp_path / "runs"
    store = FilesystemResearchRunStore(runtime_root)
    run = store.create_run(product_seed="Portable Carpet Cleaner", market="US")
    body = (
        b'{"search_parameters":{"engine":"amazon_autocomplete",'
        b'"k":"Portable Carpet Cleaner","amazon_domain":"amazon.com"},'
        b'"suggestions":[{"value":"portable carpet cleaner machine",'
        b'"type":"KEYWORD"}]}'
    )
    secret_sentinel = "TEST_CREDENTIAL_MUST_NOT_PERSIST"

    def fake_fetcher(
        request: AmazonAutocompleteRequest,
        api_key: str,
        timeout_seconds: float,
    ) -> AmazonAutocompleteHttpResponse:
        assert request.parameters["k"] == "Portable Carpet Cleaner"
        assert api_key == secret_sentinel
        assert timeout_seconds == 12.0
        return AmazonAutocompleteHttpResponse(status_code=200, body=body)

    result = acquire_amazon_autocomplete(
        store,
        run_id=run.run_id,
        api_key=secret_sentinel,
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
    acquisition_metadata_path = (
        runtime_root
        / run.run_id
        / "acquisitions"
        / result.acquisition_unit_id
        / "acquisition.json"
    )
    raw_path = reopened_store.locate_raw_snapshot(snapshot.raw_reference)
    occurrences = adapt_amazon_autocomplete(
        read_json(raw_path),
        raw_reference=snapshot.raw_reference,
    )

    assert raw_path.read_bytes() == body
    assert result.http_status_code == 200
    assert result.status == "SUCCESS"
    assert result.occurrence_count == 1
    assert acquisition.status == "SUCCESS"
    assert acquisition.http_status_code == 200
    assert acquisition.record_count == 1
    assert acquisition.completed_at
    assert acquisition.request_context == {
        "endpoint": "https://serpapi.com/search.json",
        "engine": "amazon_autocomplete",
        "query": "Portable Carpet Cleaner",
        "market": "US",
        "amazon_domain": "amazon.com",
    }
    assert secret_sentinel not in acquisition_metadata_path.read_text(encoding="utf-8")
    assert len(occurrences) == 1
    assert occurrences[0].original_text == "portable carpet cleaner machine"
    assert occurrences[0].raw_reference == snapshot.raw_reference


def test_acquisition_propagates_provider_error_without_creating_snapshot(
    tmp_path: Path,
) -> None:
    store = FilesystemResearchRunStore(tmp_path / "runs")
    run = store.create_run(product_seed="Electric Foam Sprayer", market="US")

    def failing_fetcher(
        request: AmazonAutocompleteRequest,
        api_key: str,
        timeout_seconds: float,
    ) -> AmazonAutocompleteHttpResponse:
        raise AmazonAutocompleteRequestError("provider failure")

    with pytest.raises(AmazonAutocompleteRequestError, match="provider failure"):
        acquire_amazon_autocomplete(
            store,
            run_id=run.run_id,
            api_key="TEST_ONLY_CREDENTIAL",
            fetcher=failing_fetcher,
        )

    acquisition_directories = list(
        (store.runtime_root / run.run_id / "acquisitions").iterdir()
    )
    assert len(acquisition_directories) == 1
    assert list((acquisition_directories[0] / "snapshots").iterdir()) == []
    failed = store.list_acquisition_units(run.run_id)[0]
    assert failed.status == "FAILED"
    assert failed.record_count is None
    assert failed.failure_context == {
        "error_type": "AmazonAutocompleteRequestError"
    }


def test_http_error_does_not_expose_credential(monkeypatch: pytest.MonkeyPatch) -> None:
    credential = "TEST_CREDENTIAL_MUST_STAY_PRIVATE"
    request = build_amazon_autocomplete_request(product_seed="Steam Cleaner", market="US")

    def failing_urlopen(http_request: object, timeout: float) -> object:
        raise HTTPError(
            url=f"https://serpapi.com/search.json?api_key={credential}",
            code=401,
            msg="Unauthorized",
            hdrs=None,
            fp=None,
        )

    monkeypatch.setattr(
        "amazon_keyword_discovery.ingestion.amazon_autocomplete_acquisition.urlopen",
        failing_urlopen,
    )

    with pytest.raises(AmazonAutocompleteRequestError) as captured:
        fetch_amazon_autocomplete(request, credential, 5.0)

    assert "HTTP 401" in str(captured.value)
    assert credential not in str(captured.value)
