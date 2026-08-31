"""Minimum source-agnostic Common Evidence contract."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CommonEvidence:
    """One shared evidence occurrence with complete Raw lineage."""

    run_id: str
    acquisition_unit_id: str
    snapshot_id: str
    platform: str
    capability: str
    evidence_type: str
    original_text: str
    query_context: str | None
    raw_reference: str
    source_path: str
