import pytest

from amazon_keyword_discovery.ingestion.google_autocomplete_adapter import (
    GoogleAutocompleteSuggestionOccurrence,
    adapt_google_autocomplete,
)


def _raw_with(suggestions: object) -> dict[str, object]:
    return {
        "search_parameters": {
            "engine": "google_autocomplete",
            "q": "Steam Cleaner",
            "gl": "us",
            "hl": "en",
        },
        "suggestions": suggestions,
    }


def test_adapt_google_autocomplete_returns_source_occurrences() -> None:
    raw = _raw_with(
        [
            {"value": "steam cleaner rental", "type": "QUERY", "relevance": 700},
            {"value": "steam cleaner handheld", "type": "QUERY", "relevance": 601},
        ]
    )

    result = adapt_google_autocomplete(raw, raw_reference="raw/google.json")

    assert result == (
        GoogleAutocompleteSuggestionOccurrence(
            original_text="steam cleaner rental",
            suggestion_type="QUERY",
            relevance=700,
            query="Steam Cleaner",
            engine="google_autocomplete",
            country="us",
            language="en",
            occurrence_index=0,
            value_path="$.suggestions[0].value",
            raw_reference="raw/google.json",
        ),
        GoogleAutocompleteSuggestionOccurrence(
            original_text="steam cleaner handheld",
            suggestion_type="QUERY",
            relevance=601,
            query="Steam Cleaner",
            engine="google_autocomplete",
            country="us",
            language="en",
            occurrence_index=1,
            value_path="$.suggestions[1].value",
            raw_reference="raw/google.json",
        ),
    )


def test_empty_suggestions_returns_empty_tuple() -> None:
    assert adapt_google_autocomplete(_raw_with([]), raw_reference="raw.json") == ()


def test_missing_suggestions_fails() -> None:
    raw = _raw_with([])
    del raw["suggestions"]

    with pytest.raises(ValueError, match="suggestions is required"):
        adapt_google_autocomplete(raw, raw_reference="raw.json")


@pytest.mark.parametrize("suggestions", [None, {}, "not a list"])
def test_non_list_suggestions_fail(suggestions: object) -> None:
    with pytest.raises(TypeError, match="suggestions must be a list"):
        adapt_google_autocomplete(_raw_with(suggestions), raw_reference="raw.json")


@pytest.mark.parametrize(
    ("suggestion", "message"),
    [
        ({"type": "QUERY", "relevance": 1}, r"suggestions\[0\]\.value is required"),
        (
            {"value": None, "type": "QUERY", "relevance": 1},
            r"suggestions\[0\]\.value must be a string",
        ),
        (
            {"value": "steam cleaner", "type": "QUERY", "relevance": True},
            r"suggestions\[0\]\.relevance must be an integer",
        ),
    ],
)
def test_malformed_suggestion_fails(
    suggestion: object,
    message: str,
) -> None:
    with pytest.raises((TypeError, ValueError), match=message):
        adapt_google_autocomplete(_raw_with([suggestion]), raw_reference="raw.json")


def test_duplicate_text_and_original_format_are_preserved() -> None:
    original_text = " Steam Cleaner Rental "
    raw = _raw_with(
        [
            {"value": original_text, "type": "QUERY", "relevance": 700},
            {"value": original_text, "type": "QUERY", "relevance": 699},
        ]
    )

    result = adapt_google_autocomplete(raw, raw_reference="raw.json")

    assert [item.original_text for item in result] == [original_text, original_text]
    assert [item.occurrence_index for item in result] == [0, 1]
    assert [item.value_path for item in result] == [
        "$.suggestions[0].value",
        "$.suggestions[1].value",
    ]
