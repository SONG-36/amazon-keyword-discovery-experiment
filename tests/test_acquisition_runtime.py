from pathlib import Path

import pytest

from amazon_keyword_discovery.ingestion.amazon_autocomplete_acquisition import (
    AmazonAutocompleteHttpResponse,
    AmazonAutocompleteRequest,
    AmazonAutocompleteRequestError,
    acquire_amazon_autocomplete,
)
from amazon_keyword_discovery.ingestion.amazon_autocomplete_adapter import (
    adapt_amazon_autocomplete,
)
from amazon_keyword_discovery.ingestion.raw_json_reader import read_json
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
    derive_source_coverage,
)


def _response_body(*, suggestions: bytes) -> bytes:
    return (
        b'{"search_parameters":{"engine":"amazon_autocomplete",'
        b'"k":"Electric Foam Sprayer","amazon_domain":"amazon.com"},'
        b'"suggestions":' + suggestions + b"}"
    )


def test_success_and_failure_are_isolated_and_reopen_as_partial_coverage(
    tmp_path: Path,
) -> None:
    runtime_root = tmp_path / "runs"
    store = FilesystemResearchRunStore(runtime_root)
    run = store.create_run(product_seed="Electric Foam Sprayer", market="US")
    successful_body = _response_body(
        suggestions=b'[{"value":"electric foam sprayer","type":"KEYWORD"}]'
    )

    def successful_fetcher(
        request: AmazonAutocompleteRequest,
        api_key: str,
        timeout_seconds: float,
    ) -> AmazonAutocompleteHttpResponse:
        return AmazonAutocompleteHttpResponse(status_code=200, body=successful_body)

    successful_result = acquire_amazon_autocomplete(
        store,
        run_id=run.run_id,
        api_key="TEST_ONLY_CREDENTIAL",
        fetcher=successful_fetcher,
    )

    def failing_fetcher(
        request: AmazonAutocompleteRequest,
        api_key: str,
        timeout_seconds: float,
    ) -> AmazonAutocompleteHttpResponse:
        raise AmazonAutocompleteRequestError("safe provider failure", status_code=503)

    with pytest.raises(AmazonAutocompleteRequestError):
        acquire_amazon_autocomplete(
            store,
            run_id=run.run_id,
            api_key="TEST_ONLY_CREDENTIAL",
            fetcher=failing_fetcher,
        )

    reopened = FilesystemResearchRunStore(runtime_root)
    acquisitions = reopened.list_acquisition_units(run.run_id)
    by_status = {acquisition.status: acquisition for acquisition in acquisitions}
    successful_snapshots = reopened.list_raw_snapshots(
        run.run_id,
        by_status["SUCCESS"].acquisition_unit_id,
    )
    failed_snapshots = reopened.list_raw_snapshots(
        run.run_id,
        by_status["FAILED"].acquisition_unit_id,
    )

    assert {acquisition.status for acquisition in acquisitions} == {"SUCCESS", "FAILED"}
    assert derive_source_coverage(acquisitions) == "PARTIAL"
    assert len(successful_snapshots) == 1
    assert successful_snapshots[0].snapshot_id == successful_result.snapshot_id
    assert reopened.locate_raw_snapshot(successful_result.raw_reference).read_bytes() == (
        successful_body
    )
    assert failed_snapshots == ()
    assert by_status["FAILED"].http_status_code == 503
    assert by_status["FAILED"].failure_context == {
        "error_type": "AmazonAutocompleteRequestError"
    }


def test_valid_empty_response_is_persisted_as_empty_not_failed(tmp_path: Path) -> None:
    runtime_root = tmp_path / "runs"
    store = FilesystemResearchRunStore(runtime_root)
    run = store.create_run(product_seed="Electric Foam Sprayer", market="US")
    empty_body = _response_body(suggestions=b"[]")

    def empty_fetcher(
        request: AmazonAutocompleteRequest,
        api_key: str,
        timeout_seconds: float,
    ) -> AmazonAutocompleteHttpResponse:
        return AmazonAutocompleteHttpResponse(status_code=200, body=empty_body)

    result = acquire_amazon_autocomplete(
        store,
        run_id=run.run_id,
        api_key="TEST_ONLY_CREDENTIAL",
        fetcher=empty_fetcher,
    )

    reopened = FilesystemResearchRunStore(runtime_root)
    acquisition = reopened.load_acquisition_unit(run.run_id, result.acquisition_unit_id)
    snapshots = reopened.list_raw_snapshots(run.run_id, result.acquisition_unit_id)
    raw_path = reopened.locate_raw_snapshot(snapshots[0].raw_reference)

    assert result.status == "EMPTY"
    assert result.occurrence_count == 0
    assert acquisition.status == "EMPTY"
    assert acquisition.record_count == 0
    assert acquisition.failure_context is None
    assert raw_path.read_bytes() == empty_body
    assert adapt_amazon_autocomplete(read_json(raw_path), raw_reference=result.raw_reference) == ()
    assert derive_source_coverage((acquisition,)) == "COMPLETE"


def test_partial_outcome_is_persisted_and_terminal(tmp_path: Path) -> None:
    runtime_root = tmp_path / "runs"
    store = FilesystemResearchRunStore(runtime_root)
    run = store.create_run(product_seed="Electric Foam Sprayer", market="US")
    acquisition = store.create_acquisition_unit(
        run_id=run.run_id,
        platform="AMAZON",
        source="SERPAPI",
        capability="AMAZON_AUTOCOMPLETE",
        request_context={"query": run.product_seed},
    )

    completed = store.record_acquisition_outcome(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        status="PARTIAL",
        http_status_code=200,
        record_count=1,
    )

    reopened = FilesystemResearchRunStore(runtime_root)
    reloaded = reopened.load_acquisition_unit(run.run_id, acquisition.acquisition_unit_id)

    assert reloaded == completed
    assert reloaded.status == "PARTIAL"
    assert reloaded.completed_at
    assert derive_source_coverage((reloaded,)) == "PARTIAL"
    with pytest.raises(ValueError, match="already has a terminal outcome"):
        reopened.record_acquisition_outcome(
            run_id=run.run_id,
            acquisition_unit_id=acquisition.acquisition_unit_id,
            status="SUCCESS",
            record_count=1,
        )


def test_failed_outcome_sanitizes_failure_context(tmp_path: Path) -> None:
    store = FilesystemResearchRunStore(tmp_path / "runs")
    run = store.create_run(product_seed="Electric Foam Sprayer", market="US")
    acquisition = store.create_acquisition_unit(
        run_id=run.run_id,
        platform="AMAZON",
        source="SERPAPI",
        capability="AMAZON_AUTOCOMPLETE",
        request_context={"query": run.product_seed},
    )

    failed = store.record_acquisition_outcome(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        status="FAILED",
        failure_context={
            "error_type": "TimeoutError",
            "api_key": "TEST_CREDENTIAL_MUST_NOT_PERSIST",
        },
    )

    metadata_path = (
        store.runtime_root
        / run.run_id
        / "acquisitions"
        / acquisition.acquisition_unit_id
        / "acquisition.json"
    )
    assert failed.failure_context == {"error_type": "TimeoutError"}
    assert "TEST_CREDENTIAL_MUST_NOT_PERSIST" not in metadata_path.read_text(
        encoding="utf-8"
    )
