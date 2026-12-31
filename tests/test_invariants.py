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


def spiral(operation, center=1, **numbers):
    inputs = {"module": "spiral_square", "operation": operation, **numbers,
              "input_ports": {"calendrical": None}}
    request = {"boundary_params": {"center_value": center}, "inputs": inputs,
               "lineage_profile": "odd_square_center_1"}
    return calculate(request).output["result"]


def cell(value, center=1):
    return spiral("locate_cell", center, cell_value=value)


def series(line, ring_from, ring_to, center=1):
    return spiral("ray_series", center, ray_index=line, ring_from=ring_from, ring_to=ring_to)["cells"]


def place(result):
    return result["grid_x"], result["grid_y"]


def test_inv_01_every_grid_place_once():
    places = sorted(place(cell(v)) for v in range(1, 1090))
    assert places == [(x, y) for x in range(-16, 17) for y in range(-16, 17)]


def test_inv_02_next_cells_share_a_side():
    places = [place(cell(v)) for v in range(1, 1090)]
    assert all(abs(a - c) + abs(b - d) == 1 for (a, b), (c, d) in zip(places, places[1:]))


def test_inv_03_ring_size_and_close():
    rings = [cell(v)["ring"] for v in range(1, 1090)]
    for k in range(1, 17):
        assert rings.count(k) == 8 * k
        assert cell((2 * k + 1) ** 2)["ring"] == k
        assert cell((2 * k + 1) ** 2 + 1)["ring"] == k + 1


def test_inv_04_odd_squares_on_line_14():
    assert all(cell((2 * k + 1) ** 2)["ray_index"] == 14 for k in range(1, 17))


def test_inv_05_half_turn_is_opposite():
    for value in range(2, 1090):
        start = cell(value)
        line, k = start["ray_index"], start["ring"]
        if line is None:
            continue
        ring_start = (2 * k - 1) ** 2 + 1
        other = cell(ring_start + (value - ring_start + 4 * k) % (8 * k))
        assert other["ray_index"] == (line + 8) % 16
        assert place(other) == (-start["grid_x"], -start["grid_y"])


def test_inv_06_cells_per_line():
    for line in range(16):
        rings = [c["ring"] for c in series(line, 1, 40)]
        assert rings == [k for k in range(1, 41) if line % 2 == 0 or k % 2 == 0]


def test_inv_07_series_cells_locate_back():
    for line in range(16):
        for listed in series(line, 1, 40):
            found = cell(listed["cell_value"])
            assert (found["ring"], found["ray_index"]) == (listed["ring"], line)


def test_inv_08_center_zero_shifts_values_only():
    def same(value):
        one, zero = cell(value), cell(value - 1, 0)
        assert one == zero

    for value in range(1, 1090):
        same(value)
    for line in range(16):
        lowered = [{**c, "cell_value": c["cell_value"] - 1} for c in series(line, 1, 16)]
        assert series(line, 1, 16, center=0) == lowered
