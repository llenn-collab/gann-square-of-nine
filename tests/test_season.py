from datetime import date

import pytest

from gann_square_of_nine import calculate

STARTS = ["march_21_chart", "march_20_text"]


def request(operation, port=None, start="march_21_chart", **numbers):
    return {
        "boundary_params": {"season_start": start},
        "inputs": {
            "module": "season_ring",
            "operation": operation,
            "input_ports": {"calendrical": port},
            **numbers,
        },
        "lineage_profile": "odd_square_center_1",
    }


def on_line(ray_index, start="march_21_chart"):
    return calculate(request("ray_date", start=start, ray_index=ray_index)).output["result"]


def test_leap_day_is_a_day():
    result = calculate(request("locate_date", {"month_day": "02-29"})).output["result"]
    assert result == {"month_day": "02-29", "ray_index": None, "ray_class": None, "angle": None, "chart_hour": None}


@pytest.mark.parametrize("port", [
    {"month_day": "04-31"}, {"month_day": "03-21\n"}, {"month_day": "\u06603-21"}, {"month_day": 321},
    {"month_day": "03-21", "year": 1931}, {}, "03-21"])
def test_bad_dates(port):
    assert calculate(request("locate_date", port)).output == {"error_code": "E_DATE_INVALID"}


def test_date_checks_come_after_params():
    assert calculate(request("locate_date", None, start="x")).output == {"error_code": "E_PARAMS_INVALID"}


def test_inv_12_each_line_is_90_minutes_later():
    hours = [on_line(line)["chart_hour"] for line in range(16)]
    minutes = [int(hour[:2]) * 60 + int(hour[3:]) for hour in hours]
    assert all((minutes[line] - minutes[line - 1]) % (24 * 60) == 90 for line in range(16))


@pytest.mark.parametrize("start", STARTS)
def test_inv_13_a_date_gives_its_line_back(start):
    for line in range(16):
        month_day = on_line(line, start)["month_day"]
        if month_day is not None:
            found = calculate(request("locate_date", {"month_day": month_day}, start=start))
            assert found.output["result"]["ray_index"] == line


@pytest.mark.parametrize("start", STARTS)
def test_inv_14_dates_run_forward_through_one_year(start):
    dates = [on_line(line, start)["month_day"] for line in range(16)]
    days = [date.fromisoformat("2001-" + month_day).toordinal() for month_day in dates if month_day]
    since_first = [(day - days[0]) % 365 for day in days]
    assert since_first == sorted(set(since_first))
