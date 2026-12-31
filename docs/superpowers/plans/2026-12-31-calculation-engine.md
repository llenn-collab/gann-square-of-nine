# Calculation Engine Implementation Plan

> **For agentic workers:** the owner chose a leaderless agent team. Claim one task in `TASKS.md`, then follow that task's section here step by step. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** One function, `calculate(request)`, that performs all six specified operations and returns the exact ChartState (or error) and DerivationTrace the specification defines.

**Architecture:** One deep module. `engine.py` owns everything that is the same for every chart: request shape, the shared input checks in their fixed order, and `chart_id`. Three chart modules (`spiral`, `column`, `season`) plug into it by declaring their profiles, parameters and operations as data plus one `run` function per operation. The working is recorded while the result is calculated, so the trace cannot drift from the answer.

**Tech Stack:** Python 3.12 or later, standard library only at run time. pytest and jsonschema for tests, run through uv.

**Spec:** `PLAYBOOK.md` (routing page), then `specs/core_kernel.md`, `specs/adapters/*.md`, `specs/tables/*.json`, `specs/schemas/*.json`, `tests/golden_vectors.json`, `tests/invariants.yaml`.

## Global Constraints

- No floating point in any calculation. Use `math.isqrt`, `//`, `%` and `divmod`.
- The highest whole number is 9007199254740991.
- `chart_id` is `sha256:` plus the lowercase SHA-256 hex digest of the RFC 8785 form of `{boundary_params, inputs, lineage_profile}`.
- On failure the output is only `{error_code}`: no ChartState and no trace.
- Input checks run in the order CK-7 gives and stop at the first failure.
- Angles are `{num, den}` in lowest terms, taken from `specs/tables/rays.json`. Table values are never copied into code.
- Every key in a result or trace is a name in `glossary.yaml`.
- Do not change anything in `specs/`, `tests/golden_vectors.json`, `tests/invariants.yaml` or `tests/trace_example.json`. If the engine and a vector disagree, the engine is wrong.
- No default values are filled in: a request names every parameter (CK-7 check 2).

## Review Focus

1. A whole number that arrives as `66.0`: same result and same `chart_id` as `66`, because RFC 8785 writes both as `66`. (Task 1)
2. A number that arrives as text, `true`, `null`, NaN or infinity: `E_NOT_INTEGER`, never a crash and never `true` read as 1. (Task 1)
3. A misspelled, missing or extra field, or an unknown module or operation: a clear `MalformedRequest`, never a `chart_id` over a field nobody read. (Task 1)
4. `ray_series` with a very large `ring_to`: `E_VALUE_RANGE` at once, not a hang and not cells above the limit. (Tasks 2 and 3)
5. A caller changes a returned result: later calculations are unaffected. (Task 2)

---

## Design

### The interface

```python
class Calculation(NamedTuple):
    output: dict          # a ChartState, or {"error_code": "E_..."}
    trace: dict | None    # a DerivationTrace, or None on an error

def calculate(request: dict) -> Calculation: ...
# request is exactly {"boundary_params": {...}, "inputs": {...}, "lineage_profile": "..."}
# raises MalformedRequest when the request is not one of the six operations' shape
```

The request is the same object the specification hashes and the vectors store, so nothing is translated on the way in.

### The two shapes compared

| | A: one entry, trace recorded on the way (chosen) | B: one typed function per operation, separate trace builder |
|---|---|---|
| Caller learns | one function, one request shape | five function names, a parameter type per profile, which pairs are legal |
| Check order CK-7 | one place | repeated in every function |
| Formulas | written once | written twice, once for the result and once for the trace |
| Testing | the vectors are requests already | each vector needs a translation layer |

The seam between `engine.py` and the chart modules is real: three adapters sit behind it.

### Files

| File | Owns |
|---|---|
| `gann_square_of_nine/__init__.py` | re-exports `calculate`, `Calculation`, `MalformedRequest` |
| `gann_square_of_nine/engine.py` | request shape, CK-7 checks 1 to 3, dispatch, `chart_id` |
| `gann_square_of_nine/contract.py` | what a chart module must provide, `Rejected`, `Steps`, parameter rules |
| `gann_square_of_nine/tables.py` | the only reader of `specs/tables/` |
| `gann_square_of_nine/spiral.py` | CK-1 to CK-6, CK-9 to CK-15, SP-1, SP-2 |
| `gann_square_of_nine/column.py` | CS-1 to CS-6 |
| `gann_square_of_nine/season.py` | SR-1 to SR-3 |
| `tests/test_conformance.py` | all 139 vectors, schemas, worked trace, trace names |
| `tests/test_requests.py` | requests the vectors do not cover |
| `tests/test_invariants.py` | INV-01 to INV-11 and INV-15 to INV-20 |
| `tests/test_season.py` | season ring requests, INV-12 to INV-14; its own file so that Task 4 can run beside Tasks 2 and 3 |

### Where the specification is silent

The engine needs an answer for each of these. Task 5 records them in ADR-0010 as readings of the engine, not new rules.

| Case | Reading |
|---|---|
| `66.0` | It is the whole number 66. |
| Text, `true`, `null`, NaN or infinity as a number | `E_NOT_INTEGER`. In `boundary_params`: `E_PARAMS_INVALID`. |
| Odd square `ray_series` whose last listed cell is above 9007199254740991 | `E_VALUE_RANGE`, as for the even square. ADR-0005 item 4 already limits every `cell_value`. |
| `ring_to` above 9007199254740991, any profile | `E_VALUE_RANGE`, after checks 5 and 6. RFC 8785 cannot carry the number. |
| Unknown module or operation; missing or extra field; a `calendrical` value where the adapter pins `null` | `MalformedRequest` is raised. The specification has no code for it. |
| `calendrical` is not exactly `{month_day}` for `locate_date` | `E_DATE_INVALID`. |

---

### Task 1: Request handling and the column square

**Files:**
- Create: `pyproject.toml`, `.gitignore`, `gann_square_of_nine/__init__.py`, `gann_square_of_nine/contract.py`, `gann_square_of_nine/tables.py`, `gann_square_of_nine/engine.py`, `gann_square_of_nine/column.py`
- Test: `tests/test_conformance.py`, `tests/test_requests.py`, `tests/test_invariants.py`

**Interfaces:**
- Consumes: nothing.
- Produces:

```python
# contract.py
MAX_WHOLE = 9007199254740991
class MalformedRequest(ValueError): ...
class Rejected(Exception):                     # raised by checks; engine turns it into {"error_code"}
    error_code: str                            # Rejected("E_VALUE_RANGE")
class Steps:
    records: list[dict]
    def add(self, rule_ref: str, formula: str, provenance_ref: str, inputs: dict, output: dict, *,
            table_ref: str | None = None, intermediates: dict | None = None,
            remainders: dict | None = None) -> None: ...   # numbers step_id from 1
@dataclass(frozen=True)
class Call:
    profile: str
    params: dict[str, int | str]
    numbers: dict[str, int]                    # already whole numbers
    calendrical: object                        # raw port value
@dataclass(frozen=True)
class Operation:
    numbers: tuple[str, ...]                   # names of the numeric inputs
    run: Callable[[Call, Steps], dict]         # returns `result`; does CK-7 checks 4 to 6 itself
    uses_calendrical: bool = False
@dataclass(frozen=True)
class Module:
    profiles: dict[str, dict[str, Callable[[object], bool]]]   # profile -> parameter -> rule
    operations: dict[str, Operation]
def one_of(*allowed: int | str) -> Callable[[object], bool]: ...   # must not take True for 1
def whole_from(lowest: int) -> Callable[[object], bool]: ...       # whole, lowest to MAX_WHOLE

# tables.py
def ray(ray_index: int | None) -> dict: ...    # new {"ray_index", "ray_class", "angle"}; all None for None
COLUMN_LINES: dict[int, list[str]]             # side -> line ids in table order

# engine.py
class Calculation(NamedTuple): output: dict; trace: dict | None
def calculate(request: dict) -> Calculation: ...
def chart_id(request: dict) -> str: ...        # internal; tested because error vectors carry an id too

# column.py
COLUMN: Module
```

- [ ] **Step 1: Set up the project**

`pyproject.toml` has no build system, because the tables are read from the checkout:

```toml
[project]
name = "gann-square-of-nine"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["jsonschema", "pytest"]

[tool.uv]
package = false

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
```

`.gitignore`: `.venv/`, `__pycache__/`, `.pytest_cache/`.

- [ ] **Step 2: Write the conformance test for all 139 vectors**

`tests/test_conformance.py`. Later tasks turn more of it green without editing it.

```python
VECTORS = json.loads((ROOT / "tests/golden_vectors.json").read_text(encoding="utf-8"))["vectors"]

def request_of(vector):
    return {key: vector[key] for key in ("boundary_params", "inputs", "lineage_profile")}

@pytest.mark.parametrize("vector", VECTORS, ids=lambda v: v["vector_id"])
def test_vector(vector):
    output, trace = calculate(request_of(vector))
    if "expected_error" in vector:
        assert output == {"error_code": vector["expected_error"]["value"]}
        assert trace is None
        return
    assert output["result"] == {name: e["value"] for name, e in vector["expected"].items()}
    assert output["chart_id"] == trace["chart_id"] == vector["chart_id"]
    CHART_STATE.validate(output)          # jsonschema.Draft202012Validator over specs/schemas/
    DERIVATION_TRACE.validate(trace)
    used = {step["rule_ref"] for step in trace["steps"]}
    assert {b.removesuffix("none") for b in vector["branches"]} <= used
    assert trace_names(trace) <= GLOSSARY  # keys of inputs, intermediates, remainders, output

def test_chart_id_of_every_vector():      # also covers the 26 error vectors
    for vector in VECTORS:
        assert chart_id(request_of(vector)) == vector["chart_id"], vector["vector_id"]
```

`GLOSSARY` is `set(re.findall(r"\bid: (\w+)", glossary_text))`, which avoids a YAML dependency.

- [ ] **Step 3: Write the request tests**

`tests/test_requests.py`, with a helper `column(cell_value=41, **changes)` that builds a `column_square` / `locate_cell` / side 9 request.

```python
def test_whole_float_is_the_same_chart():
    assert calculate(column(cell_value=41.0)) == calculate(column(cell_value=41))

@pytest.mark.parametrize("bad", ["41", True, None, [41], float("nan"), float("inf")])
def test_not_a_whole_number(bad):
    assert calculate(column(cell_value=bad)).output == {"error_code": "E_NOT_INTEGER"}

@pytest.mark.parametrize("params", [None, {}, {"column_side": "9"}, {"column_side": 9, "extra": 1}, {"column_side": 10}])
def test_bad_params(params): ...          # {"error_code": "E_PARAMS_INVALID"}

def test_unknown_profile_comes_first():   # profile "x", params {}, cell_value "41"
    ...                                   # {"error_code": "E_PROFILE_UNSPECIFIED"}

def test_malformed_requests_raise():
    # each raises MalformedRequest: {}; no "inputs"; extra top-level key; unknown module; unknown operation;
    # missing cell_value; extra "cel_value"; input_ports {}; input_ports with an extra key;
    # calendrical {"month_day": "03-21"} on column_square
```

- [ ] **Step 4: Write the column invariants** in `tests/test_invariants.py`

One function per invariant, named `test_inv_NN_<words>`, checking the statement in `tests/invariants.yaml` through `calculate` alone.

| Test | Range |
|---|---|
| `test_inv_09_…`, `test_inv_10_…`, `test_inv_11_…` | side 9, squares 1 to 9; side 19, square 1 |

- [ ] **Step 5: Run the tests and see them fail**

Run: `uv run pytest -q`
Expected: collection errors, `No module named 'gann_square_of_nine'`

- [ ] **Step 6: Implement `contract.py` and `tables.py`**

`tables.py` reads `Path(__file__).parents[1] / "specs" / "tables"` once at import. `ray()` builds a new dict with a new `angle` each call. Mark the path: `# shortcut: reads specs/ from the checkout, bundle the tables when this is published as a package`.

- [ ] **Step 7: Implement `engine.py`**

`calculate` works in this order:
1. Check the shape: exact keys at every level, `calendrical` is `null` unless `uses_calendrical`. Otherwise `MalformedRequest`, with a message that names the field.
2. Check 1, `lineage_profile`; one that is not text counts as unspecified.
3. Check 2, `boundary_params`, after turning whole floats into `int`.
4. Check 3, every numeric input, after turning whole floats into `int`. Compare with `type(v) is int` so `True` fails.
5. `run(call, steps)`.
6. `chart_id` over the request with the converted numbers, then both outputs.

For values that pass the checks, RFC 8785 equals `json.dumps(request, sort_keys=True, separators=(",", ":"), ensure_ascii=False)` in UTF-8: keys and text are ASCII and numbers are whole. Say so in one comment.

- [ ] **Step 8: Implement `column.py`** from CS-1 to CS-6

Range (CS-4): highest value 361 for side 19, `MAX_WHOLE` for side 9; `square_number` is at least 1 and `last_value` is not above the highest. Take the lines and their order from `COLUMN_LINES`. Trace steps are in "Trace steps" at the end of this plan.

- [ ] **Step 9: Run the tests of this task**

Run: `uv run pytest -q -k "COLUMN or chart_id or requests or inv"`
Expected: all pass, including 26 COLUMN vectors

- [ ] **Step 10: Commit**

```bash
git add pyproject.toml uv.lock .gitignore gann_square_of_nine tests/test_*.py
git commit -m "Add the engine's request handling and the column square"
```

---

### Task 2: The odd spiral

**Files:**
- Create: `gann_square_of_nine/spiral.py`
- Modify: `gann_square_of_nine/engine.py` (register `"spiral_square": SPIRAL`)
- Test: `tests/test_conformance.py`, `tests/test_requests.py`, `tests/test_invariants.py`

**Interfaces:**
- Consumes: Task 1's `contract` and `tables.ray`.
- Produces: `SPIRAL: Module` with profile `odd_square_center_1`, parameter `center_value: one_of(0, 1)`, operations `locate_cell` with numbers `("cell_value",)` and `ray_series` with numbers `("ray_index", "ring_from", "ring_to")`. Also `_checked_rings(numbers) -> tuple[int, int, int]`, which does CK-7 checks 5 and then 6 and returns `ray_index, ring_from, ring_to`.

- [ ] **Step 1: Write the failing tests**

```python
# test_conformance.py
def test_worked_trace():   # SPIRAL-022 gives exactly tests/trace_example.json["trace"]

# test_requests.py; spiral(...) builds an odd-square request
def test_highest_cell():
    result = calculate(spiral("locate_cell", cell_value=9007199254740991)).output["result"]
    assert (result["ring"], result["ring_step"]) == (47453133, 71037633)
    assert (result["grid_x"], result["grid_y"]) == (-23868633, 47453133)

def test_series_stops_at_the_limit():
    def series(a, b, line=14): return calculate(spiral("ray_series", ray_index=line, ring_from=a, ring_to=b)).output
    assert series(47453132, 47453132)["result"]["cells"] == [{"ring": 47453132, "cell_value": 9007199136250225}]
    assert series(1, 47453133) == {"error_code": "E_VALUE_RANGE"}
    assert series(1, 10**18) == {"error_code": "E_VALUE_RANGE"}
    assert series(10**12 + 1, 10**12 + 1, line=1)["result"]["cells"] == []   # no cell listed, so no limit is passed
    assert series(10**18 + 1, 10**18 + 1, line=1) == {"error_code": "E_VALUE_RANGE"}

def test_changing_a_result_does_not_reach_later_ones():
    # change output["result"]["angle"]["num"] of cell 7, then calculate cell 7 again: angle is {"num": 225, "den": 1}
    # change output["result"]["cells"][0] of a series: the same Calculation's trace is unchanged
```

Invariants:

| Tests | Range |
|---|---|
| `test_inv_01_…`, `test_inv_02_…` | cells 1 to 1089 |
| `test_inv_03_…`, `test_inv_04_…`, `test_inv_05_…` | rings 1 to 16; for INV-05 every cell on a line |
| `test_inv_06_…`, `test_inv_07_…` | lines 0 to 15, rings 1 to 40 |
| `test_inv_08_…` | cells 1 to 1089, and lines 0 to 15 over rings 1 to 16 |

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest -q -k "SPIRAL-022 or worked_trace or highest_cell"`
Expected: FAIL with `MalformedRequest` (module not known yet)

- [ ] **Step 3: Implement the odd square** from CK-1 to CK-6

- `locate_cell` range: `center_value` to `MAX_WHOLE`. For the center, skip CK-3.
- `ray_series` limit: before the loop, find the last ring that has a cell, `last = ring_to - (ray_index * ring_to) % 2`. Raise `E_VALUE_RANGE` if `ring_to > MAX_WHOLE`, or if `last >= ring_from` and the cell on `last` is above `MAX_WHOLE`. Cells rise with the ring, so checking the last one is enough, and it also bounds the loop.
- Give the trace its own dicts; do not share them with `cells`.

- [ ] **Step 4: Run the tests of this task**

Run: `uv run pytest -q -k "(SPIRAL and not SPIRAL-031) or worked_trace or requests or inv"`
Expected: all pass. SPIRAL-031 uses the even square and turns green in Task 3.

- [ ] **Step 5: Commit**

```bash
git add gann_square_of_nine/spiral.py gann_square_of_nine/engine.py tests/test_conformance.py tests/test_requests.py tests/test_invariants.py
git commit -m "Add the odd spiral to the engine"
```

---

### Task 3: The even spiral

**Files:**
- Modify: `gann_square_of_nine/spiral.py`
- Test: `tests/test_requests.py`, `tests/test_invariants.py`

**Interfaces:**
- Consumes: Task 2's `SPIRAL` and `_checked_rings`.
- Produces: profile `even_square_center_4` in `SPIRAL`, with `chart_layout: one_of("clockwise_from_left", "counterclockwise_from_right")`, `price_base: whole_from(0)`, `price_step: whole_from(1)`. Each operation's `run` picks the odd or the even function by `call.profile`.

- [ ] **Step 1: Write the failing tests**

```python
# test_requests.py; even(...) builds a request with clockwise_from_left, base 0, step 1
def test_highest_even_cell():
    result = calculate(even("locate_cell", cell_value=9007199254740991)).output["result"]
    assert (result["ring"], result["ring_step"]) == (47453133, 308303294)
    assert (result["grid_x"], result["grid_y"]) == (-23584500, -47453133)

def test_even_line_without_cells_is_quick():
    # line 0, rings 1 to 10**15: cells == []; rings 1 to 10**18: E_VALUE_RANGE

def test_even_series_stops_at_the_limit():
    # line 2, rings 1 to 10**9: E_VALUE_RANGE

@pytest.mark.parametrize("change", [{"price_step": True}, {"price_base": -1}, {"price_base": 9007199254740992}, {"price_step": 0.5}])
def test_even_params(change): ...   # E_PARAMS_INVALID
```

Invariants, each in both layouts where the statement says so:

| Tests | Range |
|---|---|
| `test_inv_15_…`, `test_inv_16_…`, `test_inv_19_…` | cells 1 to 784 |
| `test_inv_17_…`, `test_inv_18_…` | rings 1 to 14 |
| `test_inv_20_…` | cells 1 to 784, base 1500, step 25 |

For INV-16, test both halves: neighbors within a ring share a side, and the ring change (4 to 5, 16 to 17, and so on) touches at a corner only.

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest -q -k "EVEN-001 or highest_even or even_line"`
Expected: FAIL, `E_PROFILE_UNSPECIFIED`

- [ ] **Step 3: Implement the even square** from CK-9 to CK-15

- `locate_cell` range: `cell_value` at least 1, and neither it nor `price` above `MAX_WHOLE`.
- `ray_series`: raise `E_VALUE_RANGE` if `ring_to > MAX_WHOLE`, or if the line is 2, 6, 10 or 14 and the cell or price on `ring_to` is above `MAX_WHOLE`. For any other line return no cells without looping.

- [ ] **Step 4: Run the tests of this task**

Run: `uv run pytest -q -k "SPIRAL or EVEN or requests or inv"`
Expected: all pass

- [ ] **Step 5: Commit**

```bash
git add gann_square_of_nine/spiral.py tests/test_requests.py tests/test_invariants.py
git commit -m "Add the even spiral to the engine"
```

---

### Task 4: The season ring

**Files:**
- Create: `gann_square_of_nine/season.py`
- Modify: `gann_square_of_nine/tables.py`, `gann_square_of_nine/engine.py` (register `"season_ring": SEASON`)
- Create: `tests/test_season.py`

**Interfaces:**
- Consumes: Task 1's `contract` and `tables.ray`.
- Produces: `SEASON: Module`, both profiles with `season_start: one_of("march_21_chart", "march_20_text")`; operations `ray_date` with numbers `("ray_index",)` and `locate_date` with no numbers and `uses_calendrical=True`. In `tables.py`: `SEASON_DATES: dict[tuple[str, int], str]` from `(season_start, ray_index)` to `month_day`, and `SEASON_HOURS: dict[int, str]`.

- [ ] **Step 1: Write the failing tests**

```python
# test_season.py; date(port) builds a locate_date request under march_21_chart
def test_leap_day_is_a_day():
    # {"month_day": "02-29"}: month_day "02-29", the other four fields None

@pytest.mark.parametrize("port", [
    {"month_day": "04-31"}, {"month_day": "03-21\n"}, {"month_day": "\u06603-21"}, {"month_day": 321},
    {"month_day": "03-21", "year": 1931}, {}, "03-21"])
def test_bad_dates(port): ...       # E_DATE_INVALID

def test_date_checks_come_after_params():   # bad season_start and null port: E_PARAMS_INVALID
```

Invariants, also in `tests/test_season.py`: `test_inv_12_…` over lines 0 to 15; `test_inv_13_…` and `test_inv_14_…` over lines 0 to 15 under both values of `season_start`.

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest -q -k "SEASON-001 or leap_day"`
Expected: FAIL with `MalformedRequest`

- [ ] **Step 3: Implement `season.py`** from SR-1 to SR-3

A date is valid when it matches `re.fullmatch("[0-9]{2}-[0-9]{2}", text)` and `date.fromisoformat("2000-" + text)` accepts it. 2000 is a leap year, so 29 February passes. `[0-9]`, not `\d`, which also takes non-Latin digits.

- [ ] **Step 4: Run the tests of this task**

Run: `uv run pytest -q -k season`
Expected: all pass

- [ ] **Step 5: Commit**

```bash
git add gann_square_of_nine/season.py gann_square_of_nine/tables.py gann_square_of_nine/engine.py tests/test_season.py
git commit -m "Add the season ring to the engine"
```

---

### Task 5: Record the engine in the repository

**Files:**
- Create: `adr/0010-reference-engine.md`
- Modify: `README.md:5`, `PLAYBOOK.md:18` (new row after "Names"), `PLAYBOOK.md:29`, `SYSTEM_MANIFEST.yaml:22`
- Test: `tests/test_invariants.py`

**Interfaces:**
- Consumes: the finished engine.
- Produces: nothing for later tasks.

- [ ] **Step 1: Write the completeness test**

```python
def test_every_invariant_has_a_test():
    listed = set(re.findall(r"id: INV-(\d+)", (ROOT / "tests/invariants.yaml").read_text(encoding="utf-8")))
    tests = "".join(path.read_text(encoding="utf-8") for path in (ROOT / "tests").glob("test_*.py"))
    assert listed == set(re.findall(r"^def test_inv_(\d+)_", tests, re.M))
```

- [ ] **Step 2: Write `adr/0010-reference-engine.md`** in the style of the other ADRs

It decides: a reference engine in Python lives in `gann_square_of_nine/`; the specification and its vectors overrule it; specification runs still write no engine code. It carries the table "Where the specification is silent" from this plan, labelled as readings of this engine that become rules only if the owner adds them to `specs/`.

- [ ] **Step 3: Correct the four statements**

- `README.md:5`: replace "There is no engine code here." with "A reference engine that follows the specification is in `gann_square_of_nine/`."
- `PLAYBOOK.md`, table row: `| The reference engine | gann_square_of_nine/, reasons in adr/0010-reference-engine.md |`
- `PLAYBOOK.md:29`: "The reference engine is in `gann_square_of_nine/`. Test it with `uv run pytest`. Scripts used during a specification run are thrown away."
- `SYSTEM_MANIFEST.yaml:22`: keep the entry and add the comment `# for specification runs; the reference engine is separate, ADR-0010`

- [ ] **Step 4: Run the full suite once**

Run: `uv run pytest -q`
Expected: all pass, with 139 `test_vector` cases and 20 invariant tests

- [ ] **Step 5: Check that the specification is untouched**

Run: `git diff --stat main -- specs tests/golden_vectors.json tests/invariants.yaml tests/trace_example.json`
Expected: no output

- [ ] **Step 6: Commit**

```bash
git add adr/0010-reference-engine.md README.md PLAYBOOK.md SYSTEM_MANIFEST.yaml tests/test_invariants.py
git commit -m "Record the reference engine and its readings of the specification"
```

---

## Trace steps

Steps appear in this order. `provenance_ref` is `GANN-MSMC-WITS ` plus the locus, except where the table names an ADR. `formula` is the text of the clause's formula, and for grid branches `grid_x = …; grid_y = …` from the table row, as in `tests/trace_example.json`. A remainder is keyed by the output its division computes. Columns not mentioned are empty (`table_ref` null).

**Odd `locate_cell`:** CK-1, CK-2, CK-3, CK-4a to f, CK-5a to c, exactly as in `tests/trace_example.json`. CK-1 is from `p. 391`, the rest from `chart p. 402`. The center has no CK-3 step. Its CK-4a and CK-5c steps take `ring` 0 and `ring_step` null; CK-5c has `table_ref` null, no remainder and formula `center: no line`.

**The other operations:**

| Operation | rule_ref | table_ref | Locus | inputs | intermediates; remainders | output |
|---|---|---|---|---|---|---|
| odd `ray_series` | SP-2 | rays | chart p. 402 | ray_index | | ray_index, ray_class, angle |
| each ring with a cell | CK-6a | | text p. 391; chart p. 402 | ray_index, ring, center_value | zero_index, ring_step | ring, cell_value |
| each ring without | CK-6b | | text p. 391; chart p. 402 | ray_index, ring | remainder ring_step 1 | (empty) |
| even `locate_cell` | CK-9 | | plates pp. 415 to 417 | cell_value | | spiral_index |
| | CK-10 | | plates pp. 415 to 417 | spiral_index | square_root_floor; remainder ring | ring, ring_length |
| | CK-11 | | plates pp. 415 to 417 | spiral_index, ring | | ring_step |
| | CK-12a to e | | plates pp. 415 to 417 | ring, ring_step | | grid_x, grid_y |
| | CK-12f | | plate p. 415 | grid_x, chart_layout | | grid_x |
| | CK-12g | | plates pp. 416 and 417 | grid_x, chart_layout | | grid_x |
| | CK-13a, b | rays | plates pp. 415 to 417 | ring, ring_step | remainder ray_index | ray_index, ray_class, angle |
| | CK-15 | | plates pp. 415 to 417 | cell_value, price_base, price_step | | price |
| even `ray_series` | SP-2 | rays | plates pp. 415 to 417 | ray_index | | ray_index, ray_class, angle |
| each ring, lines 2, 6, 10, 14 | CK-14a, then CK-15 | | plate p. 417, then as above | ray_index, ring, then as above | | ring, cell_value, then price |
| any other line, once | CK-14b | | plate p. 417 | ray_index, ring_from, ring_to | | cells (empty list) |
| column `locate_cell` | CS-1 | | plates pp. 403 and 404; text p. 392 | cell_value, column_side | remainders square_number `r`, column `r mod s` | square_number, column, row |
| each line through the cell | CS-3a to d | column_lines | plate p. 403; text p. 392 | column, row, column_side | | line_ids (that one line) |
| no line | CS-3 | column_lines | plate p. 403; text p. 392 | column, row, column_side | | line_ids (empty list) |
| `square_bounds` | CS-2 | | text pp. 390 and 391 | square_number, column_side | | first_value, last_value |
| `ray_date` | SR-1 | rays | chart p. 402 | ray_index | | ray_index, ray_class, angle |
| | SR-1a, b | season_dates | charts pp. 402 and 415; text pp. 387 and 436 | season_start, ray_index | | month_day |
| | SR-3 | season_hours | charts pp. 402 and 415 | ray_index | | chart_hour |
| `locate_date`, on a line | SR-2a | season_dates | charts pp. 402 and 415; text pp. 387 and 436 | season_start, month_day | | ray_index |
| | SR-2 | rays | chart p. 402 | ray_index | | ray_class, angle |
| | SR-3 | season_hours | charts pp. 402 and 415 | ray_index | | chart_hour |
| `locate_date`, on no line | SR-2b | season_dates | (whole reference: `ADR-0006`) | season_start, month_day | | ray_index, ray_class, angle, chart_hour (all null) |

Table lookups have the formula `row for <inputs>`, for example `row for ray_index`.
