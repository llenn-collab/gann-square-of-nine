# ADR-0004: Minimum primary examples per module

Status: PROPOSED by Run 1 and recorded in `RUN_STATE.yaml`. The owner may commit other numbers.

| Module | N | Primary examples found | Basis |
|---|---|---|---|
| `spiral_square` | 8 | 30 | four cell lists and four statements in the text, plus the drawn chart |
| `column_square` | 6 | 17 | square ends and centers in the text, plus three plates |
| `season_ring` | 8 | 8 eighth-of-a-year dates in the text, six of them confirmed on the chart | p. 436 and p. 402 |

"Found" for the first two modules counts vectors in `tests/golden_vectors.json` with at least one expected value read from Gann. N is met for them. `season_ring` has enough examples to meet N, but its vectors are not written yet.
