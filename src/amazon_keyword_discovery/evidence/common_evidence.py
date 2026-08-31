"""Minimum source-agnostic Common Evidence contract."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CommonEvidence:
    """One shared evidence occurrence with native and snapshot identity layers."""

    run_id: str
    acquisition_unit_id: str
    snapshot_id: str
    platform: str
    capability: str
    source_resource_type: str
    source_entity_id: str | None
    evidence_type: str
    original_text: str
    query_context: str | None
    raw_reference: str
    source_path: str

    def __post_init__(self) -> None:
        if not isinstance(self.source_resource_type, str):
            raise TypeError("source_resource_type must be a string")
        if not self.source_resource_type:
            raise ValueError("source_resource_type must not be empty")
        if self.source_entity_id is not None:
            if not isinstance(self.source_entity_id, str):
                raise TypeError("source_entity_id must be a string or None")
            if not self.source_entity_id:
                raise ValueError("source_entity_id must not be empty")
