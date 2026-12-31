"""spiral_square: odd square CK-1 to CK-6, even square CK-9 to CK-15, SP-1, SP-2."""

from collections.abc import Callable
from math import isqrt

from .contract import MAX_WHOLE, WITS, Call, Module, Operation, Rejected, Steps, one_of, whole_from
from .tables import ray

_CHART = WITS + "chart p. 402"
_SERIES = WITS + "text p. 391; chart p. 402"
_PLATES = WITS + "plates pp. 415 to 417"
_CORNERS = (2, 6, 10, 14)  # CK-14a: the only lines through even-square cell centers


def _zero_index(ring: int) -> int:
    return 4 * ring * ring - 3 * ring + 1  # CK-3


def _grid(k: int, m: int) -> tuple[str, str, int, int]:
    """CK-4: clause, formula, grid_x, grid_y."""
    if k == 0:
        return "CK-4a", "grid_x = 0; grid_y = 0", 0, 0
    if m <= k:
        return "CK-4b", "grid_x = -k; grid_y = m", -k, m
    if m <= 3 * k:
        return "CK-4c", "grid_x = m - 2k; grid_y = k", m - 2 * k, k
    if m <= 5 * k:
        return "CK-4d", "grid_x = k; grid_y = 4k - m", k, 4 * k - m
    if m <= 7 * k:
        return "CK-4e", "grid_x = 6k - m; grid_y = -k", 6 * k - m, -k
    return "CK-4f", "grid_x = -k; grid_y = m - 8k", -k, m - 8 * k


def _locate_cell(call: Call, steps: Steps) -> dict:
    value, center = call.numbers["cell_value"], call.params["center_value"]
    if not center <= value <= MAX_WHOLE:
        raise Rejected("E_VALUE_RANGE")
    index = value - center + 1
    steps.add(
        "CK-1", "spiral_index = cell_value - center_value + 1", WITS + "p. 391",
        {"cell_value": value, "center_value": center}, {"spiral_index": index},
    )
    root = isqrt(index - 1)
    ring, remainder = divmod(root + 1, 2)
    length = 8 * ring or None
    steps.add(
        "CK-2", "ring = (isqrt(spiral_index - 1) + 1) div 2", _CHART,
        {"spiral_index": index}, {"ring": ring, "ring_length": length},
        intermediates={"square_root_floor": root}, remainders={"ring": remainder},
    )
    step = None
    if ring:
        zero = _zero_index(ring)
        step = (index - zero) % length
        steps.add(
            "CK-3", "ring_step = spiral_index - zero_index", _CHART,
            {"spiral_index": index, "ring": ring}, {"ring_step": step},
            intermediates={"zero_index": zero},
        )
    rule, formula, x, y = _grid(ring, step)
    steps.add(rule, formula, _CHART, {"ring": ring, "ring_step": step}, {"grid_x": x, "grid_y": y})
    line, table, remainders = None, "rays", {}
    if not ring:
        rule, formula, table = "CK-5c", "center: no line", None
    else:
        formula = "2 * ring_step / ring"
        quotient, left = divmod(2 * step, ring)
        rule, line = ("CK-5b", None) if left else ("CK-5a", quotient)
        remainders = {"ray_index": left}
    steps.add(rule, formula, _CHART, {"ring": ring, "ring_step": step}, ray(line),
              table_ref=table, remainders=remainders)
    return {
        "spiral_index": index, "ring": ring, "ring_length": length, "ring_step": step,
        "grid_x": x, "grid_y": y, **ray(line),
    }


def _checked_rings(numbers: dict) -> tuple[int, int, int]:
    """CK-7 checks 5 and then 6."""
    line, first, last = numbers["ray_index"], numbers["ring_from"], numbers["ring_to"]
    if first < 1 or last < first:
        raise Rejected("E_RING_RANGE")
    if not 0 <= line <= 15:
        raise Rejected("E_RAY_RANGE")
    return line, first, last


def _value_on_line(line: int, ring: int, center: int) -> tuple[int, int, int]:
    """CK-6a, then CK-1 reversed: zero_index, ring_step, cell_value."""
    zero, step = _zero_index(ring), line * ring // 2
    index = zero + step - (8 * ring if step > 7 * ring else 0)
    return zero, step, index - 1 + center


def _ray_series(call: Call, steps: Steps) -> dict:
    line, first, last = _checked_rings(call.numbers)
    center = call.params["center_value"]
    # Cells rise with the ring, so the last listed one bounds them all, and the loop.
    top = last - (line * last) % 2
    if last > MAX_WHOLE or (top >= first and _value_on_line(line, top, center)[2] > MAX_WHOLE):
        raise Rejected("E_VALUE_RANGE")
    steps.add("SP-2", "row for ray_index", _CHART, {"ray_index": line}, ray(line), table_ref="rays")
    cells = []
    for ring in range(first, last + 1):
        if line * ring % 2:
            steps.add(
                "CK-6b", "ray_index * ring is odd: no cell", _SERIES,
                {"ray_index": line, "ring": ring}, {}, remainders={"ring_step": 1},
            )
            continue
        zero, step, value = _value_on_line(line, ring, center)
        cells.append({"ring": ring, "cell_value": value})
        steps.add(
            "CK-6a",
            "ring_step = ray_index * ring / 2; cell_value = zero_index + ring_step "
            "(- 8 * ring when ring_step > 7 * ring) - 1 + center_value",
            _SERIES, {"ray_index": line, "ring": ring, "center_value": center},
            {"ring": ring, "cell_value": value},
            intermediates={"zero_index": zero, "ring_step": step},
        )
    return {**ray(line), "cells": cells}


def _skip(a: int) -> int:
    return a if a < 0 else a + 1  # CK-12: grid coordinates are never 0


def _even_grid(k: int, s: int) -> tuple[str, str, int, int]:
    """CK-12a to e: clause, formula, grid_x, grid_y."""
    if s <= k - 1:
        return "CK-12a", "grid_x = -k; grid_y = s + 1", -k, s + 1
    if s <= 3 * k - 2:
        return "CK-12b", "grid_x = skip(s - 2k + 1); grid_y = k", _skip(s - 2 * k + 1), k
    if s <= 5 * k - 3:
        return "CK-12c", "grid_x = k; grid_y = -skip(s - 4k + 2)", k, -_skip(s - 4 * k + 2)
    if s <= 7 * k - 4:
        return "CK-12d", "grid_x = -skip(s - 6k + 3); grid_y = -k", -_skip(s - 6 * k + 3), -k
    return "CK-12e", "grid_x = -k; grid_y = s - 8k + 4", -k, s - 8 * k + 4


def _price(call: Call, value: int) -> int:
    return call.params["price_base"] + call.params["price_step"] * value  # CK-15


def _price_step(call: Call, steps: Steps, value: int) -> int:
    price = _price(call, value)
    steps.add(
        "CK-15", "price = price_base + price_step * cell_value", _PLATES,
        {"cell_value": value, "price_base": call.params["price_base"],
         "price_step": call.params["price_step"]}, {"price": price},
    )
    return price


def _locate_even(call: Call, steps: Steps) -> dict:
    value, layout = call.numbers["cell_value"], call.params["chart_layout"]
    if not 1 <= value <= MAX_WHOLE or _price(call, value) > MAX_WHOLE:
        raise Rejected("E_VALUE_RANGE")
    steps.add("CK-9", "spiral_index = cell_value", _PLATES, {"cell_value": value}, {"spiral_index": value})
    root = isqrt(value - 1)
    ring, remainder = divmod(root + 2, 2)
    length = 8 * ring - 4
    steps.add(
        "CK-10", "ring = (isqrt(spiral_index - 1) + 2) div 2", _PLATES,
        {"spiral_index": value}, {"ring": ring, "ring_length": length},
        intermediates={"square_root_floor": root}, remainders={"ring": remainder},
    )
    step = value - (2 * ring - 2) ** 2 - 1
    steps.add(
        "CK-11", "ring_step = spiral_index - (2 * ring - 2)^2 - 1", _PLATES,
        {"spiral_index": value, "ring": ring}, {"ring_step": step},
    )
    rule, formula, x, y = _even_grid(ring, step)
    steps.add(rule, formula, _PLATES, {"ring": ring, "ring_step": step}, {"grid_x": x, "grid_y": y})
    if layout == "clockwise_from_left":
        rule, formula, locus, turned = "CK-12f", "grid_x = grid_x", "plate p. 415", x
    else:
        rule, formula, locus, turned = "CK-12g", "grid_x = -grid_x", "plates pp. 416 and 417", -x
    steps.add(rule, formula, WITS + locus, {"grid_x": x, "chart_layout": layout}, {"grid_x": turned})
    quotient, left = divmod(4 * step + 2, 2 * ring - 1)
    line = None if left else quotient
    steps.add(
        "CK-13b" if left else "CK-13a", "(4 * ring_step + 2) / (2 * ring - 1)", _PLATES,
        {"ring": ring, "ring_step": step}, ray(line), table_ref="rays", remainders={"ray_index": left},
    )
    price = _price_step(call, steps, value)
    return {
        "spiral_index": value, "ring": ring, "ring_length": length, "ring_step": step,
        "grid_x": turned, "grid_y": y, **ray(line), "price": price,
    }


def _corner_value(line: int, ring: int) -> int:
    return (2 * ring - 2) ** 2 + 1 + (line * (2 * ring - 1) - 2) // 4  # CK-14a


def _even_series(call: Call, steps: Steps) -> dict:
    line, first, last = _checked_rings(call.numbers)
    listed = line in _CORNERS
    # Cells and prices rise with the ring, so ring_to bounds them all, and the loop.
    if last > MAX_WHOLE or (listed and max(_corner_value(line, last), _price(call, _corner_value(line, last))) > MAX_WHOLE):
        raise Rejected("E_VALUE_RANGE")
    steps.add("SP-2", "row for ray_index", _PLATES, {"ray_index": line}, ray(line), table_ref="rays")
    cells = []
    if not listed:
        steps.add(
            "CK-14b", "no cell on any ring", WITS + "plate p. 417",
            {"ray_index": line, "ring_from": first, "ring_to": last}, {"cells": []},
        )
    else:
        for ring in range(first, last + 1):
            value = _corner_value(line, ring)
            steps.add(
                "CK-14a", "cell_value = (2 * ring - 2)^2 + 1 + (ray_index * (2 * ring - 1) - 2) div 4",
                WITS + "plate p. 417", {"ray_index": line, "ring": ring}, {"ring": ring, "cell_value": value},
            )
            cells.append({"ring": ring, "cell_value": value, "price": _price_step(call, steps, value)})
    return {**ray(line), "cells": cells}


def _by_profile(odd, even) -> Callable[[Call, Steps], dict]:
    return lambda call, steps: (odd if call.profile == "odd_square_center_1" else even)(call, steps)


SPIRAL = Module(
    profiles={
        "odd_square_center_1": {"center_value": one_of(0, 1)},
        "even_square_center_4": {
            "chart_layout": one_of("clockwise_from_left", "counterclockwise_from_right"),
            "price_base": whole_from(0),
            "price_step": whole_from(1),
        },
    },
    operations={
        "locate_cell": Operation(("cell_value",), _by_profile(_locate_cell, _locate_even)),
        "ray_series": Operation(("ray_index", "ring_from", "ring_to"), _by_profile(_ray_series, _even_series)),
    },
)
