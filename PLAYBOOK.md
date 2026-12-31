# Playbook: W. D. Gann's Square of Nine

This is the routing page. Read only the slice you need.

| You need | Read |
|---|---|
| What is in scope, and defaults | `SYSTEM_MANIFEST.yaml` |
| Where the work stands | `RUN_STATE.yaml`, then `GAP_REGISTER.md` |
| Spiral formulas, angle lines, input checks | `specs/core_kernel.md` |
| Spiral operations | `specs/adapters/spiral_square.md` |
| Column squares | `specs/adapters/column_square.md` |
| Dates and hours round the chart (three dates missing) | `specs/adapters/season_ring.md` |
| Lookup tables | `specs/tables/` |
| Output shapes | `specs/schemas/` |
| Where sources disagree | `specs/apparatus.yaml` |
| Why a choice was made | `adr/` |
| Sources and what was read | `sources/registry.yaml` |
| Names | `glossary.yaml` |
| The rules for running this work | `templates/UNIVERSAL_MASTER_PROMPT.md` |

## How to test an engine
1. For each vector in `tests/golden_vectors.json`, build the canonical form of `{boundary_params, inputs, lineage_profile}` and check `chart_id`.
2. Run the operation. The `result` must equal the `value` of every field in `expected`, with no extra fields. For a vector with `expected_error`, the only output is `{error_code}`.
3. Compare in RFC 8785 form, so equal results are equal byte for byte.
4. Check every line of `tests/invariants.yaml`.

`branches` names the rule branches a vector covers. `CS-3none` means that no line passes through the cell.

Two branches are temporary: `SR-1c` and `SR-2b` answer `E_DATE_UNREAD` for the dates that are still missing. Their vectors (SEASON-033 and SEASON-034) will change when GAP-003 closes.

No code is kept in this repository. Scripts used during a run are thrown away.
