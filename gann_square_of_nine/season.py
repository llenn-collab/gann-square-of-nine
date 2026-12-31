"""season_ring: SR-1 to SR-3."""

import re
from datetime import date

from .contract import WITS, Call, Module, Operation, Rejected, Steps, one_of
from .tables import SEASON_DATES, SEASON_HOURS, ray

_DATES_LOCUS = WITS + "charts pp. 402 and 415; text pp. 387 and 436"


def _hour(ray_index: int, steps: Steps) -> str:
    hour = SEASON_HOURS[ray_index]
    steps.add(
        "SR-3", "row for ray_index", WITS + "charts pp. 402 and 415",
        {"ray_index": ray_index}, {"chart_hour": hour}, table_ref="season_hours",
    )
    return hour


def _ray_date(call: Call, steps: Steps) -> dict:
    index, start = call.numbers["ray_index"], call.params["season_start"]
    if not 0 <= index <= 15:
        raise Rejected("E_RAY_RANGE")
    line = ray(index)
    steps.add("SR-1", "row for ray_index", WITS + "chart p. 402", {"ray_index": index}, ray(index), table_ref="rays")
    month_day = SEASON_DATES.get((start, index))
    steps.add(
        "SR-1b" if month_day is None else "SR-1a", "row for season_start, ray_index", _DATES_LOCUS,
        {"season_start": start, "ray_index": index}, {"month_day": month_day}, table_ref="season_dates",
    )
    return {**line, "month_day": month_day, "chart_hour": _hour(index, steps)}


def _month_day(port: object) -> str:
    if isinstance(port, dict) and set(port) == {"month_day"}:
        text = port["month_day"]
        if isinstance(text, str) and re.fullmatch("[0-9]{2}-[0-9]{2}", text):
            try:
                date.fromisoformat("2000-" + text)  # a leap year, so 29 February passes
                return text
            except ValueError:
                pass
    raise Rejected("E_DATE_INVALID")


def _locate_date(call: Call, steps: Steps) -> dict:
    month_day, start = _month_day(call.calendrical), call.params["season_start"]
    inputs = {"season_start": start, "month_day": month_day}
    index = next((i for (s, i), day in SEASON_DATES.items() if (s, day) == (start, month_day)), None)
    if index is None:
        nothing = {**ray(None), "chart_hour": None}
        steps.add(
            "SR-2b", "row for season_start, month_day", "ADR-0006", inputs, dict(nothing), table_ref="season_dates",
        )
        return {"month_day": month_day, **nothing}
    steps.add(
        "SR-2a", "row for season_start, month_day", _DATES_LOCUS, inputs, {"ray_index": index},
        table_ref="season_dates",
    )
    line = ray(index)
    steps.add(
        "SR-2", "row for ray_index", WITS + "chart p. 402", {"ray_index": index},
        {"ray_class": line["ray_class"], "angle": dict(line["angle"])}, table_ref="rays",
    )
    return {"month_day": month_day, **line, "chart_hour": _hour(index, steps)}


_PARAMS = {"season_start": one_of("march_21_chart", "march_20_text")}

SEASON = Module(
    profiles={"odd_square_center_1": _PARAMS, "even_square_center_4": _PARAMS},
    operations={
        "ray_date": Operation(("ray_index",), _ray_date),
        "locate_date": Operation((), _locate_date, uses_calendrical=True),
    },
)
