# ADR-0002: Lineage profiles

Status: ACCEPTED (Run 1).

**Decision.** Two profiles, the maximum the manifest allows.

| Profile | Center | Evidence | State |
|---|---|---|---|
| `odd_square_center_1` (default) | one cell, 1 | text p. 391; chart p. 402 | specified in Run 1 |
| `even_square_center_4` | a 2 x 2 block, 1 to 4 | charts pp. 415, 416, 417 | locked, not yet specified (GAP-002) |

**Why the odd square is the default.** The text under the heading "Square of Nine" describes it directly: it begins "with '1' at the center" and lists the cells on each angle.

**Why the even square is a profile and not a correction.** Gann drew it himself for cotton, eggs, grains and other commodities, and named one plate "Even Squares". It gives different cells for the same angle, so the two must never be mixed in one chart.

**Center value.** Gann allows the center to be 1 or 0 (p. 391). This is a toggle, `center_value`, inside the default profile. The default is 1.
