# Adapter: season_ring

The dates and hours written at the 16 angle lines of the spiral chart. **Three of the 16 dates are still missing (GAP-003).** Everything else here is settled.

- Base witness: GANN-MSMC-WITS, chart p. 402, with the date lists on pp. 387 and 436 (ADR-0001, ADR-0006).
- Profile: `odd_square_center_1`. Any other gives `E_PROFILE_UNSPECIFIED`.
- `boundary_params`: exactly `{season_start}`.
  - `march_21_chart` (default): the year starts on 21 March, as on chart p. 402 and in the lists on pp. 387 and 431.
  - `march_20_text`: the year starts on 20 March, as in the list on p. 436.
- Port: `calendrical`. For `locate_date` it is `{month_day}`, a month and day written `MM-DD`, already converted to the civil calendar by the caller. For `ray_date` it is `null`.

No year is used anywhere. The dates are printed dates that repeat every year, not computed equinoxes.

## SR-1 Operation `ray_date` (NORMATIVE)
Input `ray_index`. Run CK-7 checks 1, 2 and 5, then find the row of `specs/tables/season_dates.json` for this `season_start` and `ray_index`.
- SR-1a the row has a date: output it as `month_day`.
- SR-1b there is no such row: output `month_day` as `null`. This happens for the odd-numbered lines under `march_20_text`, because p. 436 lists eighths of the year and nothing between them.
- SR-1c the row has `month_day` null: output only `{error_code}` with `E_DATE_UNREAD`.

Result: `ray_index`, `ray_class` and `angle` from `specs/tables/rays.json`, `month_day`, and `chart_hour` from SR-3.
Provenance: chart p. 402; text pp. 387 and 436. VERIFIED_PRIMARY for SR-1a and SR-1b. SR-1c is PROVISIONAL and goes away when GAP-003 closes.

## SR-2 Operation `locate_date` (NORMATIVE)
Input: the date in `input_ports.calendrical.month_day`. Check in this order:
1. CK-7 check 1.
2. The port is `null`, or the date is not `MM-DD`, or there is no such day in any year: `E_DATE_INVALID`. 29 February is a real day.

Then use the first branch that applies, among the rows for this `season_start`:
- SR-2a a row has this `month_day`: output its `ray_index`, with `ray_class`, `angle` and `chart_hour` for that line.
- SR-2b a row with `month_day` null has the same `month`: output only `{error_code}` with `E_DATE_UNREAD`, because this could be the missing date.
- SR-2c otherwise the date is on no line: output `null` for `ray_index`, `ray_class`, `angle` and `chart_hour`.

Result: `month_day`, `ray_index`, `ray_class`, `angle`, `chart_hour`.
Provenance: SR-2a from the table rows, VERIFIED_PRIMARY. SR-2c from ADR-0006: no page gives a place to a date between two lines. SR-2b is PROVISIONAL and goes away when GAP-003 closes.

## SR-3 Hour of a line (NORMATIVE)
`chart_hour` is the row for `ray_index` in `specs/tables/season_hours.json`. It does not depend on `season_start`.
Provenance: chart p. 402. Text p. 383 puts noon at 90 degrees and midnight opposite; text p. 395 gives 15 degrees to the hour. VERIFIED_PRIMARY.

NOTE: to get the cells on the line of a date, pass the `ray_index` to SP-2.

NOTE: the lists on pp. 387 and 436 also name 23 July (one third of the year) and 22 November (two thirds). Those fall at 120 and 240 degrees, where this chart has no line, so they are not in the table.

NOTE: p. 387 gives 20 March as the last day of a year that starts on 21 March. Under `march_21_chart` it is therefore on no line.

NOTE: p. 436 also gives day counts (46, 91, 121, 136, 182, 227, 242, 273, 319, 365). They are shares of 365 rounded to whole days and do not always equal the days between the printed dates. They are not used.
