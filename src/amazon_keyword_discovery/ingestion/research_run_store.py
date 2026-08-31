"""Provisional filesystem persistence for research runs and raw snapshots."""

import hashlib
import json
from collections.abc import Collection, Mapping
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

_SECRET_KEY_MARKERS = (
    "api_key",
    "apikey",
    "authorization",
    "cookie",
    "password",
    "secret",
    "token",
)
_TERMINAL_ACQUISITION_STATUSES = {"SUCCESS", "EMPTY", "FAILED", "PARTIAL"}


@dataclass(frozen=True)
class ResearchRun:
    run_id: str
    product_seed: str
    market: str
    created_at: str


@dataclass(frozen=True)
class AcquisitionUnit:
    acquisition_unit_id: str
    run_id: str
    platform: str
    source: str
    capability: str
    request_context: dict[str, object]
    created_at: str
    status: str
    completed_at: str | None = None
    http_status_code: int | None = None
    record_count: int | None = None
    failure_context: dict[str, object] | None = None


@dataclass(frozen=True)
class RawSnapshot:
    snapshot_id: str
    run_id: str
    acquisition_unit_id: str
    raw_reference: str
    created_at: str
    content_sha256: str
    content_size_bytes: int


class FilesystemResearchRunStore:
    """Persist provisional research-run assets under one filesystem root."""

    def __init__(self, runtime_root: str | Path) -> None:
        self.runtime_root = Path(runtime_root)
        self.runtime_root.mkdir(parents=True, exist_ok=True)

    def create_run(self, *, product_seed: str, market: str) -> ResearchRun:
        run = ResearchRun(
            run_id=str(uuid4()),
            product_seed=product_seed,
            market=market,
            created_at=_utc_now(),
        )
        run_directory = self._run_directory(run.run_id)
        run_directory.mkdir()
        (run_directory / "acquisitions").mkdir()
        _write_json_exclusive(run_directory / "run.json", asdict(run))
        return run

    def load_run(self, run_id: str) -> ResearchRun:
        data = _read_json(self._run_directory(run_id) / "run.json")
        return ResearchRun(**data)

    def create_acquisition_unit(
        self,
        *,
        run_id: str,
        platform: str,
        source: str,
        capability: str,
        request_context: Mapping[str, object],
    ) -> AcquisitionUnit:
        self.load_run(run_id)
        acquisition = AcquisitionUnit(
            acquisition_unit_id=str(uuid4()),
            run_id=run_id,
            platform=platform,
            source=source,
            capability=capability,
            request_context=_sanitize_request_context(request_context),
            created_at=_utc_now(),
            status="CREATED",
        )
        acquisition_directory = self._acquisition_directory(
            run_id,
            acquisition.acquisition_unit_id,
        )
        acquisition_directory.mkdir()
        (acquisition_directory / "snapshots").mkdir()
        _write_json_exclusive(
            acquisition_directory / "acquisition.json",
            asdict(acquisition),
        )
        return acquisition

    def load_acquisition_unit(
        self,
        run_id: str,
        acquisition_unit_id: str,
    ) -> AcquisitionUnit:
        data = _read_json(
            self._acquisition_directory(run_id, acquisition_unit_id) / "acquisition.json"
        )
        return AcquisitionUnit(**data)

    def list_acquisition_units(self, run_id: str) -> tuple[AcquisitionUnit, ...]:
        self.load_run(run_id)
        acquisitions_directory = self._run_directory(run_id) / "acquisitions"
        acquisitions = [
            self.load_acquisition_unit(run_id, directory.name)
            for directory in acquisitions_directory.iterdir()
            if directory.is_dir()
        ]
        return tuple(
            sorted(
                acquisitions,
                key=lambda acquisition: (
                    acquisition.created_at,
                    acquisition.acquisition_unit_id,
                ),
            )
        )

    def record_acquisition_outcome(
        self,
        *,
        run_id: str,
        acquisition_unit_id: str,
        status: str,
        http_status_code: int | None = None,
        record_count: int | None = None,
        failure_context: Mapping[str, object] | None = None,
    ) -> AcquisitionUnit:
        acquisition = self.load_acquisition_unit(run_id, acquisition_unit_id)
        if acquisition.status != "CREATED":
            raise ValueError("acquisition unit already has a terminal outcome")
        _validate_acquisition_outcome(status, record_count, failure_context)

        completed = replace(
            acquisition,
            status=status,
            completed_at=_utc_now(),
            http_status_code=http_status_code,
            record_count=record_count,
            failure_context=(
                _sanitize_request_context(failure_context)
                if failure_context is not None
                else None
            ),
        )
        _replace_json(
            self._acquisition_directory(run_id, acquisition_unit_id)
            / "acquisition.json",
            asdict(completed),
        )
        return completed

    def save_raw_snapshot(
        self,
        *,
        run_id: str,
        acquisition_unit_id: str,
        body: bytes,
    ) -> RawSnapshot:
        if not isinstance(body, bytes):
            raise TypeError("body must be bytes")
        acquisition = self.load_acquisition_unit(run_id, acquisition_unit_id)
        if acquisition.run_id != run_id:
            raise ValueError("acquisition unit does not belong to run")

        snapshot_id = str(uuid4())
        snapshot_directory = self._snapshot_directory(
            run_id,
            acquisition_unit_id,
            snapshot_id,
        )
        snapshot_directory.mkdir()
        raw_path = snapshot_directory / "response.body"
        with raw_path.open("xb") as raw_file:
            raw_file.write(body)

        snapshot = RawSnapshot(
            snapshot_id=snapshot_id,
            run_id=run_id,
            acquisition_unit_id=acquisition_unit_id,
            raw_reference=str(raw_path.relative_to(self.runtime_root)),
            created_at=_utc_now(),
            content_sha256=hashlib.sha256(body).hexdigest(),
            content_size_bytes=len(body),
        )
        _write_json_exclusive(snapshot_directory / "snapshot.json", asdict(snapshot))
        return snapshot

    def load_raw_snapshot(
        self,
        run_id: str,
        acquisition_unit_id: str,
        snapshot_id: str,
    ) -> RawSnapshot:
        data = _read_json(
            self._snapshot_directory(run_id, acquisition_unit_id, snapshot_id)
            / "snapshot.json"
        )
        return RawSnapshot(**data)

    def list_raw_snapshots(
        self,
        run_id: str,
        acquisition_unit_id: str,
    ) -> tuple[RawSnapshot, ...]:
        self.load_acquisition_unit(run_id, acquisition_unit_id)
        snapshots_directory = (
            self._acquisition_directory(run_id, acquisition_unit_id) / "snapshots"
        )
        snapshots = [
            self.load_raw_snapshot(run_id, acquisition_unit_id, directory.name)
            for directory in snapshots_directory.iterdir()
            if directory.is_dir()
        ]
        return tuple(
            sorted(
                snapshots,
                key=lambda snapshot: (snapshot.created_at, snapshot.snapshot_id),
            )
        )

    def locate_raw_snapshot(self, raw_reference: str) -> Path:
        root = self.runtime_root.resolve()
        raw_path = (root / raw_reference).resolve()
        if not raw_path.is_relative_to(root):
            raise ValueError("raw_reference must stay within runtime_root")
        if not raw_path.is_file():
            raise FileNotFoundError(raw_path)
        return raw_path

    def _run_directory(self, run_id: str) -> Path:
        return self.runtime_root / run_id

    def _acquisition_directory(self, run_id: str, acquisition_unit_id: str) -> Path:
        return self._run_directory(run_id) / "acquisitions" / acquisition_unit_id

    def _snapshot_directory(
        self,
        run_id: str,
        acquisition_unit_id: str,
        snapshot_id: str,
    ) -> Path:
        return (
            self._acquisition_directory(run_id, acquisition_unit_id)
            / "snapshots"
            / snapshot_id
        )


def _sanitize_request_context(context: Mapping[str, object]) -> dict[str, object]:
    sanitized: dict[str, object] = {}
    for key, value in context.items():
        if not isinstance(key, str):
            raise TypeError("request_context keys must be strings")
        normalized_key = key.lower().replace("-", "_")
        if any(marker in normalized_key for marker in _SECRET_KEY_MARKERS):
            continue
        sanitized[key] = _sanitize_context_value(value)
    return sanitized


def _sanitize_context_value(value: object) -> object:
    if isinstance(value, Mapping):
        return _sanitize_request_context(value)
    if isinstance(value, list):
        return [_sanitize_context_value(item) for item in value]
    return value


def derive_source_coverage(acquisitions: Collection[AcquisitionUnit]) -> str:
    """Derive coverage for the acquisition units present in one run."""
    if not acquisitions or any(
        acquisition.status in {"CREATED", "FAILED", "PARTIAL"}
        for acquisition in acquisitions
    ):
        return "PARTIAL"
    return "COMPLETE"


def _validate_acquisition_outcome(
    status: str,
    record_count: int | None,
    failure_context: Mapping[str, object] | None,
) -> None:
    if status not in _TERMINAL_ACQUISITION_STATUSES:
        raise ValueError(f"unsupported acquisition outcome: {status!r}")
    if record_count is not None and record_count < 0:
        raise ValueError("record_count must not be negative")
    if status == "SUCCESS" and (record_count is None or record_count == 0):
        raise ValueError("SUCCESS requires a positive record_count")
    if status == "EMPTY" and record_count != 0:
        raise ValueError("EMPTY requires record_count=0")
    if status == "FAILED" and failure_context is None:
        raise ValueError("FAILED requires failure_context")
    if status != "FAILED" and failure_context is not None:
        raise ValueError("failure_context is only valid for FAILED")


def _write_json_exclusive(path: Path, value: object) -> None:
    with path.open("x", encoding="utf-8") as metadata_file:
        json.dump(value, metadata_file, ensure_ascii=False, indent=2)
        metadata_file.write("\n")


def _replace_json(path: Path, value: object) -> None:
    temporary_path = path.with_name(f".{path.name}.{uuid4()}.tmp")
    try:
        _write_json_exclusive(temporary_path, value)
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)


def _read_json(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8") as metadata_file:
        value = json.load(metadata_file)
    if not isinstance(value, dict):
        raise TypeError(f"metadata at {path} must be a JSON object")
    return value


def _utc_now() -> str:
    return datetime.now(UTC).isoformat()
