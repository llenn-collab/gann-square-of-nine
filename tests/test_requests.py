import pytest

from gann_square_of_nine import MalformedRequest, calculate


def column(cell_value=41, **changes):
    return {
        "boundary_params": {"column_side": 9},
        "inputs": {
            "module": "column_square",
            "operation": "locate_cell",
            "cell_value": cell_value,
            "input_ports": {"calendrical": None},
        },
        "lineage_profile": "odd_square_center_1",
        **changes,
    }


def test_whole_float_is_the_same_chart():
    assert calculate(column(cell_value=41.0)) == calculate(column(cell_value=41))
    assert calculate(column(boundary_params={"column_side": 9.0})) == calculate(column())


@pytest.mark.parametrize("bad", ["41", True, None, [41], float("nan"), float("inf")])
def test_not_a_whole_number(bad):
    assert calculate(column(cell_value=bad)).output == {"error_code": "E_NOT_INTEGER"}


@pytest.mark.parametrize(
    "params",
    [None, {}, {"column_side": "9"}, {"column_side": 9, "extra": 1}, {"column_side": 10}],
)
def test_bad_params(params):
    assert calculate(column(boundary_params=params)).output == {"error_code": "E_PARAMS_INVALID"}


@pytest.mark.parametrize("profile", ["x", None, ["x"]])
def test_unknown_profile_comes_first(profile):
    request = column(cell_value="41", boundary_params={}, lineage_profile=profile)
    assert calculate(request).output == {"error_code": "E_PROFILE_UNSPECIFIED"}


def _inputs(**changes):
    return column(inputs={**column()["inputs"], **changes})


def _without(request, *path):
    target = request
    for key in path[:-1]:
        target = target[key]
    del target[path[-1]]
    return request


@pytest.mark.parametrize(
    "request_",
    [
        {},
        None,
        _without(column(), "inputs"),
        column(extra=1),
        column(inputs=[]),
        _inputs(module="x"),
        _inputs(module=["column_square"]),
        _inputs(operation="x"),
        _without(column(), "inputs", "cell_value"),
        _inputs(cel_value=1),
        _inputs(input_ports={}),
        _inputs(input_ports={"calendrical": None, "x": 1}),
        _inputs(input_ports={"calendrical": {"month_day": "03-21"}}),
    ],
)
def test_malformed_requests_raise(request_):
    with pytest.raises(MalformedRequest):
        calculate(request_)


def spiral(operation, **numbers):
    inputs = {"module": "spiral_square", "operation": operation, **numbers,
              "input_ports": {"calendrical": None}}
    return {"boundary_params": {"center_value": 1}, "inputs": inputs,
            "lineage_profile": "odd_square_center_1"}


def test_highest_cell():
    result = calculate(spiral("locate_cell", cell_value=9007199254740991)).output["result"]
    assert (result["ring"], result["ring_step"]) == (47453133, 71037633)
    assert (result["grid_x"], result["grid_y"]) == (-23868633, 47453133)


def test_series_stops_at_the_limit():
    def series(a, b, line=14):
        return calculate(spiral("ray_series", ray_index=line, ring_from=a, ring_to=b)).output

    assert series(47453132, 47453132)["result"]["cells"] == [{"ring": 47453132, "cell_value": 9007199136250225}]
    assert series(1, 47453133) == {"error_code": "E_VALUE_RANGE"}
    assert series(1, 10**18) == {"error_code": "E_VALUE_RANGE"}
    assert series(10**12 + 1, 10**12 + 1, line=1)["result"]["cells"] == []  # no cell listed, so no limit is passed
    assert series(10**18 + 1, 10**18 + 1, line=1) == {"error_code": "E_VALUE_RANGE"}


def test_changing_a_result_does_not_reach_later_ones():
    first = calculate(spiral("locate_cell", cell_value=7))
    first.output["result"]["angle"]["num"] = 0
    assert calculate(spiral("locate_cell", cell_value=7)).output["result"]["angle"] == {"num": 225, "den": 1}
    series = calculate(spiral("ray_series", ray_index=14, ring_from=1, ring_to=1))
    series.output["result"]["cells"][0]["cell_value"] = 0
    assert series.trace["steps"][1]["output"]["cell_value"] == 9


def even(operation, params=None, **numbers):
    request = spiral(operation, **numbers)
    request["lineage_profile"] = "even_square_center_4"
    request["boundary_params"] = {"chart_layout": "clockwise_from_left", "price_base": 0,
                                  "price_step": 1, **(params or {})}
    return request


def test_highest_even_cell():
    result = calculate(even("locate_cell", cell_value=9007199254740991)).output["result"]
    assert (result["ring"], result["ring_step"]) == (47453133, 308303294)
    assert (result["grid_x"], result["grid_y"]) == (-23584500, -47453133)


def test_even_line_without_cells_is_quick():
    assert calculate(even("ray_series", ray_index=0, ring_from=1, ring_to=10**15)).output["result"]["cells"] == []
    output = calculate(even("ray_series", ray_index=0, ring_from=1, ring_to=10**18)).output
    assert output == {"error_code": "E_VALUE_RANGE"}


def test_even_series_stops_at_the_limit():
    output = calculate(even("ray_series", ray_index=2, ring_from=1, ring_to=10**9)).output
    assert output == {"error_code": "E_VALUE_RANGE"}


@pytest.mark.parametrize(
    "change", [{"price_step": True}, {"price_base": -1}, {"price_base": 9007199254740992}, {"price_step": 0.5}]
)
def test_even_params(change):
    output = calculate(even("locate_cell", change, cell_value=1)).output
    assert output == {"error_code": "E_PARAMS_INVALID"}
