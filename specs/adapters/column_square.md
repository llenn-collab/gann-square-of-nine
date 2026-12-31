# Adapter: column_square

The plain square, filled upward one column at a time. It shares no formula with the spiral.

- Base witness: GANN-MSMC-WITS, text pp. 390 to 392 and plates pp. 403 to 405 (ADR-0001).
- `lineage_profile`: `odd_square_center_1`. It makes no difference to the result, but it is part of `chart_id`. Any other profile gives `E_PROFILE_UNSPECIFIED`: this square has no center to start from, so the even spiral says nothing about it.
- `boundary_params`: exactly `{column_side}`. 9 (default) is the Square of Nine; 19 is the Square of the Circle.
- Port: none. `input_ports.calendrical` is `null`.

Let `s = column_side`.

## CS-1 Place of a value (NORMATIVE)
```
r             = (cell_value - 1) mod (s*s)
square_number = (cell_value - 1) div (s*s) + 1
column        = r div s + 1        # left to right
row           = r mod s + 1        # bottom to top
```
Provenance: plate p. 403 (1 at the bottom left, 9 at the top of the first column, 81 at the top right); plate p. 404 for squares 2 to 6; text p. 392 for 19 columns of 19. VERIFIED_PRIMARY.

## CS-2 First and last value of a square (NORMATIVE)
`last_value = square_number * s*s` and `first_value = last_value - s*s + 1`.
Provenance: text p. 390 (81, 162), p. 391 (243, 324, 486, 729). VERIFIED_PRIMARY.

## CS-3 Lines through a cell (NORMATIVE)
`line_ids` lists, in this order, every line of `specs/tables/column_lines.json` for this side that passes through the cell:
- CS-3a `diagonal_up` when `row = column`
- CS-3b `diagonal_down` when `row + column = s + 1`
- CS-3c `middle_row` when `row = 10`, side 19 only
- CS-3d `middle_column` when `column = 10`, side 19 only

The list is empty when no line passes.
Provenance: plate p. 403 shows the two diagonals only. Text p. 392 says that at 181 the lines from the four corners and from East, West, North and South meet, which gives four lines for side 19. VERIFIED_PRIMARY.

A line passes through a cell when it goes through the center of the cell (ADR-0007).

NOTE: plate p. 405 also carries four slanting lines that join the middles of the sides. They run between cells and through no cell center, so no cell is on them.

## CS-4 Range (NORMATIVE)
Run CK-7. The lowest value is 1. For side 9 the highest is 9007199254740991. For side 19 the highest is 361, because Gann draws one such square and says that 361 begins the next circle. `square_number` must be at least 1, must be 1 for side 19, and for side 9 must not make `last_value` exceed 9007199254740991; otherwise `E_VALUE_RANGE`.
Provenance: text pp. 391 and 392; upper limit for side 9 from ADR-0005. VERIFIED_PRIMARY for 361.

NOTE: Gann draws six squares (to 486) and mentions nine (to 729). Going further is allowed here because he fills each next square the same way.

## Operations (NORMATIVE)
- CS-5 `locate_cell`: input `cell_value`. Result `square_number`, `column`, `row`, `line_ids`.
- CS-6 `square_bounds`: input `square_number`. Result `square_number`, `first_value`, `last_value`.

Provenance: the clauses they call.
