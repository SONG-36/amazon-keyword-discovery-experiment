"""Adapt TikTok TT-15 payloads into source-specific occurrences."""

from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class TikTokSearchSuggestionOccurrence:
    """A suggestion occurrence parsed from one TikTok TT-15 payload."""

    original_text: str
    language: str
    position: int
    score: int | float
    occurrence_index: int
    text_path: str
    raw_reference: str


def adapt_tiktok_search_suggestions(
    raw: object,
    *,
    raw_reference: str,
) -> tuple[TikTokSearchSuggestionOccurrence, ...]:
    """Validate a TikTok TT-15 payload and return suggestion occurrences."""
    if not isinstance(raw, Mapping):
        raise TypeError("raw must be a mapping")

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

        original_text = _required_string(suggestion, "text", f"{record_path}.text")
        language = _required_string(suggestion, "language", f"{record_path}.language")
        position = _required_integer(suggestion, "position", f"{record_path}.position")
        score = _required_number(suggestion, "score", f"{record_path}.score")
        occurrences.append(
            TikTokSearchSuggestionOccurrence(
                original_text=original_text,
                language=language,
                position=position,
                score=score,
                occurrence_index=index,
                text_path=f"$.suggestions[{index}].text",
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


def _required_number(
    mapping: Mapping[object, object],
    key: str,
    path: str,
) -> int | float:
    if key not in mapping:
        raise ValueError(f"{path} is required")
    value = mapping[key]
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError(f"{path} must be a number")
    return value
