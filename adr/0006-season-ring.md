# ADR-0006: Season ring

Status: ACCEPTED (Run 2).

**1. The default start is 21 March.** The chart being specified prints it (p. 402), and two of Gann's lists agree (p. 387, signed, 10 January 1955; p. 431, unsigned). The list on p. 436 (signed, 26 January 1955) and the circle plates on pp. 409 and 411 start on 20 March. That start is kept as the toggle value `march_20_text`. The other seven eighths of the year are the same in both.

**2. The September date is 22 September.** The day on the chart cannot be read. The list on p. 387 has the same start as the chart and gives 22 September, and so does p. 436.

**3. A missing day stays missing.** Three days on the chart (157 1/2, 202 1/2 and 337 1/2 degrees) cannot be read on the only copy found. They are not filled in from the spacing of the others, because the printed dates are not evenly spaced. An engine reports `E_DATE_UNREAD` for them.

**4. A date between two lines is on no line.** All 464 pages were looked through and none gives a place to such a date on this chart. The output is `null`, as for cells in between (ADR-0005, item 3).

**5. Other date lists are not mixed in.** Pages 158 and 159 count the year from 22 December and give some different dates. They belong to another lesson and are recorded as AP-008.
