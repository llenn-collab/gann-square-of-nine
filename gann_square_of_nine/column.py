"""column_square: CS-1 to CS-6."""

from .contract import MAX_WHOLE, WITS, Call, Module, Operation, Rejected, Steps, one_of
from .tables import COLUMN_LINES

# line id -> (clause, its condition, the test)
_LINES = {
    "diagonal_up": ("CS-3a", "row = column", lambda column, row, s: row == column),
    "diagonal_down": ("CS-3b", "row + column = s + 1", lambda column, row, s: row + column == s + 1),
    "middle_row": ("CS-3c", "row = 10", lambda column, row, s: row == 10),
    "middle_column": ("CS-3d", "column = 10", lambda column, row, s: column == 10),
}


def _highest(side: int) -> int:
    return 361 if side == 19 else MAX_WHOLE  # CS-4


def _locate_cell(call: Call, steps: Steps) -> dict:
    value, side = call.numbers["cell_value"], call.params["column_side"]
    if not 1 <= value <= _highest(side):
        raise Rejected("E_VALUE_RANGE")
    before, r = divmod(value - 1, side * side)
    column, row = r // side + 1, r % side + 1
    place = {"square_number": before + 1, "column": column, "row": row}
    steps.add(
        "CS-1",
        "r = (cell_value - 1) mod (s*s); square_number = (cell_value - 1) div (s*s) + 1; "
        "column = r div s + 1; row = r mod s + 1",
        WITS + "plates pp. 403 and 404; text p. 392",
        {"cell_value": value, "column_side": side},
        dict(place),
        remainders={"square_number": r, "column": r % side},
    )
    line_ids = [line for line in COLUMN_LINES[side] if _LINES[line][2](column, row, side)]
    found = [(_LINES[line][0], _LINES[line][1], [line]) for line in line_ids]
    for rule_ref, formula, ids in found or [("CS-3", "row for column, row, column_side", [])]:
        steps.add(
            rule_ref, formula, WITS + "plate p. 403; text p. 392",
            {"column": column, "row": row, "column_side": side},
            {"line_ids": ids}, table_ref="column_lines",
        )
    return {**place, "line_ids": line_ids}


def _square_bounds(call: Call, steps: Steps) -> dict:
    number, side = call.numbers["square_number"], call.params["column_side"]
    last = number * side * side
    if number < 1 or last > _highest(side):
        raise Rejected("E_VALUE_RANGE")
    bounds = {"first_value": last - side * side + 1, "last_value": last}
    steps.add(
        "CS-2", "last_value = square_number * s*s; first_value = last_value - s*s + 1",
        WITS + "text pp. 390 and 391",
        {"square_number": number, "column_side": side}, dict(bounds),
    )
    return {"square_number": number, **bounds}


COLUMN = Module(
    profiles={"odd_square_center_1": {"column_side": one_of(9, 19)}},
    operations={
        "locate_cell": Operation(("cell_value",), _locate_cell),
        "square_bounds": Operation(("square_number",), _square_bounds),
    },
)
