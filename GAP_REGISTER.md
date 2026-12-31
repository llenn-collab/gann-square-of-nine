# Gap register

| ID | Severity | Module | Gap | State |
|---|---|---|---|---|
| GAP-001 | CORE_STRUCTURAL | core kernel, `spiral_square` | place of each number, direction, rings, 16 angle lines | CLOSED in Run 1, VERIFIED_PRIMARY |
| GAP-008 | CORE_STRUCTURAL | `column_square` | filling order, square ends, lines | CLOSED in Run 1, VERIFIED_PRIMARY |
| GAP-002 | CORE_STRUCTURAL | core kernel | `even_square_center_4`: ring formula, angle rule, direction, and the price step per cell on plates pp. 415 to 417 | OPEN |
| GAP-003 | CORE_STRUCTURAL | `season_ring` | three chart days not read; start on 20 or 21 March; places for dates between lines | OPEN |
| GAP-004 | LINEAGE_DISPUTED | `spiral_square` | angle of a cell that is on none of the 16 lines. Output is `null` until a source is found | OPEN, does not block |
| GAP-005 | none | all | second primary witness (Master Commodities Course) not read; most of the base compilation not read | OPEN, does not block |
| GAP-007 | CORE_STRUCTURAL | `column_square` | slanting lines on plate p. 405 that join the middles of the sides | OPEN |

## Owner decisions
These are choices, not work in the queue.

| ID | Choice | Current setting |
|---|---|---|
| DECISION-001 | Add the modern square-root price rule as a labelled modern module? | Left out: no primary source on the pages read (ADR-0003) |
| DECISION-002 | Keep the 9 x 9 column square, or cover the spiral only? | Kept (ADR-0003) |
| DECISION-003 | Is the odd square the right default, rather than the even square Gann drew for commodities? | Odd square (ADR-0002) |

## Next clusters
1. GAP-003: read the days on the date plates pp. 409, 411 and 412, compare with p. 436, then specify `season_ring`.
2. GAP-002: specify the even square and its price step.
