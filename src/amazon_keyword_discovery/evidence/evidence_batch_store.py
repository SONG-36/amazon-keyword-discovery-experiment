"""Provisional filesystem persistence for run-owned Common Evidence batches."""

import json
from collections.abc import Collection
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

from amazon_keyword_discovery.evidence.common_evidence import CommonEvidence
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)

COMMON_EVIDENCE_VERSION = "0.1"
LEGACY_COMMON_EVIDENCE_VERSION = "0-legacy-compatible"


@dataclass(frozen=True)
class EvidenceBatch:
    """One immutable derived artifact tied to a single Raw snapshot."""

    batch_id: str
    run_id: str
    acquisition_unit_id: str
    snapshot_id: str
    raw_reference: str
    evidence_reference: str
    created_at: str
    common_evidence_version: str
    records: tuple[CommonEvidence, ...]

    @property
    def evidence_count(self) -> int:
        return len(self.records)


class FilesystemEvidenceBatchStore:
    """Save and reopen immutable Common Evidence JSON artifacts."""

    def __init__(self, run_store: FilesystemResearchRunStore) -> None:
        self.run_store = run_store
        self.runtime_root = run_store.runtime_root

    def save_batch(
        self,
        *,
        run_id: str,
        acquisition_unit_id: str,
        snapshot_id: str,
        records: Collection[CommonEvidence],
    ) -> EvidenceBatch:
        run = self.run_store.load_run(run_id)
        acquisition = self.run_store.load_acquisition_unit(
            run_id,
            acquisition_unit_id,
        )
        snapshot = self.run_store.load_raw_snapshot(
            run_id,
            acquisition_unit_id,
            snapshot_id,
        )
        if acquisition.run_id != run.run_id or snapshot.run_id != run.run_id:
            raise ValueError("evidence lineage must belong to run")
        if snapshot.acquisition_unit_id != acquisition.acquisition_unit_id:
            raise ValueError("evidence snapshot must belong to acquisition unit")

        evidence_records = tuple(records)
        _validate_records(
            evidence_records,
            run_id=run_id,
            acquisition_unit_id=acquisition_unit_id,
            snapshot_id=snapshot_id,
            raw_reference=snapshot.raw_reference,
        )

        batch_id = str(uuid4())
        batch_directory = (
            self.runtime_root / run_id / "evidence" / "batches" / batch_id
        )
        batch_directory.mkdir(parents=True)
        artifact_path = batch_directory / "batch.json"
        evidence_reference = str(artifact_path.relative_to(self.runtime_root))
        batch = EvidenceBatch(
            batch_id=batch_id,
            run_id=run_id,
            acquisition_unit_id=acquisition_unit_id,
            snapshot_id=snapshot_id,
            raw_reference=snapshot.raw_reference,
            evidence_reference=evidence_reference,
            created_at=datetime.now(UTC).isoformat(),
            common_evidence_version=COMMON_EVIDENCE_VERSION,
            records=evidence_records,
        )
        _write_batch_exclusive(artifact_path, batch)
        return batch

    def load_batch(self, evidence_reference: str) -> EvidenceBatch:
        artifact_path = self._locate_evidence_artifact(evidence_reference)
        with artifact_path.open(encoding="utf-8") as artifact_file:
            payload = json.load(artifact_file)
        if not isinstance(payload, dict):
            raise TypeError("evidence batch artifact must be a JSON object")
        raw_records = payload.pop("records", None)
        if not isinstance(raw_records, list):
            raise TypeError("evidence batch records must be a list")
        version = payload.get("common_evidence_version")
        if version is None:
            legacy = True
            payload["common_evidence_version"] = LEGACY_COMMON_EVIDENCE_VERSION
        elif version == COMMON_EVIDENCE_VERSION:
            legacy = False
        else:
            raise ValueError(f"unsupported Common Evidence version: {version!r}")
        records = tuple(
            _load_common_evidence_record(record, legacy=legacy)
            for record in raw_records
        )
        return EvidenceBatch(records=records, **payload)

    def _locate_evidence_artifact(self, evidence_reference: str) -> Path:
        root = self.runtime_root.resolve()
        artifact_path = (root / evidence_reference).resolve()
        if not artifact_path.is_relative_to(root):
            raise ValueError("evidence_reference must stay within runtime_root")
        if not artifact_path.is_file():
            raise FileNotFoundError(artifact_path)
        return artifact_path


def _validate_records(
    records: tuple[CommonEvidence, ...],
    *,
    run_id: str,
    acquisition_unit_id: str,
    snapshot_id: str,
    raw_reference: str,
) -> None:
    for record in records:
        if record.run_id != run_id:
            raise ValueError("evidence record run_id must match batch run_id")
        if record.acquisition_unit_id != acquisition_unit_id:
            raise ValueError(
                "evidence record acquisition_unit_id must match batch acquisition_unit_id"
            )
        if record.snapshot_id != snapshot_id:
            raise ValueError("evidence record snapshot_id must match batch snapshot_id")
        if record.raw_reference != raw_reference:
            raise ValueError("evidence record raw_reference must match snapshot")


def _load_common_evidence_record(
    record: object,
    *,
    legacy: bool,
) -> CommonEvidence:
    if not isinstance(record, dict):
        raise TypeError("evidence batch record must be a JSON object")
    values = dict(record)
    if legacy:
        if "source_resource_type" in values or "source_entity_id" in values:
            raise ValueError("legacy Common Evidence record has partial V0.1 fields")
        if values.get("evidence_type") != "SEARCH_SUGGESTION":
            raise ValueError("unsupported legacy Common Evidence type")
        values["source_resource_type"] = "SUGGESTION"
        values["source_entity_id"] = None
    elif "source_resource_type" not in values or "source_entity_id" not in values:
        raise ValueError("Common Evidence V0.1 identity fields are required")
    return CommonEvidence(**values)


def _write_batch_exclusive(path: Path, batch: EvidenceBatch) -> None:
    payload = asdict(batch)
    with path.open("x", encoding="utf-8") as artifact_file:
        json.dump(payload, artifact_file, ensure_ascii=False, indent=2)
        artifact_file.write("\n")
