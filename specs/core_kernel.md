# Core kernel

Shared mechanics for the spiral. CK-1 to CK-6 hold for `lineage_profile = odd_square_center_1`, CK-9 to CK-15 for `even_square_center_4`, and CK-7 and CK-8 for both. Keywords MUST and SHOULD mark NORMATIVE clauses. Paragraphs marked NOTE are INFORMATIVE and never change an output.

`div` is whole-number division rounding down. `isqrt(a)` is the largest whole number whose square is not above `a`, computed in whole numbers. All values are whole numbers unless stated.

| Metamodel slot | Kernel item |
|---|---|
| primitive units | `cell_value`, `spiral_index` |
| placements | `ring`, `ring_step`, `grid_x`, `grid_y` |
| cycle engines | `ring_length` |
| computed indices | `ring`, `ring_step` |
| relational flags | `ray_index`, `ray_class`, `angle` |
| price scale (even square only) | `price` |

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
2. `boundary_params` that do not hold exactly the keys and allowed values the module adapter lists for this profile: `E_PARAMS_INVALID`.
3. A numeric input that is not a whole number: `E_NOT_INTEGER`.
4. A `cell_value` below the lowest value of the module or above the highest: `E_VALUE_RANGE`. For the odd square the lowest is `center_value` and the highest is 9007199254740991. For the even square the lowest is 1, and neither `cell_value` nor `price` may exceed 9007199254740991.
5. `ring_from` below 1, or `ring_to` below `ring_from`: `E_RING_RANGE`.
6. `ray_index` outside 0 to 15: `E_RAY_RANGE`.

Provenance: ADR-0005, an engineering boundary. It adds no rule to the charts.

## CK-8 Output identity (NORMATIVE)
`chart_id` is `sha256:` followed by the lowercase SHA-256 hex digest of the RFC 8785 form of `{boundary_params, inputs, lineage_profile}`. `boundary_params` holds exactly the keys its module adapter lists. `inputs.input_ports.calendrical` is always present, and is `null` for a module that does not use it.
Provenance: SYSTEM_MANIFEST.yaml `serialization`.

## The even square: CK-9 to CK-15
These clauses hold for `lineage_profile = even_square_center_4`. `boundary_params` are `chart_layout`, `price_base` and `price_step`.

## CK-9 Numbering (NORMATIVE)
The first four numbers fill a 2 x 2 block and there is no single center cell. `spiral_index = cell_value`. The lowest value is 1.
Provenance: plates pp. 415, 416 and 417. VERIFIED_PRIMARY.

## CK-10 Ring (NORMATIVE)
Ring 1 is the 2 x 2 block. Ring `k` holds the numbers from `(2k-2)^2 + 1` to `(2k)^2`.
`ring = (isqrt(spiral_index - 1) + 2) div 2`
`ring_length = 8 * ring - 4`
Provenance: plates pp. 415 to 417, where rings close at 4, 16, 36, 64, 100, 144, 196 and so on, up to 784 on p. 415. VERIFIED_PRIMARY.

## CK-11 Ring step (NORMATIVE)
Every ring starts right after the line labelled 0 degrees and ends right before it.
`ring_step = spiral_index - (2 * ring - 2)^2 - 1`, from 0 to `ring_length - 1`.
Provenance: plates pp. 415 to 417: 1, 5, 17, 37, 65, 101 and 145 on one side of the zero line, 4, 16, 36, 64, 100, 144 and 196 on the other. VERIFIED_PRIMARY.

## CK-12 Grid position (NORMATIVE)
The center is the point where the four middle cells meet. `grid_x` counts cells to the right of it (1, 2, ...) or to the left (-1, -2, ...), and `grid_y` counts cells above or below in the same way. Neither is ever 0.

Let `k = ring`, `s = ring_step`, and `skip(a) = a` when `a < 0`, otherwise `a + 1`. Use the first line that applies:

| Branch | When | grid_x | grid_y |
|---|---|---|---|
| CK-12a left, upper half | `s <= k - 1` | `-k` | `s + 1` |
| CK-12b top | `s <= 3k - 2` | `skip(s - 2k + 1)` | `k` |
| CK-12c right | `s <= 5k - 3` | `k` | `-skip(s - 4k + 2)` |
| CK-12d bottom | `s <= 7k - 4` | `-skip(s - 6k + 3)` | `-k` |
| CK-12e left, lower half | otherwise | `-k` | `s - 8k + 4` |

Then apply `chart_layout`:
- CK-12f `clockwise_from_left`: keep the position. Zero degrees is on the left and the numbers run clockwise.
- CK-12g `counterclockwise_from_right`: change the sign of `grid_x`. Zero degrees is on the right and the numbers run counterclockwise.

`chart_layout` changes nothing else in the result.
Provenance: plate p. 415 for CK-12f; plates pp. 416 and 417 for CK-12g. VERIFIED_PRIMARY.

## CK-13 Angle lines (NORMATIVE)
The 16 lines are those of `specs/tables/rays.json`. A cell is on a line when the line goes through its center (ADR-0007). With `d = 2 * ring - 1`:
- CK-13a `(4 * ring_step + 2) mod d = 0`: the cell is on line `ray_index = (4 * ring_step + 2) div d`. Output it with `ray_class` and `angle` from the table.
- CK-13b otherwise the cell is on no line: output `null` for all three.

Provenance: plates pp. 415 to 417 for the lines and their labels; ADR-0007 and ADR-0009 for the test. VERIFIED_PRIMARY.

NOTE: only the four `diagonal` lines ever go through a cell center here. The `cardinal` lines run along the border between two cells, and the `intermediate` lines cross cells away from their centers.

## CK-14 Cells along a line (NORMATIVE)
For line `j` and each ring `k` from `ring_from` to `ring_to`, in rising order:
- CK-14a `j` is 2, 6, 10 or 14: `cell_value = (2k-2)^2 + 1 + (j * (2k-1) - 2) div 4`. The division leaves no remainder. Output `{ring, cell_value, price}`.
- CK-14b any other line has no cell on any ring. Output nothing.

Provenance: plate p. 417, diagonals 1, 6, 19, 40, 69, 106, 151; 2, 9, 24, 47, 78, 117, 164; 3, 12, 29, 54, 87, 128, 177; 4, 15, 34, 61, 96, 139, 190. Plate p. 416 has the same numbers. VERIFIED_PRIMARY.

## CK-15 Price of a cell (NORMATIVE)
`price = price_base + price_step * cell_value`
The caller chooses both numbers. The defaults, 0 and 1, make the price equal to the cell value.
Provenance: plate p. 415 (base 0, step 12), plate p. 416 (base 0, step 30), plate p. 417 (base 1500, written in the center, step 25). VERIFIED_PRIMARY. The defaults are from ADR-0009.

NOTE: no page tells how to choose the step for a market. On plate p. 417 the prices from cell 181 on are written 100 too high; see AP-005.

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

locate_even(cell_value, chart_layout, price_base, price_step):
  k = (isqrt(cell_value - 1) + 2) div 2
  s = cell_value - (2*k - 2)^2 - 1
  (x, y) = CK-12(k, s)
  if chart_layout == counterclockwise_from_right: x = -x
  if (4*s + 2) mod (2*k - 1) == 0: ray = (4*s + 2) div (2*k - 1); class, angle = rays[ray]
  else: ray = class = angle = null
  price = price_base + price_step * cell_value

ray_series_even(j, from, to, price_base, price_step):
  if j not in {2, 6, 10, 14}: return no cells
  for k in from..to:
    v = (2*k - 2)^2 + 1 + (j*(2*k - 1) - 2) div 4
    emit {ring: k, cell_value: v, price: price_base + price_step * v}
```
