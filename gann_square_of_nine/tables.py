"""The only reader of specs/tables/."""

import json
from pathlib import Path

# shortcut: reads specs/ from the checkout, bundle the tables when this is published as a package
_TABLES = Path(__file__).parents[1] / "specs" / "tables"


def _rows(name: str) -> list[dict]:
    return json.loads((_TABLES / f"{name}.json").read_text(encoding="utf-8"))["rows"]


_RAYS = {row["ray_index"]: row for row in _rows("rays")}

COLUMN_LINES: dict[int, list[str]] = {}
for _row in _rows("column_lines"):
    COLUMN_LINES.setdefault(_row["column_side"], []).append(_row["line_id"])


def ray(ray_index: int | None) -> dict:
    if ray_index is None:
        return {"ray_index": None, "ray_class": None, "angle": None}
    row = _RAYS[ray_index]
    return {"ray_index": ray_index, "ray_class": row["ray_class"], "angle": dict(row["angle"])}

SEASON_DATES: dict[tuple[str, int], str] = {
    (row["season_start"], row["ray_index"]): row["month_day"] for row in _rows("season_dates")
}
SEASON_HOURS: dict[int, str] = {row["ray_index"]: row["chart_hour"] for row in _rows("season_hours")}
