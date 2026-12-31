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
