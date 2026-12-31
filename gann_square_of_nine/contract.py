"""What a chart module must provide to the engine."""

from collections.abc import Callable
from dataclasses import dataclass

MAX_WHOLE = 9007199254740991
WITS = "GANN-MSMC-WITS "


class MalformedRequest(ValueError):
    pass


class Rejected(Exception):
    def __init__(self, error_code: str):
        super().__init__(error_code)
        self.error_code = error_code


class Steps:
    def __init__(self):
        self.records: list[dict] = []

    def add(self, rule_ref: str, formula: str, provenance_ref: str, inputs: dict, output: dict, *,
            table_ref: str | None = None, intermediates: dict | None = None,
            remainders: dict | None = None) -> None:
        self.records.append({
            "step_id": len(self.records) + 1,
            "rule_ref": rule_ref,
            "table_ref": table_ref,
            "provenance_ref": provenance_ref,
            "formula": formula,
            "inputs": inputs,
            "intermediates": intermediates or {},
            "remainders": remainders or {},
            "output": output,
        })


@dataclass(frozen=True)
class Call:
    profile: str
    params: dict[str, int | str]
    numbers: dict[str, int]
    calendrical: object


@dataclass(frozen=True)
class Operation:
    numbers: tuple[str, ...]
    run: Callable[[Call, Steps], dict]  # returns `result`; does CK-7 checks 4 to 6 itself
    uses_calendrical: bool = False


@dataclass(frozen=True)
class Module:
    profiles: dict[str, dict[str, Callable[[object], bool]]]  # profile -> parameter -> rule
    operations: dict[str, Operation]


def one_of(*allowed: int | str) -> Callable[[object], bool]:
    # the type test keeps True from passing as 1
    return lambda value: any(type(value) is type(a) and value == a for a in allowed)


def whole_from(lowest: int) -> Callable[[object], bool]:
    return lambda value: type(value) is int and lowest <= value <= MAX_WHOLE
