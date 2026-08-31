import pytest

from amazon_keyword_discovery.ingestion.tiktok_search_suggestions_adapter import (
    TikTokSearchSuggestionOccurrence,
    adapt_tiktok_search_suggestions,
)


def _raw_with(suggestions: object) -> dict[str, object]:
    return {"success": True, "suggestions": suggestions}


def test_adapt_tiktok_suggestions_returns_source_occurrences() -> None:
    raw = _raw_with(
        [
            {
                "text": "steam cleaner for car",
                "language": "en",
                "position": 0,
                "score": 0.019586615,
            }
        ]
    )

    result = adapt_tiktok_search_suggestions(raw, raw_reference="raw/tiktok.json")

    assert result == (
        TikTokSearchSuggestionOccurrence(
            original_text="steam cleaner for car",
            language="en",
            position=0,
            score=0.019586615,
            occurrence_index=0,
            text_path="$.suggestions[0].text",
            raw_reference="raw/tiktok.json",
        ),
    )
    assert not hasattr(result[0], "query")


def test_empty_suggestions_returns_empty_tuple() -> None:
    assert adapt_tiktok_search_suggestions(_raw_with([]), raw_reference="raw.json") == ()


def test_missing_suggestions_fails() -> None:
    with pytest.raises(ValueError, match="suggestions is required"):
        adapt_tiktok_search_suggestions({"success": True}, raw_reference="raw.json")


@pytest.mark.parametrize("suggestions", [None, {}, "not a list"])
def test_non_list_suggestions_fail(suggestions: object) -> None:
    with pytest.raises(TypeError, match="suggestions must be a list"):
        adapt_tiktok_search_suggestions(
            _raw_with(suggestions),
            raw_reference="raw.json",
        )


@pytest.mark.parametrize(
    ("suggestion", "message"),
    [
        (
            {"language": "en", "position": 0, "score": 0.1},
            r"suggestions\[0\]\.text is required",
        ),
        (
            {"text": None, "language": "en", "position": 0, "score": 0.1},
            r"suggestions\[0\]\.text must be a string",
        ),
        (
            {"text": "steam cleaner", "language": "en", "position": True, "score": 0.1},
            r"suggestions\[0\]\.position must be an integer",
        ),
        (
            {"text": "steam cleaner", "language": "en", "position": 0, "score": "high"},
            r"suggestions\[0\]\.score must be a number",
        ),
    ],
)
def test_malformed_suggestion_fails(
    suggestion: object,
    message: str,
) -> None:
    with pytest.raises((TypeError, ValueError), match=message):
        adapt_tiktok_search_suggestions(
            _raw_with([suggestion]),
            raw_reference="raw.json",
        )


def test_duplicate_text_and_original_format_are_preserved() -> None:
    original_text = " Steam Cleaner For Car "
    raw = _raw_with(
        [
            {"text": original_text, "language": "en", "position": 0, "score": 0.2},
            {"text": original_text, "language": "en", "position": 1, "score": 0.1},
        ]
    )

    result = adapt_tiktok_search_suggestions(raw, raw_reference="raw.json")

    assert [item.original_text for item in result] == [original_text, original_text]
    assert [item.occurrence_index for item in result] == [0, 1]
    assert [item.text_path for item in result] == [
        "$.suggestions[0].text",
        "$.suggestions[1].text",
    ]
