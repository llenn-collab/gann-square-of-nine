"""Request shape, CK-7 checks 1 to 3, dispatch and chart_id."""

import hashlib
import json
from typing import NamedTuple

from .column import COLUMN
from .contract import Call, MalformedRequest, Rejected, Steps
from .spiral import SPIRAL
from .season import SEASON

MODULES = {
    "spiral_square": SPIRAL,
    "column_square": COLUMN,
    "season_ring": SEASON,
}


class Calculation(NamedTuple):
    output: dict  # a ChartState, or {"error_code": "E_..."}
    trace: dict | None  # a DerivationTrace, or None on an error


def chart_id(request: dict) -> str:
    # For requests that pass the checks (ASCII keys and text, whole numbers) this is the RFC 8785 form.
    text = json.dumps(request, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return "sha256:" + hashlib.sha256(text.encode()).hexdigest()


def _whole(value):
    return int(value) if type(value) is float and value.is_integer() else value


def _keys(value, keys, name):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise MalformedRequest(f"{name} must hold exactly {sorted(keys)}")


def _pick(table, key, name):
    if not isinstance(key, str) or key not in table:
        raise MalformedRequest(f"{name} must be one of {sorted(table)}")
    return table[key]


def calculate(request: dict) -> Calculation:
    _keys(request, ("boundary_params", "inputs", "lineage_profile"), "request")
    inputs = request["inputs"]
    if not isinstance(inputs, dict):
        raise MalformedRequest("inputs must be an object")
    module = _pick(MODULES, inputs.get("module"), "module")
    operation = _pick(module.operations, inputs.get("operation"), "operation")
    _keys(inputs, ("module", "operation", "input_ports", *operation.numbers), "inputs")
    _keys(inputs["input_ports"], ("calendrical",), "input_ports")
    calendrical = inputs["input_ports"]["calendrical"]
    if calendrical is not None and not operation.uses_calendrical:
        raise MalformedRequest("calendrical must be null for this operation")

    profile = request["lineage_profile"]
    params = request["boundary_params"]
    steps = Steps()
    try:
        if not isinstance(profile, str) or profile not in module.profiles:
            raise Rejected("E_PROFILE_UNSPECIFIED")
        rules = module.profiles[profile]
        if not isinstance(params, dict) or set(params) != set(rules):
            raise Rejected("E_PARAMS_INVALID")
        params = {name: _whole(value) for name, value in params.items()}
        if not all(rules[name](value) for name, value in params.items()):
            raise Rejected("E_PARAMS_INVALID")
        numbers = {name: _whole(inputs[name]) for name in operation.numbers}
        if not all(type(value) is int for value in numbers.values()):
            raise Rejected("E_NOT_INTEGER")
        result = operation.run(Call(profile, params, numbers, calendrical), steps)
    except Rejected as rejected:
        return Calculation({"error_code": rejected.error_code}, None)

    ident = chart_id({"boundary_params": params, "inputs": {**inputs, **numbers}, "lineage_profile": profile})
    state = {
        "chart_id": ident,
        "lineage_profile": profile,
        "boundary_params": params,
        "module": inputs["module"],
        "operation": inputs["operation"],
        "result": result,
    }
    return Calculation(state, {"chart_id": ident, "lineage_profile": profile, "steps": steps.records})
