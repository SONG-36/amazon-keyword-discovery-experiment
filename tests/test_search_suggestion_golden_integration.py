from pathlib import Path

from amazon_keyword_discovery.evidence.evidence_batch_store import (
    FilesystemEvidenceBatchStore,
)
from amazon_keyword_discovery.evidence.google_autocomplete_mapper import (
    map_google_autocomplete_evidence,
)
from amazon_keyword_discovery.evidence.tiktok_search_suggestions_mapper import (
    map_tiktok_search_suggestions_evidence,
)
from amazon_keyword_discovery.ingestion.google_autocomplete_adapter import (
    adapt_google_autocomplete,
)
from amazon_keyword_discovery.ingestion.raw_json_reader import read_json
from amazon_keyword_discovery.ingestion.research_run_store import (
    FilesystemResearchRunStore,
)
from amazon_keyword_discovery.ingestion.tiktok_search_suggestions_adapter import (
    adapt_tiktok_search_suggestions,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_google_golden_raw_to_persisted_common_evidence(tmp_path: Path) -> None:
    golden_path = PROJECT_ROOT / "data/raw/google/autocomplete/steam_cleaner.json"
    golden_body = golden_path.read_bytes()
    run_store = FilesystemResearchRunStore(tmp_path / "runtime")
    run = run_store.create_run(product_seed="Steam Cleaner", market="US")
    acquisition = run_store.create_acquisition_unit(
        run_id=run.run_id,
        platform="GOOGLE",
        source="SERPAPI",
        capability="GOOGLE_AUTOCOMPLETE",
        request_context={"query": "Steam Cleaner", "gl": "us", "hl": "en"},
    )
    snapshot = run_store.save_raw_snapshot(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        body=golden_body,
    )

    reopened_store = FilesystemResearchRunStore(run_store.runtime_root)
    raw_path = reopened_store.locate_raw_snapshot(snapshot.raw_reference)
    occurrences = adapt_google_autocomplete(
        read_json(raw_path),
        raw_reference=snapshot.raw_reference,
    )
    evidence = map_google_autocomplete_evidence(
        occurrences,
        run=reopened_store.load_run(run.run_id),
        acquisition=reopened_store.load_acquisition_unit(
            run.run_id,
            acquisition.acquisition_unit_id,
        ),
        snapshot=reopened_store.load_raw_snapshot(
            run.run_id,
            acquisition.acquisition_unit_id,
            snapshot.snapshot_id,
        ),
    )
    batch = FilesystemEvidenceBatchStore(reopened_store).save_batch(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        snapshot_id=snapshot.snapshot_id,
        records=evidence,
    )
    reopened_batch = FilesystemEvidenceBatchStore(
        FilesystemResearchRunStore(run_store.runtime_root)
    ).load_batch(batch.evidence_reference)

    assert raw_path.read_bytes() == golden_body == golden_path.read_bytes()
    assert len(occurrences) == len(evidence) == reopened_batch.evidence_count == 15
    assert [record.original_text for record in reopened_batch.records[:3]] == [
        "steam cleaner rental",
        "steam cleaner handheld",
        "steam cleaner for cars",
    ]
    assert [record.source_path for record in reopened_batch.records[:3]] == [
        "$.suggestions[0].value",
        "$.suggestions[1].value",
        "$.suggestions[2].value",
    ]
    assert {record.platform for record in reopened_batch.records} == {"GOOGLE"}
    assert {record.capability for record in reopened_batch.records} == {
        "GOOGLE_AUTOCOMPLETE"
    }


def test_tiktok_golden_raw_to_persisted_common_evidence(tmp_path: Path) -> None:
    golden_path = (
        PROJECT_ROOT
        / "data/raw/social/tiktok/tt15_search_suggestions/steam_cleaner.json"
    )
    golden_body = golden_path.read_bytes()
    run_store = FilesystemResearchRunStore(tmp_path / "runtime")
    run = run_store.create_run(product_seed="Steam Cleaner", market="US")
    acquisition = run_store.create_acquisition_unit(
        run_id=run.run_id,
        platform="TIKTOK",
        source="SCRAPE_CREATORS",
        capability="TIKTOK_SEARCH_SUGGESTIONS",
        request_context={"query": "Steam Cleaner", "research_market": "US"},
    )
    snapshot = run_store.save_raw_snapshot(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        body=golden_body,
    )

    reopened_store = FilesystemResearchRunStore(run_store.runtime_root)
    raw_path = reopened_store.locate_raw_snapshot(snapshot.raw_reference)
    occurrences = adapt_tiktok_search_suggestions(
        read_json(raw_path),
        raw_reference=snapshot.raw_reference,
    )
    evidence = map_tiktok_search_suggestions_evidence(
        occurrences,
        run=reopened_store.load_run(run.run_id),
        acquisition=reopened_store.load_acquisition_unit(
            run.run_id,
            acquisition.acquisition_unit_id,
        ),
        snapshot=reopened_store.load_raw_snapshot(
            run.run_id,
            acquisition.acquisition_unit_id,
            snapshot.snapshot_id,
        ),
    )
    batch = FilesystemEvidenceBatchStore(reopened_store).save_batch(
        run_id=run.run_id,
        acquisition_unit_id=acquisition.acquisition_unit_id,
        snapshot_id=snapshot.snapshot_id,
        records=evidence,
    )
    reopened_batch = FilesystemEvidenceBatchStore(
        FilesystemResearchRunStore(run_store.runtime_root)
    ).load_batch(batch.evidence_reference)

    assert raw_path.read_bytes() == golden_body == golden_path.read_bytes()
    assert len(occurrences) == len(evidence) == reopened_batch.evidence_count == 10
    assert [record.original_text for record in reopened_batch.records[:3]] == [
        "steam cleaner for car",
        "steam cleaner",
        "steam cleaners for everything",
    ]
    assert [record.source_path for record in reopened_batch.records[:3]] == [
        "$.suggestions[0].text",
        "$.suggestions[1].text",
        "$.suggestions[2].text",
    ]
    assert {record.platform for record in reopened_batch.records} == {"TIKTOK"}
    assert {record.capability for record in reopened_batch.records} == {
        "TIKTOK_SEARCH_SUGGESTIONS"
    }
    assert {record.query_context for record in reopened_batch.records} == {
        "Steam Cleaner"
    }
