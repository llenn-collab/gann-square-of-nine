# Gap register

**Paused.** The work waits for three dates. See the Unblocking Card below.

| ID | Severity | Module | Gap | State |
|---|---|---|---|---|
| GAP-001 | CORE_STRUCTURAL | core kernel, `spiral_square` | place of each number, direction, rings, 16 angle lines | CLOSED in Run 1, VERIFIED_PRIMARY |
| GAP-008 | CORE_STRUCTURAL | `column_square` | filling order, square ends, lines | CLOSED in Run 1, VERIFIED_PRIMARY |
| GAP-007 | CORE_STRUCTURAL | `column_square` | slanting lines on plate p. 405 that join the middles of the sides | CLOSED in Run 2: they run between cells, so no cell is on them (ADR-0007) |
| GAP-003 | CORE_STRUCTURAL | `season_ring` | rules, start date, hours and 21 of 24 table rows are done in Run 2. Three chart days cannot be read | BLOCKED_EXTERNAL, see the card |
| GAP-002 | CORE_STRUCTURAL | core kernel | `even_square_center_4`: ring formula, angle rule, direction, and the price step per cell on plates pp. 415 to 417 | OPEN |
| GAP-004 | LINEAGE_DISPUTED | `spiral_square` | angle of a cell that is on none of the 16 lines. Output is `null`; no page of the base compilation gives one | OPEN, does not block |
| GAP-005 | none | all | the base compilation is now fully looked through and holds a second print of the lesson (pp. 65 to 67). The Master Commodities Course is still not read | OPEN, does not block |

## Unblocking Card: three dates on the Square of Nine chart (GAP-003)

**What is missing.** The day of the month at three lines of Gann's chart. The scan is too blurred there to read.

| Line | Hour printed beside it | Printed month | Day |
|---|---|---|---|
| 157 1/2 degrees | 4:30 PM | August | ? |
| 202 1/2 degrees | 7:30 PM | October | ? (might be 16) |
| 337 1/2 degrees | 4:30 AM | February | ? |

**Where it is printed.** W. D. Gann, lesson *Master Charts*, the 33 x 33 spiral chart with 1 in the center and 1089 in the bottom left corner. In *The W.D. Gann Master Stock Market Course* (Wheels in the Sky edition, 2004) it is printed page 402, which is PDF page 405: https://investmenttheory.org/uploads/3/4/8/2/34825752/wdgannbook.pdf. A sharper copy is needed, for example a printed course or another edition, such as the *Master Commodities Course*.

**Steps.**
1. Open your copy and find the chart. The numbers run in a spiral from 1 in the middle.
2. Find the date written outside the square beside "4:30 PM", beside "7:30 PM" and beside "4:30 AM".
3. If you can, read the September date beside "6 PM" too. It should be 22.
4. In GitHub, open the folder `sources/drop_in` on the branch in use and choose Add file, then Create new file.
5. Name it `square_of_nine_dates.md`.
6. Type the dates, and the title, edition and page of the copy you read. Do not upload a scan, because this repository is public.
7. Commit the file, then reply "CLEARED".

**Path:** `sources/drop_in/square_of_nine_dates.md`

Both are required: a file there that is not empty, and "CLEARED". "CLEARED" alone is not enough.

## Owner decisions
These are choices, not work in the queue.

| ID | Choice | Current setting |
|---|---|---|
| DECISION-001 | Add the modern square-root price rule as a labelled modern module? | Left out: it is nowhere in the 464 pages of the base compilation (ADR-0003) |
| DECISION-002 | Keep the 9 x 9 column square, or cover the spiral only? | Kept (ADR-0003) |
| DECISION-003 | Is the odd square the right default, rather than the even square Gann drew for commodities? | Odd square (ADR-0002) |
| DECISION-004 | Go on without the three unread dates? The three lines would then be specified as having no date, and the pause would end | Not decided. The current rule is to pause |

## Next clusters
1. GAP-003: enter the three dates, once supplied.
2. GAP-002: specify the even square and its price step.
