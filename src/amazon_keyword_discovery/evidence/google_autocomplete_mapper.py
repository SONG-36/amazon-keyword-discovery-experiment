"""Map Google Autocomplete occurrences into Common Evidence V0."""

from collections.abc import Iterable

from amazon_keyword_discovery.evidence.common_evidence import CommonEvidence
from amazon_keyword_discovery.ingestion.google_autocomplete_adapter import (
    GoogleAutocompleteSuggestionOccurrence,
)
from amazon_keyword_discovery.ingestion.research_run_store import (
    AcquisitionUnit,
    RawSnapshot,
    ResearchRun,
)


def map_google_autocomplete_evidence(
    occurrences: Iterable[GoogleAutocompleteSuggestionOccurrence],
    *,
    run: ResearchRun,
    acquisition: AcquisitionUnit,
    snapshot: RawSnapshot,
) -> tuple[CommonEvidence, ...]:
    """Translate Google source occurrences using persisted Phase 1 lineage."""
    _validate_lineage(run, acquisition, snapshot)

    evidence = []
    for occurrence in occurrences:
        if occurrence.raw_reference != snapshot.raw_reference:
            raise ValueError("occurrence raw_reference must match snapshot raw_reference")
        if acquisition.request_context.get("query") != occurrence.query:
            raise ValueError("occurrence query must match acquisition request context")
        evidence.append(
            CommonEvidence(
                run_id=run.run_id,
                acquisition_unit_id=acquisition.acquisition_unit_id,
                snapshot_id=snapshot.snapshot_id,
                platform="GOOGLE",
                capability="GOOGLE_AUTOCOMPLETE",
                source_resource_type="SUGGESTION",
                source_entity_id=None,
                evidence_type="SEARCH_SUGGESTION",
                original_text=occurrence.original_text,
                query_context=occurrence.query,
                raw_reference=occurrence.raw_reference,
                source_path=occurrence.value_path,
            )
        )
    return tuple(evidence)


def _validate_lineage(
    run: ResearchRun,
    acquisition: AcquisitionUnit,
    snapshot: RawSnapshot,
) -> None:
    if acquisition.run_id != run.run_id:
        raise ValueError("acquisition unit must belong to run")
    if snapshot.run_id != run.run_id:
        raise ValueError("snapshot must belong to run")
    if snapshot.acquisition_unit_id != acquisition.acquisition_unit_id:
        raise ValueError("snapshot must belong to acquisition unit")
    if acquisition.platform != "GOOGLE":
        raise ValueError("acquisition platform must equal 'GOOGLE'")
    if acquisition.capability != "GOOGLE_AUTOCOMPLETE":
        raise ValueError("acquisition capability must equal 'GOOGLE_AUTOCOMPLETE'")
