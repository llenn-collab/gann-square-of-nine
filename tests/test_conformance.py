import json
import re
from pathlib import Path

import jsonschema
import pytest

from gann_square_of_nine import calculate
from gann_square_of_nine.engine import chart_id

ROOT = Path(__file__).parents[1]


def _read(path):
    return (ROOT / path).read_text(encoding="utf-8")


VECTORS = json.loads(_read("tests/golden_vectors.json"))["vectors"]
GLOSSARY = set(re.findall(r"\bid: (\w+)", _read("glossary.yaml")))
CHART_STATE, DERIVATION_TRACE = (
    jsonschema.Draft202012Validator(json.loads(_read(f"specs/schemas/{name}.schema.json")))
    for name in ("chart_state", "derivation_trace")
)


def request_of(vector):
    return {key: vector[key] for key in ("boundary_params", "inputs", "lineage_profile")}


def trace_names(trace):
    return {
        name
        for step in trace["steps"]
        for part in ("inputs", "intermediates", "remainders", "output")
        for name in step[part]
    }


@pytest.mark.parametrize("vector", VECTORS, ids=lambda v: v["vector_id"])
def test_vector(vector):
    output, trace = calculate(request_of(vector))
    if "expected_error" in vector:
        assert output == {"error_code": vector["expected_error"]["value"]}
        assert trace is None
        return
    assert output["result"] == {name: e["value"] for name, e in vector["expected"].items()}
    assert output["chart_id"] == trace["chart_id"] == vector["chart_id"]
    CHART_STATE.validate(output)
    DERIVATION_TRACE.validate(trace)
    used = {step["rule_ref"] for step in trace["steps"]}
    assert {b.removesuffix("none") for b in vector["branches"]} <= used
    assert trace_names(trace) <= GLOSSARY


def test_chart_id_of_every_vector():
    for vector in VECTORS:
        assert chart_id(request_of(vector)) == vector["chart_id"], vector["vector_id"]


def test_worked_trace():
    vector = next(v for v in VECTORS if v["vector_id"] == "SPIRAL-022")
    assert calculate(request_of(vector)).trace == json.loads(_read("tests/trace_example.json"))["trace"]
