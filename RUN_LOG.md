# Run log

## RUN-001, 2026-12-31: bootstrap
State: no state file, then ACTIVE.

**Start.** The repository held a README and an icon. The manifest was filled in from the sources; each choice has an ADR.

**Survey.** Read pp. 389 to 423 and 436 to 439 of the base compilation as page images. Checked three number sequences at OEIS and two open-source calculators. Two public copies of the Master Commodities Course did not load.

**Clusters closed.** GAP-001 (spiral) and GAP-008 (column squares).

**Checks.** A throwaway implementation of the written rules was compared with expectations typed from the pages or worked by hand.
- 61 of 61 vectors pass on the first attempt, so no retry was counted.
- 11 of 11 invariants pass, over cells 1 to 1089, lines to ring 40, nine squares of side 9 and one of side 19.
- Every `chart_id` was computed in one language and matched in a second.
- Both schemas are valid. ChartState has no working in it. Every name resolves in the glossary, and all text is NFC.
- Boundary amplification: not applicable, because no included value is rounded.

**Differential results.**
- OEIS A054552, A033951 and A054567 agree with lines 0, 12 and 8 on rings 1 to 11.
- The square-root rule in ORACLE-GANNLAB does not reproduce the drawn chart. See AP-003. It is a modern rule outside the scope, so it is recorded and not treated as a failing vector.

**What was not verified.** No facsimile of the original lesson was seen. The compilation has no recorded hash because it could not be downloaded. The day of the month at four chart lines could not be read.

**Why the run did not pause.** No open gap has used up the search for sources yet: other plates in the same book also carry dates. The proposed floors are met for the two finished modules, and `season_ring` has enough primary examples to meet its floor.

## RUN-002, 2026-12-31: season ring
State: ACTIVE, then PAUSED_NEEDS_SOURCE.

**Survey.** Went through all 464 PDF pages of the base compilation. `sources/registry.yaml` lists what was used and what was ruled out. New finds: an earlier print of the Square of Nine lesson (pp. 65 to 67, signed 17 January 1931), a signed date list that starts on the same day as the chart (p. 387), and two more date lists (pp. 158 to 159 and p. 431). The modern square-root price rule is on none of the pages.

**Clusters.**
- GAP-003 (season ring): both operations, the hours, the start date and 21 of 24 date rows are specified. Three days on the chart cannot be read, even at 500 percent, and a web search found no sharper copy.
- GAP-007 (slanting lines on plate p. 405): closed. They run between cells (ADR-0007).

**Correction to Run 1.** Run 1 left the slanting lines as unspecified cells. An enlarged view shows that no cell is on them, so no table row changed.

**Checks.** The written rules were again compared with a separate throwaway implementation.
- 102 of 102 vectors pass, 41 of them new. No retry was counted. The 61 vectors of Run 1 are unchanged.
- 14 of 14 invariants pass.
- 32 of 32 rule branches are used by a vector. 59 of 62 table rows are used; the other three are the unread dates.
- Every `chart_id` was computed in one language and matched in a second.
- Both schemas are valid. ChartState has no working in it. Every name resolves in the glossary, and all text is NFC.
- Boundary amplification: not applicable, because no value is rounded.

**Differential results.** The spiral results against OEIS are unchanged. No reference calculator with sourced dates was found, so the dates rest on Gann's own pages.

**What was not verified.** The three days on the card. The September day on the chart itself, which is also blurred; 22 September comes from two of Gann's lists. The compilation still has no recorded hash.

**Why the run paused.** The search for sources is used up and three output-affecting table rows are unverified, which is the case the instructions name for a pause.
