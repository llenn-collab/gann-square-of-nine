# Core kernel

Shared mechanics for the spiral, under `lineage_profile = odd_square_center_1`. Keywords MUST and SHOULD mark NORMATIVE clauses. Paragraphs marked NOTE are INFORMATIVE and never change an output.

`div` is whole-number division rounding down. `isqrt(a)` is the largest whole number whose square is not above `a`, computed in whole numbers. All values are whole numbers unless stated.

| Metamodel slot | Kernel item |
|---|---|
| primitive units | `cell_value`, `spiral_index` |
| placements | `ring`, `ring_step`, `grid_x`, `grid_y` |
| cycle engines | `ring_length` |
| computed indices | `ring`, `ring_step` |
| relational flags | `ray_index`, `ray_class`, `angle` |

## CK-1 Spiral index (NORMATIVE)
The spiral starts in the center and each next number takes the next cell. The center holds `center_value`, which is 1 by default and may be 0.
`spiral_index = cell_value - center_value + 1`, so the center always has index 1.
Provenance: GANN-MSMC-WITS p. 391 ("Beginning with '1' at the center"; with the first space blank or 0 the count comes out at 360 instead of 361). VERIFIED_PRIMARY.

## CK-2 Ring (NORMATIVE)
The center is ring 0. Ring `k` (k at least 1) is the square band of cells whose last index is `(2k+1)^2`.
`ring = (isqrt(spiral_index - 1) + 1) div 2`
`ring_length = 8 * ring`, and is `null` for the center.
Provenance: chart p. 402, where bands close at 9, 25, 49, 81, 121 and so on to 1089; text p. 391 for 361 = 19 x 19. VERIFIED_PRIMARY.

## CK-3 Zero cell and ring step (NORMATIVE)
The zero cell of a ring is the cell on the line labelled 0 degrees.
`zero_index = 4*ring^2 - 3*ring + 1`
`ring_step = spiral_index - zero_index`; when that is negative, add `ring_length`.
`ring_step` runs from 0 to `ring_length - 1`, and is `null` for the center.
Provenance: chart p. 402, zero line 2, 11, 28, 53, 86, 127, 176, 233, 298, 371, 452, 541, 638, 743, 856, 977. VERIFIED_PRIMARY.

NOTE: a ring starts just below its zero cell. In ring 2 the first cell is 10, which sits one step before 11, so its `ring_step` is 15.

## CK-4 Grid position (NORMATIVE)
`grid_x` grows to the right and `grid_y` grows upward. The center is (0, 0). With `k = ring` and `m = ring_step`, use the first line that applies:

| Branch | When | grid_x | grid_y |
|---|---|---|---|
| CK-4a | `ring = 0` | 0 | 0 |
| CK-4b left, upper half | `m <= k` | `-k` | `m` |
| CK-4c top | `m <= 3k` | `m - 2k` | `k` |
| CK-4d right | `m <= 5k` | `k` | `4k - m` |
| CK-4e bottom | `m <= 7k` | `6k - m` | `-k` |
| CK-4f left, lower half | otherwise | `-k` | `m - 8k` |

Provenance: chart p. 402. The numbers run clockwise: 2 is left of 1, 3 upper left, 4 above, 5 upper right, 6 right, 7 lower right, 8 below, 9 lower left. VERIFIED_PRIMARY.

## CK-5 Angle lines (NORMATIVE)
`specs/tables/rays.json` lists the 16 lines drawn from the center, numbered clockwise from the left. A cell is on line `ray_index = 2 * ring_step / ring` when that division leaves no remainder. Otherwise it is on no line.
- CK-5a on a line: output `ray_index`, and `ray_class` and `angle` from the table.
- CK-5b on no line: output `null` for all three.
- CK-5c center: output `null` for all three.

Provenance: chart p. 402, where the lines are drawn and labelled; text p. 391 for four of them. VERIFIED_PRIMARY.

NOTE: the lines divide each side of the square evenly. They are not true compass angles. The line labelled 22 1/2 passes through 985, which is 16 cells left and 8 up, a true angle of about 26.6 degrees.

NOTE: on odd rings the eight `intermediate` lines pass between two cells, so no cell of that ring is on them.

## CK-6 Cells along a line (NORMATIVE)
For line `j` and each ring `k` from `ring_from` to `ring_to`, in rising order:
- CK-6a when `j * k` is even: the cell has `ring_step = j * k / 2`. Its index is `zero_index + ring_step`, less `ring_length` when `ring_step` is above `7k`. Output `{ring, cell_value}`.
- CK-6b when `j * k` is odd: the ring has no cell on the line. Output nothing for it.

The center belongs to no line and is never listed.
Provenance: text p. 391, four lists of nine cells each; chart p. 402. VERIFIED_PRIMARY.

## CK-7 Input checks (NORMATIVE)
Check in this order and stop at the first failure. On failure output only `{error_code}` and no ChartState.
1. A `lineage_profile` that the module adapter does not specify: `E_PROFILE_UNSPECIFIED`.
2. A numeric input that is not a whole number: `E_NOT_INTEGER`.
3. A `cell_value` below the lowest value of the module or above the highest: `E_VALUE_RANGE`. For the spiral the lowest is `center_value` and the highest is 9007199254740991.
4. `ring_from` below 1, or `ring_to` below `ring_from`: `E_RING_RANGE`.
5. `ray_index` outside 0 to 15: `E_RAY_RANGE`.

Provenance: ADR-0005, an engineering boundary. It adds no rule to the charts.

## CK-8 Output identity (NORMATIVE)
`chart_id` is `sha256:` followed by the lowercase SHA-256 hex digest of the RFC 8785 form of `{boundary_params, inputs, lineage_profile}`. `boundary_params` holds exactly the keys its module adapter lists. `inputs.input_ports.calendrical` is always present, and is `null` for a module that does not use it.
Provenance: SYSTEM_MANIFEST.yaml `serialization`.

## Pseudocode
```
locate(cell_value, center_value):
  n = cell_value - center_value + 1
  k = (isqrt(n - 1) + 1) div 2
  if k == 0: return ring 0, ring_length null, ring_step null, x 0, y 0, ray null, class null, angle null
  m = n - (4*k*k - 3*k + 1)
  if m < 0: m = m + 8*k
  (x, y) = CK-4(k, m)
  if (2*m) mod k == 0: ray = (2*m) div k; class, angle = rays[ray]
  else: ray = class = angle = null

ray_series(j, from, to, center_value):
  for k in from..to:
    if (j*k) mod 2 == 1: continue
    m = j*k div 2
    n = (4*k*k - 3*k + 1) + m
    if m > 7*k: n = n - 8*k
    emit {ring: k, cell_value: n - 1 + center_value}
```
