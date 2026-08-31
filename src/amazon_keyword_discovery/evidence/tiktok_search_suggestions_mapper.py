"""Map TikTok TT-15 occurrences into Common Evidence V0."""

from collections.abc import Iterable

from amazon_keyword_discovery.evidence.common_evidence import CommonEvidence
from amazon_keyword_discovery.ingestion.research_run_store import (
    AcquisitionUnit,
    RawSnapshot,
    ResearchRun,
)
from amazon_keyword_discovery.ingestion.tiktok_search_suggestions_adapter import (
    TikTokSearchSuggestionOccurrence,
)


def map_tiktok_search_suggestions_evidence(
    occurrences: Iterable[TikTokSearchSuggestionOccurrence],
    *,
    run: ResearchRun,
    acquisition: AcquisitionUnit,
    snapshot: RawSnapshot,
) -> tuple[CommonEvidence, ...]:
    """Translate TT-15 occurrences using query provenance from the acquisition."""
    _validate_lineage(run, acquisition, snapshot)
    query_context = _query_from_acquisition(acquisition)

    evidence = []
    for occurrence in occurrences:
        if occurrence.raw_reference != snapshot.raw_reference:
            raise ValueError("occurrence raw_reference must match snapshot raw_reference")
        evidence.append(
            CommonEvidence(
                run_id=run.run_id,
                acquisition_unit_id=acquisition.acquisition_unit_id,
                snapshot_id=snapshot.snapshot_id,
                platform="TIKTOK",
                capability="TIKTOK_SEARCH_SUGGESTIONS",
                source_resource_type="SUGGESTION",
                source_entity_id=None,
                evidence_type="SEARCH_SUGGESTION",
                original_text=occurrence.original_text,
                query_context=query_context,
                raw_reference=occurrence.raw_reference,
                source_path=occurrence.text_path,
            )
        )
    return tuple(evidence)


def _query_from_acquisition(acquisition: AcquisitionUnit) -> str:
    query = acquisition.request_context.get("query")
    if not isinstance(query, str) or not query:
        raise ValueError("acquisition request context must contain a non-empty query")
    return query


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
    if acquisition.platform != "TIKTOK":
        raise ValueError("acquisition platform must equal 'TIKTOK'")
    if acquisition.capability != "TIKTOK_SEARCH_SUGGESTIONS":
        raise ValueError(
            "acquisition capability must equal 'TIKTOK_SEARCH_SUGGESTIONS'"
        )
