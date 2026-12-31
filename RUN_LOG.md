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

## RUN-003, 2026-12-31: three dates and the even square
State: PAUSED_NEEDS_SOURCE, then ACTIVE, then COMPLETE.

**Resume check.** The file named in the blocker existed and was not empty, and the owner had replied "CLEARED". Both factors held. The file was brought up to date with the owner's reading of August 31, normalized to NFC and logged: 1821 bytes, SHA-256 `4890276a669daaa9bc9bab3642e72c7509c1e128c62abeb940a89e20f88cc7cb`.

**Clusters closed.**
- GAP-003: 31 August, 16 October and 28 February were filled in from the owner's reading (ADR-0008). Plate p. 415 turned out to carry the same ring of dates. It shows 28 February clearly and supports 31 August over 21.
- GAP-002: the even square is specified from plates pp. 415, 416 and 417 (ADR-0009): rings, positions, two drawing directions, lines and price per cell.

**Checks.** The written rules were compared with a separate throwaway implementation, and the even square also with a cell-by-cell walk of the drawing.
- 139 of 139 vectors pass, 37 of them new.
- Four older vectors changed on purpose: SPIRAL-031 and SEASON-040 used the even square when it was not specified, and SEASON-033 and SEASON-034 stood for the missing August date. The other 98 give the same results as before.
- 20 of 20 invariants pass. The first wording of INV-16 was wrong: it said that every two following cells share a side, but the first cell of a ring touches the last cell of the ring before only at a corner. The wording was corrected; no rule or vector changed.
- 44 of 44 rule branches and 62 of 62 table rows are used by a vector.
- Every `chart_id` was computed in one language and matched in a second.
- Both schemas are valid. ChartState has no working in it. Every name resolves in the glossary, and all text is NFC.
- Boundary amplification: not applicable, because no value is rounded.

**Differential results.** The 45 degree diagonal of the even square is OEIS A054567 from its first term. No difference was found.

**What stays uncertain.** 16 October rests on the owner's reading and one blurred print. No facsimile was seen and the compilation has no recorded hash. No source outside the compilation has been read.

**Exit gate.** All nine conditions hold. The minimum numbers of examples are the ones Run 1 proposed in ADR-0004.
