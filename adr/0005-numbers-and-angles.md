# ADR-0005: Whole numbers and exact angles

Status: ACCEPTED (Run 1).

1. **Cells are whole numbers.** Every cell on the plates of the included modules is a whole number. No page read says how to place a price such as 22.5, so an engine rejects it (`E_NOT_INTEGER`) instead of rounding.
2. **Angles are exact fractions.** The chart labels angles such as 22 1/2. They are stored as `{num, den}` in lowest terms. No floating point is used.
3. **Only labelled angles are output.** The chart labels 16 lines, 22 1/2 degrees apart. A cell that is not on one of them gets `angle: null`. Its exact place is still given by `ring` and `ring_step`. Assigning an angle to the cells in between would be an inference that Gann does not state (GAP-004).
4. **Size limit.** `cell_value` may not exceed 9007199254740991, the largest whole number that RFC 8785 can carry exactly. This is an engineering limit, not a rule of Gann's. The plate itself ends at 1089.
