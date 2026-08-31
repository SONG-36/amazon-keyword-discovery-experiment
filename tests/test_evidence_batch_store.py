import json
from pathlib import Path
from unittest.mock import patch
from uuid import UUID

import pytest

from amazon_keyword_discovery.evidence.common_evidence import CommonEvidence
from amazon_keyword_discovery.evidence.evidence_batch_store import (
    COMMON_EVIDENCE_VERSION,
    LEGACY_COMMON_EVIDENCE_VERSION,
    FilesystemEvidenceBatchStore,
)
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)


def _run_with_snapshot(
    runtime_root: Path,
) -> tuple[FilesystemResearchRunStore, str, str, str, str, bytes]:
    run_store = FilesystemResearchRunStore(runtime_root)
    run = run_store.create_run(product_seed="Steam Cleaner", market="US")
    acquisition = run_store.create_acquisition_unit(
        run_id=run.run_id,
        platform="AMAZON",
        source="SERPAPI",
        capability="AMAZON_AUTOCOMPLETE",
        request_context={"query": "Steam Cleaner"},
    )
    raw_body = b'{"suggestions":[{"value":"steam cleaner"}]}'
    snapshot = run_store.save_raw_snapshot(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        body=raw_body,
    )
    return (
        run_store,
        run.run_id,
        acquisition.acquisition_unit_id,
        snapshot.snapshot_id,
        snapshot.raw_reference,
        raw_body,
    )


def _evidence(
    *,
    run_id: str,
    acquisition_unit_id: str,
    snapshot_id: str,
    raw_reference: str,
    text: str = "steam cleaner",
    source_path: str = "$.suggestions[0].value",
) -> CommonEvidence:
    return CommonEvidence(
        run_id=run_id,
        acquisition_unit_id=acquisition_unit_id,
        snapshot_id=snapshot_id,
        platform="AMAZON",
        capability="AMAZON_AUTOCOMPLETE",
        source_resource_type="SUGGESTION",
        source_entity_id=None,
        evidence_type="SEARCH_SUGGESTION",
        original_text=text,
        query_context="Steam Cleaner",
        raw_reference=raw_reference,
        source_path=source_path,
    )


def test_save_close_reopen_and_load_preserves_text_lineage_and_duplicates(
    tmp_path: Path,
) -> None:
    runtime_root = tmp_path / "runtime"
    run_store, run_id, acquisition_id, snapshot_id, raw_reference, _ = (
        _run_with_snapshot(runtime_root)
    )
    records = (
        _evidence(
            run_id=run_id,
            acquisition_unit_id=acquisition_id,
            snapshot_id=snapshot_id,
            raw_reference=raw_reference,
        ),
        _evidence(
            run_id=run_id,
            acquisition_unit_id=acquisition_id,
            snapshot_id=snapshot_id,
            raw_reference=raw_reference,
            source_path="$.suggestions[1].value",
        ),
    )
    evidence_store = FilesystemEvidenceBatchStore(run_store)

    saved = evidence_store.save_batch(
        run_id=run_id,
        acquisition_unit_id=acquisition_id,
        snapshot_id=snapshot_id,
        records=records,
    )

    reopened_store = FilesystemEvidenceBatchStore(
        FilesystemResearchRunStore(runtime_root)
    )
    reopened = reopened_store.load_batch(saved.evidence_reference)

    assert reopened == saved
    assert reopened.evidence_count == 2
    assert [record.original_text for record in reopened.records] == [
        "steam cleaner",
        "steam cleaner",
    ]
    assert [record.source_path for record in reopened.records] == [
        "$.suggestions[0].value",
        "$.suggestions[1].value",
    ]
    assert reopened.run_id == run_id
    assert reopened.acquisition_unit_id == acquisition_id
    assert reopened.snapshot_id == snapshot_id
    assert reopened.raw_reference == raw_reference
    assert reopened.common_evidence_version == COMMON_EVIDENCE_VERSION
    assert all(record.source_resource_type == "SUGGESTION" for record in reopened.records)
    assert all(record.source_entity_id is None for record in reopened.records)

    artifact = (runtime_root / saved.evidence_reference).read_text(encoding="utf-8")
    assert '"common_evidence_version": "0.1"' in artifact
    assert '"source_resource_type": "SUGGESTION"' in artifact
    assert '"source_entity_id": null' in artifact


def test_existing_evidence_batch_cannot_be_overwritten(tmp_path: Path) -> None:
    run_store, run_id, acquisition_id, snapshot_id, raw_reference, _ = (
        _run_with_snapshot(tmp_path / "runtime")
    )
    evidence_store = FilesystemEvidenceBatchStore(run_store)
    record = _evidence(
        run_id=run_id,
        acquisition_unit_id=acquisition_id,
        snapshot_id=snapshot_id,
        raw_reference=raw_reference,
    )
    fixed_uuid = UUID("00000000-0000-0000-0000-000000000001")

    with patch(
        "amazon_keyword_discovery.evidence.evidence_batch_store.uuid4",
        return_value=fixed_uuid,
    ):
        first = evidence_store.save_batch(
            run_id=run_id,
            acquisition_unit_id=acquisition_id,
            snapshot_id=snapshot_id,
            records=(record,),
        )
        with pytest.raises(FileExistsError):
            evidence_store.save_batch(
                run_id=run_id,
                acquisition_unit_id=acquisition_id,
                snapshot_id=snapshot_id,
                records=(record,),
            )

    assert evidence_store.load_batch(first.evidence_reference) == first


def test_multiple_evidence_batches_coexist(tmp_path: Path) -> None:
    run_store, run_id, acquisition_id, snapshot_id, raw_reference, _ = (
        _run_with_snapshot(tmp_path / "runtime")
    )
    evidence_store = FilesystemEvidenceBatchStore(run_store)
    record = _evidence(
        run_id=run_id,
        acquisition_unit_id=acquisition_id,
        snapshot_id=snapshot_id,
        raw_reference=raw_reference,
    )

    first = evidence_store.save_batch(
        run_id=run_id,
        acquisition_unit_id=acquisition_id,
        snapshot_id=snapshot_id,
        records=(record,),
    )
    second = evidence_store.save_batch(
        run_id=run_id,
        acquisition_unit_id=acquisition_id,
        snapshot_id=snapshot_id,
        records=(record,),
    )

    assert first.batch_id != second.batch_id
    assert first.evidence_reference != second.evidence_reference
    assert evidence_store.load_batch(first.evidence_reference) == first
    assert evidence_store.load_batch(second.evidence_reference) == second


def test_evidence_persistence_is_separate_from_and_does_not_modify_raw(
    tmp_path: Path,
) -> None:
    runtime_root = tmp_path / "runtime-without-data-raw"
    run_store, run_id, acquisition_id, snapshot_id, raw_reference, raw_body = (
        _run_with_snapshot(runtime_root)
    )
    raw_path = run_store.locate_raw_snapshot(raw_reference)
    before = raw_path.read_bytes()
    evidence_store = FilesystemEvidenceBatchStore(run_store)

    saved = evidence_store.save_batch(
        run_id=run_id,
        acquisition_unit_id=acquisition_id,
        snapshot_id=snapshot_id,
        records=(
            _evidence(
                run_id=run_id,
                acquisition_unit_id=acquisition_id,
                snapshot_id=snapshot_id,
                raw_reference=raw_reference,
            ),
        ),
    )

    artifact_path = runtime_root / saved.evidence_reference
    assert artifact_path.is_file()
    assert "/evidence/batches/" in f"/{saved.evidence_reference}"
    assert "/acquisitions/" in f"/{raw_reference}"
    assert raw_path.read_bytes() == before == raw_body


def test_batch_rejects_evidence_from_another_snapshot(tmp_path: Path) -> None:
    run_store, run_id, acquisition_id, snapshot_id, raw_reference, _ = (
        _run_with_snapshot(tmp_path / "runtime")
    )
    evidence_store = FilesystemEvidenceBatchStore(run_store)
    wrong = _evidence(
        run_id=run_id,
        acquisition_unit_id=acquisition_id,
        snapshot_id="different-snapshot",
        raw_reference=raw_reference,
    )

    with pytest.raises(ValueError, match="snapshot_id must match"):
        evidence_store.save_batch(
            run_id=run_id,
            acquisition_unit_id=acquisition_id,
            snapshot_id=snapshot_id,
            records=(wrong,),
        )


def test_legacy_v0_batch_loads_as_identifiable_compatible_representation(
    tmp_path: Path,
) -> None:
    runtime_root = tmp_path / "runtime"
    artifact_path = runtime_root / "legacy/batch.json"
    artifact_path.parent.mkdir(parents=True)
    legacy_payload = {
        "batch_id": "legacy-batch",
        "run_id": "run-legacy",
        "acquisition_unit_id": "acquisition-legacy",
        "snapshot_id": "snapshot-legacy",
        "raw_reference": "run-legacy/raw.body",
        "evidence_reference": "legacy/batch.json",
        "created_at": "2026-08-31T00:00:00+00:00",
        "records": [
            {
                "run_id": "run-legacy",
                "acquisition_unit_id": "acquisition-legacy",
                "snapshot_id": "snapshot-legacy",
                "platform": "AMAZON",
                "capability": "AMAZON_AUTOCOMPLETE",
                "evidence_type": "SEARCH_SUGGESTION",
                "original_text": "steam cleaner",
                "query_context": "Steam Cleaner",
                "raw_reference": "run-legacy/raw.body",
                "source_path": "$.suggestions[0].value",
            }
        ],
    }
    artifact_path.write_text(
        json.dumps(legacy_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    before = artifact_path.read_bytes()
    store = FilesystemEvidenceBatchStore(FilesystemResearchRunStore(runtime_root))

    loaded = store.load_batch("legacy/batch.json")

    assert loaded.common_evidence_version == LEGACY_COMMON_EVIDENCE_VERSION
    assert loaded.records[0].source_resource_type == "SUGGESTION"
    assert loaded.records[0].source_entity_id is None
    assert loaded.records[0].original_text == "steam cleaner"
    assert artifact_path.read_bytes() == before
