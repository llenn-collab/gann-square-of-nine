# Adapter: spiral_square

The spiral chart. All mechanics come from `core_kernel.md`.

- Port: none. `input_ports.calendrical` is `null`.
- Any profile not in this table gives `E_PROFILE_UNSPECIFIED`.

| | `odd_square_center_1` (default) | `even_square_center_4` |
|---|---|---|
| Base witness | GANN-MSMC-WITS, text p. 391, chart p. 402 (ADR-0001) | GANN-MSMC-WITS, plates pp. 415 to 417 (ADR-0002, ADR-0009) |
| `boundary_params`, exactly | `center_value`: 1 (default) or 0 | `chart_layout`: `clockwise_from_left` (default) or `counterclockwise_from_right`; `price_base`: whole number from 0 (default 0); `price_step`: whole number from 1 (default 1) |

`price_base` and `price_step` may not exceed 9007199254740991.

## SP-1 Operation `locate_cell` (NORMATIVE)
Inputs: `module`, `operation`, `cell_value`, `input_ports`.
- Odd square: run CK-7, CK-1 to CK-5, CK-8.
- Even square: run CK-7, CK-9 to CK-13, CK-15, CK-8.

Result: `spiral_index`, `ring`, `ring_length`, `ring_step`, `grid_x`, `grid_y`, `ray_index`, `ray_class`, `angle`, and for the even square also `price`.

## SP-2 Operation `ray_series` (NORMATIVE)
Inputs: `module`, `operation`, `ray_index`, `ring_from`, `ring_to`, `input_ports`.
- Odd square: run CK-7, CK-6, CK-1 reversed for the value, CK-8.
- Even square: run CK-7, CK-14, CK-15, CK-8. If the last listed `cell_value` or `price` would exceed 9007199254740991, output `E_VALUE_RANGE`.

Result: `ray_index`, `ray_class`, `angle`, `cells`. For the even square each cell also has `price`.

Provenance for both: the clauses they call.
