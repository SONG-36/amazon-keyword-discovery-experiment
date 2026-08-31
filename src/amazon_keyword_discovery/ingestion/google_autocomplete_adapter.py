"""Adapt Google Autocomplete payloads into source-specific occurrences."""

from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class GoogleAutocompleteSuggestionOccurrence:
    """A suggestion occurrence parsed from one Google Autocomplete payload."""

    original_text: str
    suggestion_type: str
    relevance: int
    query: str
    engine: str
    country: str
    language: str
    occurrence_index: int
    value_path: str
    raw_reference: str


def adapt_google_autocomplete(
    raw: object,
    *,
    raw_reference: str,
) -> tuple[GoogleAutocompleteSuggestionOccurrence, ...]:
    """Validate a Google Autocomplete payload and return suggestion occurrences."""
    if not isinstance(raw, Mapping):
        raise TypeError("raw must be a mapping")

    if "search_parameters" not in raw:
        raise ValueError("search_parameters is required")
    search_parameters = raw["search_parameters"]
    if not isinstance(search_parameters, Mapping):
        raise TypeError("search_parameters must be a mapping")

    engine = _required_string(search_parameters, "engine", "search_parameters.engine")
    if engine != "google_autocomplete":
        raise ValueError("search_parameters.engine must equal 'google_autocomplete'")
    query = _required_string(search_parameters, "q", "search_parameters.q")
    country = _required_string(search_parameters, "gl", "search_parameters.gl")
    language = _required_string(search_parameters, "hl", "search_parameters.hl")

    if "suggestions" not in raw:
        raise ValueError("suggestions is required")
    suggestions = raw["suggestions"]
    if not isinstance(suggestions, list):
        raise TypeError("suggestions must be a list")

    occurrences = []
    for index, suggestion in enumerate(suggestions):
        record_path = f"suggestions[{index}]"
        if not isinstance(suggestion, Mapping):
            raise TypeError(f"{record_path} must be a mapping")

        original_text = _required_string(suggestion, "value", f"{record_path}.value")
        suggestion_type = _required_string(suggestion, "type", f"{record_path}.type")
        relevance = _required_integer(
            suggestion,
            "relevance",
            f"{record_path}.relevance",
        )
        occurrences.append(
            GoogleAutocompleteSuggestionOccurrence(
                original_text=original_text,
                suggestion_type=suggestion_type,
                relevance=relevance,
                query=query,
                engine=engine,
                country=country,
                language=language,
                occurrence_index=index,
                value_path=f"$.suggestions[{index}].value",
                raw_reference=raw_reference,
            )
        )

    return tuple(occurrences)


def _required_string(mapping: Mapping[object, object], key: str, path: str) -> str:
    if key not in mapping:
        raise ValueError(f"{path} is required")
    value = mapping[key]
    if not isinstance(value, str):
        raise TypeError(f"{path} must be a string")
    return value


def _required_integer(mapping: Mapping[object, object], key: str, path: str) -> int:
    if key not in mapping:
        raise ValueError(f"{path} is required")
    value = mapping[key]
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{path} must be an integer")
    return value
