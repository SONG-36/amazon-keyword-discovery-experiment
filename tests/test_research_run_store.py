import hashlib
from pathlib import Path
from unittest.mock import patch
from uuid import UUID

import pytest

from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)


def _create_run_and_acquisition(
    store: FilesystemResearchRunStore,
) -> tuple[str, str]:
    run = store.create_run(product_seed="Steam Cleaner", market="US")
    acquisition = store.create_acquisition_unit(
        run_id=run.run_id,
        platform="AMAZON",
        source="SERPAPI",
        capability="AMAZON_AUTOCOMPLETE",
        request_context={"query": "Steam Cleaner", "amazon_domain": "amazon.com"},
    )
    return run.run_id, acquisition.acquisition_unit_id


def test_create_and_reopen_research_run(tmp_path: Path) -> None:
    runtime_root = tmp_path / "runs"
    store = FilesystemResearchRunStore(runtime_root)

    run = store.create_run(product_seed="Steam Cleaner", market="US")
    reopened_run = FilesystemResearchRunStore(runtime_root).load_run(run.run_id)

    assert run.run_id
    assert reopened_run == run
    assert reopened_run.product_seed == "Steam Cleaner"
    assert reopened_run.market == "US"
    assert reopened_run.created_at


def test_create_acquisition_unit_sanitizes_secret_context(tmp_path: Path) -> None:
    store = FilesystemResearchRunStore(tmp_path / "runs")
    run = store.create_run(product_seed="Steam Cleaner", market="US")
    secret_sentinel = "SENTINEL_SHOULD_NOT_PERSIST"

    acquisition = store.create_acquisition_unit(
        run_id=run.run_id,
        platform="AMAZON",
        source="SERPAPI",
        capability="AMAZON_AUTOCOMPLETE",
        request_context={
            "query": "Steam Cleaner",
            "api_key": secret_sentinel,
            "access_token": secret_sentinel,
            "password": secret_sentinel,
            "client_secret": secret_sentinel,
            "headers": {
                "Authorization": secret_sentinel,
                "Cookie": secret_sentinel,
                "Accept": "application/json",
            },
        },
    )
    reloaded = store.load_acquisition_unit(run.run_id, acquisition.acquisition_unit_id)
    metadata_path = (
        store.runtime_root
        / run.run_id
        / "acquisitions"
        / acquisition.acquisition_unit_id
        / "acquisition.json"
    )

    assert acquisition.acquisition_unit_id != run.run_id
    assert reloaded.run_id == run.run_id
    assert reloaded.status == "CREATED"
    assert reloaded.request_context == {
        "query": "Steam Cleaner",
        "headers": {"Accept": "application/json"},
    }
    assert secret_sentinel not in metadata_path.read_text(encoding="utf-8")


def test_save_and_locate_raw_snapshot_preserves_exact_bytes(tmp_path: Path) -> None:
    store = FilesystemResearchRunStore(tmp_path / "runs")
    run_id, acquisition_unit_id = _create_run_and_acquisition(store)
    body = b'{"query":"Steam Cleaner","items":[]}'

    snapshot = store.save_raw_snapshot(
        run_id=run_id,
        acquisition_unit_id=acquisition_unit_id,
        body=body,
    )
    raw_path = store.locate_raw_snapshot(snapshot.raw_reference)

    assert raw_path.is_file()
    assert raw_path.read_bytes() == body
    assert snapshot.run_id == run_id
    assert snapshot.acquisition_unit_id == acquisition_unit_id
    assert snapshot.content_sha256 == hashlib.sha256(body).hexdigest()
    assert snapshot.content_size_bytes == len(body)


def test_existing_snapshot_identity_cannot_be_overwritten(tmp_path: Path) -> None:
    store = FilesystemResearchRunStore(tmp_path / "runs")
    run_id, acquisition_unit_id = _create_run_and_acquisition(store)
    fixed_snapshot_uuid = UUID("00000000-0000-0000-0000-000000000001")

    with patch(
        "amazon_keyword_discovery.ingestion.research_run_store.uuid4",
        return_value=fixed_snapshot_uuid,
    ):
        first = store.save_raw_snapshot(
            run_id=run_id,
            acquisition_unit_id=acquisition_unit_id,
            body=b"first body",
        )
        with pytest.raises(FileExistsError):
            store.save_raw_snapshot(
                run_id=run_id,
                acquisition_unit_id=acquisition_unit_id,
                body=b"replacement body",
            )

    assert store.locate_raw_snapshot(first.raw_reference).read_bytes() == b"first body"


def test_multiple_snapshots_keep_distinct_identity_and_content(tmp_path: Path) -> None:
    store = FilesystemResearchRunStore(tmp_path / "runs")
    run_id, acquisition_unit_id = _create_run_and_acquisition(store)

    first = store.save_raw_snapshot(
        run_id=run_id,
        acquisition_unit_id=acquisition_unit_id,
        body=b"first body",
    )
    second = store.save_raw_snapshot(
        run_id=run_id,
        acquisition_unit_id=acquisition_unit_id,
        body=b"second body",
    )

    assert first.snapshot_id != second.snapshot_id
    assert store.locate_raw_snapshot(first.raw_reference).read_bytes() == b"first body"
    assert store.locate_raw_snapshot(second.raw_reference).read_bytes() == b"second body"


def test_application_flow_reopens_and_locates_persisted_raw(tmp_path: Path) -> None:
    runtime_root = tmp_path / "runs"
    initial_store = FilesystemResearchRunStore(runtime_root)
    run_id, acquisition_unit_id = _create_run_and_acquisition(initial_store)
    body = b'{"suggestions":[{"value":"steam cleaner"}]}'
    snapshot = initial_store.save_raw_snapshot(
        run_id=run_id,
        acquisition_unit_id=acquisition_unit_id,
        body=body,
    )

    reopened_store = FilesystemResearchRunStore(runtime_root)
    reopened_run = reopened_store.load_run(run_id)
    reopened_acquisition = reopened_store.load_acquisition_unit(run_id, acquisition_unit_id)
    reopened_snapshot = reopened_store.load_raw_snapshot(
        run_id,
        acquisition_unit_id,
        snapshot.snapshot_id,
    )
    reopened_raw_path = reopened_store.locate_raw_snapshot(reopened_snapshot.raw_reference)

    assert reopened_run.run_id == run_id
    assert reopened_acquisition.acquisition_unit_id == acquisition_unit_id
    assert reopened_snapshot == snapshot
    assert reopened_raw_path.read_bytes() == body
