# Gap register

**No open gap blocks the work.** The exit gate passed in Run 3.

| ID | Severity | Module | Gap | State |
|---|---|---|---|---|
| GAP-001 | CORE_STRUCTURAL | core kernel, `spiral_square` | place of each number, direction, rings, 16 angle lines | CLOSED in Run 1, VERIFIED_PRIMARY |
| GAP-008 | CORE_STRUCTURAL | `column_square` | filling order, square ends, lines | CLOSED in Run 1, VERIFIED_PRIMARY |
| GAP-007 | CORE_STRUCTURAL | `column_square` | slanting lines on plate p. 405 that join the middles of the sides | CLOSED in Run 2: they run between cells, so no cell is on them (ADR-0007) |
| GAP-003 | CORE_STRUCTURAL | `season_ring` | dates and hours at the 16 lines | CLOSED in Run 3, VERIFIED_PRIMARY. Three days were read by the project owner (ADR-0008); 16 October is the least certain |
| GAP-002 | CORE_STRUCTURAL | core kernel | `even_square_center_4`: rings, lines, direction and price per cell | CLOSED in Run 3, VERIFIED_PRIMARY (ADR-0009) |
| GAP-004 | LINEAGE_DISPUTED | `spiral_square` | angle of a cell that is on none of the 16 lines. Output is `null`; no page of the base compilation gives one | OPEN, does not block |
| GAP-005 | none | all | the base compilation is now fully looked through and holds a second print of the lesson (pp. 65 to 67). The Master Commodities Course is still not read | OPEN, does not block |

## Owner decisions
These are choices, not work in the queue.

| ID | Choice | Current setting |
|---|---|---|
| DECISION-001 | Add the modern square-root price rule as a labelled modern module? | Left out: it is nowhere in the 464 pages of the base compilation (ADR-0003) |
| DECISION-002 | Keep the 9 x 9 column square, or cover the spiral only? | Kept (ADR-0003) |
| DECISION-003 | Is the odd square the right default, rather than the even square Gann drew for commodities? | Odd square (ADR-0002) |
| DECISION-004 | Go on without the three unread dates? | No longer needed: the owner read them |
| DECISION-005 | Add the date ring that starts at a market low (plate p. 417)? | Left out: no page gives a rule for it (AP-009) |

## Next clusters
None. A new run needs one of these from the owner: a changed decision above, a sharper copy of chart p. 402, or a new source.

## Ideas for later
- Compare the output of an engine built from this specification with free and open-source Square of Nine tools (owner's idea, 31 December 2026). They count as reference oracles: they can point to a problem, but they never overrule Gann's pages.
