import pytest

from amazon_keyword_discovery.ingestion.amazon_autocomplete_adapter import (
    AmazonAutocompleteSuggestionOccurrence,
    adapt_amazon_autocomplete,
)


def _raw_with(suggestions: object) -> dict[str, object]:
    return {
        "search_parameters": {
            "engine": "amazon_autocomplete",
            "k": "Steam Cleaner",
            "amazon_domain": "amazon.com",
        },
        "suggestions": suggestions,
    }


def test_adapt_amazon_autocomplete_returns_source_occurrences() -> None:
    raw = _raw_with(
        [
            {"value": "steam cleaner", "type": "KEYWORD", "thumbnail": "image.jpg"},
            {"value": "steam cleaner for home", "type": "KEYWORD"},
        ]
    )

    result = adapt_amazon_autocomplete(raw, raw_reference="raw/autocomplete.json")

    assert result == (
        AmazonAutocompleteSuggestionOccurrence(
            original_text="steam cleaner",
            suggestion_type="KEYWORD",
            query="Steam Cleaner",
            engine="amazon_autocomplete",
            amazon_domain="amazon.com",
            occurrence_index=0,
            value_path="$.suggestions[0].value",
            raw_reference="raw/autocomplete.json",
        ),
        AmazonAutocompleteSuggestionOccurrence(
            original_text="steam cleaner for home",
            suggestion_type="KEYWORD",
            query="Steam Cleaner",
            engine="amazon_autocomplete",
            amazon_domain="amazon.com",
            occurrence_index=1,
            value_path="$.suggestions[1].value",
            raw_reference="raw/autocomplete.json",
        ),
    )


def test_optional_thumbnail_may_be_missing() -> None:
    raw = _raw_with([{"value": "steam cleaner", "type": "KEYWORD"}])

    result = adapt_amazon_autocomplete(raw, raw_reference="raw.json")

    assert len(result) == 1
    assert result[0].original_text == "steam cleaner"


def test_empty_suggestions_returns_empty_tuple() -> None:
    result = adapt_amazon_autocomplete(_raw_with([]), raw_reference="raw.json")

    assert result == ()


def test_missing_suggestions_fails() -> None:
    raw = _raw_with([])
    del raw["suggestions"]

    with pytest.raises(ValueError, match="suggestions is required"):
        adapt_amazon_autocomplete(raw, raw_reference="raw.json")


@pytest.mark.parametrize("suggestions", [None, {}, "not a list"])
def test_non_list_suggestions_fail(suggestions: object) -> None:
    with pytest.raises(TypeError, match="suggestions must be a list"):
        adapt_amazon_autocomplete(_raw_with(suggestions), raw_reference="raw.json")


def test_wrong_engine_fails() -> None:
    raw = _raw_with([])
    search_parameters = raw["search_parameters"]
    assert isinstance(search_parameters, dict)
    search_parameters["engine"] = "amazon"

    with pytest.raises(ValueError, match="engine must equal 'amazon_autocomplete'"):
        adapt_amazon_autocomplete(raw, raw_reference="raw.json")


@pytest.mark.parametrize(
    ("suggestion", "expected_error", "message"),
    [
        ({"type": "KEYWORD"}, ValueError, r"suggestions\[0\]\.value is required"),
        (
            {"value": None, "type": "KEYWORD"},
            TypeError,
            r"suggestions\[0\]\.value must be a string",
        ),
        (
            {"value": 42, "type": "KEYWORD"},
            TypeError,
            r"suggestions\[0\]\.value must be a string",
        ),
    ],
)
def test_invalid_suggestion_value_fails(
    suggestion: object,
    expected_error: type[Exception],
    message: str,
) -> None:
    with pytest.raises(expected_error, match=message):
        adapt_amazon_autocomplete(_raw_with([suggestion]), raw_reference="raw.json")


@pytest.mark.parametrize(
    ("suggestion", "expected_error", "message"),
    [
        ({"value": "steam cleaner"}, ValueError, r"suggestions\[0\]\.type is required"),
        (
            {"value": "steam cleaner", "type": None},
            TypeError,
            r"suggestions\[0\]\.type must be a string",
        ),
    ],
)
def test_invalid_suggestion_type_fails(
    suggestion: object,
    expected_error: type[Exception],
    message: str,
) -> None:
    with pytest.raises(expected_error, match=message):
        adapt_amazon_autocomplete(_raw_with([suggestion]), raw_reference="raw.json")


def test_non_mapping_suggestion_fails_with_index() -> None:
    with pytest.raises(TypeError, match=r"suggestions\[0\] must be a mapping"):
        adapt_amazon_autocomplete(_raw_with(["invalid"]), raw_reference="raw.json")


def test_duplicate_text_occurrences_are_preserved() -> None:
    raw = _raw_with(
        [
            {"value": "steam cleaner", "type": "KEYWORD"},
            {"value": "steam cleaner", "type": "KEYWORD"},
        ]
    )

    result = adapt_amazon_autocomplete(raw, raw_reference="raw.json")

    assert len(result) == 2
    assert [occurrence.occurrence_index for occurrence in result] == [0, 1]
    assert [occurrence.value_path for occurrence in result] == [
        "$.suggestions[0].value",
        "$.suggestions[1].value",
    ]


def test_original_text_is_not_normalized() -> None:
    original_text = " Steam Cleaner For Car "
    raw = _raw_with([{"value": original_text, "type": "CUSTOM_TYPE"}])

    result = adapt_amazon_autocomplete(raw, raw_reference="raw.json")

    assert result[0].original_text == original_text
    assert result[0].suggestion_type == "CUSTOM_TYPE"
