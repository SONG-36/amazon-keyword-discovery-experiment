"""Read raw JSON files without interpreting their contents."""

import json
from pathlib import Path


def read_json(path: str | Path) -> object:
    """Parse a UTF-8 JSON file and return its original JSON value."""
    with Path(path).open(encoding="utf-8") as file:
        return json.load(file)
