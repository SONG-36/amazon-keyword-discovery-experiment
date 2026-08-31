from dataclasses import FrozenInstanceError, fields

import pytest

from amazon_keyword_discovery.evidence.amazon_autocomplete_mapper import (
    map_amazon_autocomplete_evidence,
)
from amazon_keyword_discovery.evidence.common_evidence import CommonEvidence
from amazon_keyword_discovery.ingestion.amazon_autocomplete_adapter import (
    AmazonAutocompleteSuggestionOccurrence,
)
from amazon_keyword_discovery.ingestion.research_run_store import (
    AcquisitionUnit,
    RawSnapshot,
    ResearchRun,
)


def _lineage() -> tuple[ResearchRun, AcquisitionUnit, RawSnapshot]:
    run = ResearchRun(
        run_id="run-1",
        product_seed="Steam Cleaner",
        market="US",
        created_at="2026-08-31T00:00:00+00:00",
    )
    acquisition = AcquisitionUnit(
        acquisition_unit_id="acquisition-1",
        run_id=run.run_id,
        platform="AMAZON",
        source="SERPAPI",
        capability="AMAZON_AUTOCOMPLETE",
        request_context={"query": "Steam Cleaner"},
        created_at="2026-08-31T00:00:01+00:00",
        status="SUCCESS",
    )
    snapshot = RawSnapshot(
        snapshot_id="snapshot-1",
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        raw_reference="run-1/acquisitions/acquisition-1/snapshots/snapshot-1/response.body",
        created_at="2026-08-31T00:00:02+00:00",
        content_sha256="abc123",
        content_size_bytes=100,
    )
    return run, acquisition, snapshot


def _occurrence(
    *,
    text: str = "steam cleaner for car",
    source_path: str = "$.suggestions[3].value",
) -> AmazonAutocompleteSuggestionOccurrence:
    return AmazonAutocompleteSuggestionOccurrence(
        original_text=text,
        suggestion_type="KEYWORD",
        query="Steam Cleaner",
        engine="amazon_autocomplete",
        amazon_domain="amazon.com",
        occurrence_index=3,
        value_path=source_path,
        raw_reference="run-1/acquisitions/acquisition-1/snapshots/snapshot-1/response.body",
    )


def test_basic_amazon_autocomplete_mapping_preserves_shared_semantics() -> None:
    run, acquisition, snapshot = _lineage()

    result = map_amazon_autocomplete_evidence(
        (_occurrence(),),
        run=run,
        acquisition=acquisition,
        snapshot=snapshot,
    )

    assert result == (
        CommonEvidence(
            run_id="run-1",
            acquisition_unit_id="acquisition-1",
            snapshot_id="snapshot-1",
            platform="AMAZON",
            capability="AMAZON_AUTOCOMPLETE",
            source_resource_type="SUGGESTION",
            source_entity_id=None,
            evidence_type="SEARCH_SUGGESTION",
            original_text="steam cleaner for car",
            query_context="Steam Cleaner",
            raw_reference=snapshot.raw_reference,
            source_path="$.suggestions[3].value",
        ),
    )


def test_mapping_does_not_normalize_original_text() -> None:
    run, acquisition, snapshot = _lineage()
    original_text = " Steam Cleaner For Car "

    result = map_amazon_autocomplete_evidence(
        (_occurrence(text=original_text),),
        run=run,
        acquisition=acquisition,
        snapshot=snapshot,
    )

    assert result[0].original_text == original_text


def test_duplicate_text_occurrences_remain_distinct_by_source_path() -> None:
    run, acquisition, snapshot = _lineage()

    result = map_amazon_autocomplete_evidence(
        (
            _occurrence(text="steam cleaner", source_path="$.suggestions[0].value"),
            _occurrence(text="steam cleaner", source_path="$.suggestions[1].value"),
        ),
        run=run,
        acquisition=acquisition,
        snapshot=snapshot,
    )

    assert len(result) == 2
    assert [record.original_text for record in result] == [
        "steam cleaner",
        "steam cleaner",
    ]
    assert [record.source_path for record in result] == [
        "$.suggestions[0].value",
        "$.suggestions[1].value",
    ]


def test_common_evidence_does_not_promote_amazon_specific_fields() -> None:
    field_names = {field.name for field in fields(CommonEvidence)}

    assert field_names == {
        "run_id",
        "acquisition_unit_id",
        "snapshot_id",
        "platform",
        "capability",
        "source_resource_type",
        "source_entity_id",
        "evidence_type",
        "original_text",
        "query_context",
        "raw_reference",
        "source_path",
    }
    assert "amazon_domain" not in field_names
    assert "suggestion_type" not in field_names
    assert "engine" not in field_names
    assert "thumbnail" not in field_names


def test_common_evidence_query_context_can_be_absent_for_future_sources() -> None:
    evidence = CommonEvidence(
        run_id="run-2",
        acquisition_unit_id="acquisition-2",
        snapshot_id="snapshot-2",
        platform="FUTURE_PLATFORM",
        capability="FUTURE_CAPABILITY",
        source_resource_type="DOCUMENT",
        source_entity_id=None,
        evidence_type="FUTURE_EVIDENCE",
        original_text="Original provider text",
        query_context=None,
        raw_reference="run-2/raw.body",
        source_path="$.content.text",
    )

    assert evidence.query_context is None


@pytest.mark.parametrize("invalid", [None, ""])
def test_source_resource_type_is_a_required_non_empty_string(invalid: object) -> None:
    with pytest.raises((TypeError, ValueError), match="source_resource_type"):
        CommonEvidence(
            run_id="run-2",
            acquisition_unit_id="acquisition-2",
            snapshot_id="snapshot-2",
            platform="TIKTOK",
            capability="FUTURE_VIDEO",
            source_resource_type=invalid,  # type: ignore[arg-type]
            source_entity_id="888",
            evidence_type="SOCIAL_CONTENT",
            original_text="Original provider text",
            query_context="Steam Cleaner",
            raw_reference="run-2/raw.body",
            source_path="$.items[0].text",
        )


def test_two_occurrences_can_share_one_native_entity_without_merging() -> None:
    shared = {
        "run_id": "run-identity",
        "acquisition_unit_id": "acquisition-identity",
        "platform": "TIKTOK",
        "capability": "FUTURE_TIKTOK_VIDEO",
        "source_resource_type": "VIDEO",
        "source_entity_id": "888",
        "evidence_type": "SOCIAL_CONTENT",
        "original_text": "same native video",
        "query_context": "Steam Cleaner",
        "raw_reference": "run-identity/raw.body",
    }
    first = CommonEvidence(
        **shared,
        snapshot_id="snapshot-1",
        source_path="$.items[3].text",
    )
    second = CommonEvidence(
        **shared,
        snapshot_id="snapshot-2",
        source_path="$.items[7].text",
    )

    records = (first, second)
    assert len(records) == 2
    assert {(record.platform, record.source_entity_id) for record in records} == {
        ("TIKTOK", "888")
    }
    assert {(record.snapshot_id, record.source_path) for record in records} == {
        ("snapshot-1", "$.items[3].text"),
        ("snapshot-2", "$.items[7].text"),
    }


def test_common_evidence_is_immutable() -> None:
    run, acquisition, snapshot = _lineage()
    evidence = map_amazon_autocomplete_evidence(
        (_occurrence(),),
        run=run,
        acquisition=acquisition,
        snapshot=snapshot,
    )[0]

    with pytest.raises(FrozenInstanceError):
        evidence.original_text = "changed"


def test_mapper_rejects_mismatched_snapshot_lineage() -> None:
    run, acquisition, snapshot = _lineage()
    wrong_snapshot = RawSnapshot(
        snapshot_id=snapshot.snapshot_id,
        run_id=run.run_id,
        acquisition_unit_id="other-acquisition",
        raw_reference=snapshot.raw_reference,
        created_at=snapshot.created_at,
        content_sha256=snapshot.content_sha256,
        content_size_bytes=snapshot.content_size_bytes,
    )

    with pytest.raises(ValueError, match="snapshot must belong to acquisition unit"):
        map_amazon_autocomplete_evidence(
            (_occurrence(),),
            run=run,
            acquisition=acquisition,
            snapshot=wrong_snapshot,
        )
