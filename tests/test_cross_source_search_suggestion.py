from dataclasses import fields

import pytest

from amazon_keyword_discovery.evidence.amazon_autocomplete_mapper import (
    map_amazon_autocomplete_evidence,
)
from amazon_keyword_discovery.evidence.common_evidence import CommonEvidence
from amazon_keyword_discovery.evidence.google_autocomplete_mapper import (
    map_google_autocomplete_evidence,
)
from amazon_keyword_discovery.evidence.tiktok_search_suggestions_mapper import (
    map_tiktok_search_suggestions_evidence,
)
from amazon_keyword_discovery.ingestion.amazon_autocomplete_adapter import (
    AmazonAutocompleteSuggestionOccurrence,
)
from amazon_keyword_discovery.ingestion.google_autocomplete_adapter import (
    GoogleAutocompleteSuggestionOccurrence,
)
from amazon_keyword_discovery.ingestion.research_run_store import (
    AcquisitionUnit,
    RawSnapshot,
    ResearchRun,
)
from amazon_keyword_discovery.ingestion.tiktok_search_suggestions_adapter import (
    TikTokSearchSuggestionOccurrence,
)


def _lineage(
    platform: str,
    capability: str,
    source: str,
    *,
    query_context: dict[str, object],
) -> tuple[ResearchRun, AcquisitionUnit, RawSnapshot]:
    suffix = platform.lower()
    run = ResearchRun(
        run_id=f"run-{suffix}",
        product_seed="Steam Cleaner",
        market="US",
        created_at="2026-08-31T00:00:00+00:00",
    )
    acquisition = AcquisitionUnit(
        acquisition_unit_id=f"acquisition-{suffix}",
        run_id=run.run_id,
        platform=platform,
        source=source,
        capability=capability,
        request_context=query_context,
        created_at="2026-08-31T00:00:01+00:00",
        status="SUCCESS",
    )
    snapshot = RawSnapshot(
        snapshot_id=f"snapshot-{suffix}",
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        raw_reference=(
            f"{run.run_id}/acquisitions/{acquisition.acquisition_unit_id}/"
            f"snapshots/snapshot-{suffix}/response.body"
        ),
        created_at="2026-08-31T00:00:02+00:00",
        content_sha256="abc123",
        content_size_bytes=100,
    )
    return run, acquisition, snapshot


def _shared_downstream_view(records: tuple[CommonEvidence, ...]) -> list[tuple[str, str]]:
    return [(record.evidence_type, record.original_text) for record in records]


def test_amazon_google_and_tiktok_share_search_suggestion_semantics() -> None:
    amazon = _lineage(
        "AMAZON",
        "AMAZON_AUTOCOMPLETE",
        "SERPAPI",
        query_context={"query": "Steam Cleaner"},
    )
    google = _lineage(
        "GOOGLE",
        "GOOGLE_AUTOCOMPLETE",
        "SERPAPI",
        query_context={"query": "Steam Cleaner", "gl": "us", "hl": "en"},
    )
    tiktok = _lineage(
        "TIKTOK",
        "TIKTOK_SEARCH_SUGGESTIONS",
        "SCRAPE_CREATORS",
        query_context={"query": "Steam Cleaner", "research_market": "US"},
    )

    amazon_records = map_amazon_autocomplete_evidence(
        (
            AmazonAutocompleteSuggestionOccurrence(
                original_text=" Amazon Original ",
                suggestion_type="KEYWORD",
                query="Steam Cleaner",
                engine="amazon_autocomplete",
                amazon_domain="amazon.com",
                occurrence_index=0,
                value_path="$.suggestions[0].value",
                raw_reference=amazon[2].raw_reference,
            ),
        ),
        run=amazon[0],
        acquisition=amazon[1],
        snapshot=amazon[2],
    )
    google_records = map_google_autocomplete_evidence(
        (
            GoogleAutocompleteSuggestionOccurrence(
                original_text=" Google Original ",
                suggestion_type="QUERY",
                relevance=700,
                query="Steam Cleaner",
                engine="google_autocomplete",
                country="us",
                language="en",
                occurrence_index=0,
                value_path="$.suggestions[0].value",
                raw_reference=google[2].raw_reference,
            ),
        ),
        run=google[0],
        acquisition=google[1],
        snapshot=google[2],
    )
    tiktok_records = map_tiktok_search_suggestions_evidence(
        (
            TikTokSearchSuggestionOccurrence(
                original_text=" TikTok Original ",
                language="en",
                position=0,
                score=0.1,
                occurrence_index=0,
                text_path="$.suggestions[0].text",
                raw_reference=tiktok[2].raw_reference,
            ),
        ),
        run=tiktok[0],
        acquisition=tiktok[1],
        snapshot=tiktok[2],
    )

    combined = amazon_records + google_records + tiktok_records
    assert _shared_downstream_view(combined) == [
        ("SEARCH_SUGGESTION", " Amazon Original "),
        ("SEARCH_SUGGESTION", " Google Original "),
        ("SEARCH_SUGGESTION", " TikTok Original "),
    ]
    assert [record.platform for record in combined] == ["AMAZON", "GOOGLE", "TIKTOK"]
    assert [record.capability for record in combined] == [
        "AMAZON_AUTOCOMPLETE",
        "GOOGLE_AUTOCOMPLETE",
        "TIKTOK_SEARCH_SUGGESTIONS",
    ]
    assert {record.source_resource_type for record in combined} == {"SUGGESTION"}
    assert all(record.source_entity_id is None for record in combined)
    assert {record.query_context for record in combined} == {"Steam Cleaner"}
    assert [record.source_path for record in combined] == [
        "$.suggestions[0].value",
        "$.suggestions[0].value",
        "$.suggestions[0].text",
    ]
    assert len({record.run_id for record in combined}) == 3
    assert len({record.snapshot_id for record in combined}) == 3


def test_google_duplicate_occurrences_map_without_deduplication() -> None:
    run, acquisition, snapshot = _lineage(
        "GOOGLE",
        "GOOGLE_AUTOCOMPLETE",
        "SERPAPI",
        query_context={"query": "Steam Cleaner"},
    )

    def occurrence(index: int) -> GoogleAutocompleteSuggestionOccurrence:
        return GoogleAutocompleteSuggestionOccurrence(
            original_text="steam cleaner",
            suggestion_type="QUERY",
            relevance=700 - index,
            query="Steam Cleaner",
            engine="google_autocomplete",
            country="us",
            language="en",
            occurrence_index=index,
            value_path=f"$.suggestions[{index}].value",
            raw_reference=snapshot.raw_reference,
        )

    records = map_google_autocomplete_evidence(
        (occurrence(0), occurrence(1)),
        run=run,
        acquisition=acquisition,
        snapshot=snapshot,
    )

    assert len(records) == 2
    assert [record.source_path for record in records] == [
        "$.suggestions[0].value",
        "$.suggestions[1].value",
    ]


def test_tiktok_query_context_comes_only_from_acquisition_provenance() -> None:
    run, acquisition, snapshot = _lineage(
        "TIKTOK",
        "TIKTOK_SEARCH_SUGGESTIONS",
        "SCRAPE_CREATORS",
        query_context={"query": "Portable Carpet Cleaner", "research_market": "US"},
    )
    occurrence = TikTokSearchSuggestionOccurrence(
        original_text="unrelated returned expression",
        language="en",
        position=0,
        score=0.1,
        occurrence_index=0,
        text_path="$.suggestions[0].text",
        raw_reference=snapshot.raw_reference,
    )

    record = map_tiktok_search_suggestions_evidence(
        (occurrence,),
        run=run,
        acquisition=acquisition,
        snapshot=snapshot,
    )[0]

    assert record.query_context == "Portable Carpet Cleaner"
    assert record.query_context != occurrence.original_text


def test_tiktok_mapper_rejects_missing_query_provenance() -> None:
    run, acquisition, snapshot = _lineage(
        "TIKTOK",
        "TIKTOK_SEARCH_SUGGESTIONS",
        "SCRAPE_CREATORS",
        query_context={"research_market": "US"},
    )
    occurrence = TikTokSearchSuggestionOccurrence(
        original_text="steam cleaner",
        language="en",
        position=0,
        score=0.1,
        occurrence_index=0,
        text_path="$.suggestions[0].text",
        raw_reference=snapshot.raw_reference,
    )

    with pytest.raises(ValueError, match="must contain a non-empty query"):
        map_tiktok_search_suggestions_evidence(
            (occurrence,),
            run=run,
            acquisition=acquisition,
            snapshot=snapshot,
        )


def test_provider_specific_suggestion_fields_are_not_promoted_to_common() -> None:
    common_fields = {field.name for field in fields(CommonEvidence)}

    assert "relevance" not in common_fields
    assert "suggestion_type" not in common_fields
    assert "language" not in common_fields
    assert "score" not in common_fields
    assert "position" not in common_fields
