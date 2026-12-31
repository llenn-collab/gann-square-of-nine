"""The invariants of tests/invariants.yaml, checked through calculate alone."""

from collections import Counter

from gann_square_of_nine import calculate


def column(side, operation, **numbers):
    inputs = {"module": "column_square", "operation": operation, **numbers,
              "input_ports": {"calendrical": None}}
    request = {"boundary_params": {"column_side": side}, "inputs": inputs,
               "lineage_profile": "odd_square_center_1"}
    return calculate(request).output["result"]


def cells():
    """(side, square_number, its cells) for squares 1 to 9 of side 9 and square 1 of side 19."""
    for side, number in [(9, n) for n in range(1, 10)] + [(19, 1)]:
        bounds = column(side, "square_bounds", square_number=number)
        values = range(bounds["first_value"], bounds["last_value"] + 1)
        yield side, number, {v: column(side, "locate_cell", cell_value=v) for v in values}


def test_inv_09_every_place_once():
    for side, number, square in cells():
        assert {c["square_number"] for c in square.values()} == {number}
        places = sorted((c["column"], c["row"]) for c in square.values())
        assert places == [(x, y) for x in range(1, side + 1) for y in range(1, side + 1)]


def test_inv_10_value_from_its_place():
    for side, number, square in cells():
        for value, cell in square.items():
            assert value == (number - 1) * side * side + (cell["column"] - 1) * side + cell["row"]


def test_inv_11_each_line_has_side_cells():
    for side, _, square in cells():
        counts = Counter(line for cell in square.values() for line in cell["line_ids"])
        assert len(counts) == (2 if side == 9 else 4)
        assert set(counts.values()) == {side}
