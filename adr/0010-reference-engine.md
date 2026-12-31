# ADR-0010: A reference engine

Status: ACCEPTED.

**1. Where it lives.** A reference engine in Python is in `gann_square_of_nine/`. Test it with `uv run pytest`.

**2. Which one wins.** The specification and its vectors overrule the engine. If the two disagree, the engine is wrong.

**3. Specification runs.** They still write no engine code.

**4. Where the specification is silent.** These are readings of this engine. They become rules only if the owner adds them to `specs/`.

| Case | Reading |
|---|---|
| `66.0` | It is the whole number 66. |
| Text, `true`, `null`, NaN or infinity as a number | `E_NOT_INTEGER`. In `boundary_params`: `E_PARAMS_INVALID`. |
| Odd square `ray_series` whose last listed cell is above 9007199254740991 | `E_VALUE_RANGE`, as for the even square. ADR-0005 item 4 already limits every `cell_value`. |
| `ring_to` above 9007199254740991, any profile | `E_VALUE_RANGE`, after checks 5 and 6. RFC 8785 cannot carry the number. |
| Unknown module or operation; missing or extra field; a `calendrical` value where the adapter pins `null` | `MalformedRequest` is raised. The specification has no code for it. |
| `calendrical` is not exactly `{month_day}` for `locate_date` | `E_DATE_INVALID`. |
