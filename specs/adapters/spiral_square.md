# Adapter: spiral_square

The spiral chart. All mechanics come from `core_kernel.md`.

- Base witness: GANN-MSMC-WITS, text p. 391 and chart p. 402 (ADR-0001).
- Profile: `odd_square_center_1`. An engine MUST reject `even_square_center_4` with `E_PROFILE_UNSPECIFIED` until GAP-002 closes.
- `boundary_params`: exactly `{center_value}`. Default 1.
- Port: none. `input_ports.calendrical` is `null`.

## SP-1 Operation `locate_cell` (NORMATIVE)
Inputs: `module`, `operation`, `cell_value`, `input_ports`. Run CK-7, CK-1 to CK-5, CK-8.
Result: `spiral_index`, `ring`, `ring_length`, `ring_step`, `grid_x`, `grid_y`, `ray_index`, `ray_class`, `angle`.

## SP-2 Operation `ray_series` (NORMATIVE)
Inputs: `module`, `operation`, `ray_index`, `ring_from`, `ring_to`, `input_ports`. Run CK-7, CK-6, CK-1 reversed for the value, CK-8.
Result: `ray_index`, `ray_class`, `angle`, `cells`.

Provenance for both: the clauses they call.
