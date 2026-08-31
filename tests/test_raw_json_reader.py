import json
from pathlib import Path

import pytest

from amazon_keyword_discovery.ingestion.raw_json_reader import read_json


def test_read_json_returns_valid_object_without_normalizing(tmp_path: Path) -> None:
    raw_file = tmp_path / "valid.json"
    raw_file.write_text(
        '{"query": "Steam Cleaner", "items": [1, 2, 3]}',
        encoding="utf-8",
    )

    result = read_json(str(raw_file))

    assert result == {"query": "Steam Cleaner", "items": [1, 2, 3]}


def test_read_json_preserves_missing_null_and_empty_values(tmp_path: Path) -> None:
    raw_file = tmp_path / "missingness.json"
    raw_file.write_text(
        """{
            "explicit_null": null,
            "empty_string": "",
            "empty_array": [],
            "nested": {}
        }""",
        encoding="utf-8",
    )

    result = read_json(raw_file)

    assert isinstance(result, dict)
    assert result["explicit_null"] is None
    assert result["empty_string"] == ""
    assert result["empty_array"] == []
    assert result["nested"] == {}
    assert "missing_field" not in result


def test_read_json_raises_for_invalid_json(tmp_path: Path) -> None:
    raw_file = tmp_path / "invalid.json"
    raw_file.write_text('{"broken":', encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        read_json(raw_file)


def test_read_json_raises_for_missing_file(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.json"

    with pytest.raises(FileNotFoundError):
        read_json(missing_file)
