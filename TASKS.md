# TASKS.md

## Goal
Build the calculation engine described in `docs/superpowers/plans/2026-12-31-calculation-engine.md` ("the plan").
Done when: `uv run pytest -q` passes with all 139 test vectors and all 20 invariants, and `git diff --stat main -- specs tests/golden_vectors.json tests/invariants.yaml tests/trace_example.json` prints nothing.

## Limits
- Max agents total: 6
- Max agents running at once: 2
- Max new agents started by any one agent: 1
- Stop and ask me if: tests fail twice on the same task; a change would touch files outside this repo folder; a spec file, test vector or invariant seems to need a change

Rules:
- Before starting any helper, count the agents in the Team log. If any limit would be passed, do not start the helper; leave the task open.
- No agent adds a task that duplicates an existing task. If it finds a duplicate, it merges the notes instead.
- If the same task is claimed and abandoned twice, mark it blocked and stop so the user can look at it.
- If the "Done when" check passes, every running agent finishes its current step, writes a handoff note, and retires.

## Team log
| Agent | Started by | Status |
|-------|------------|--------|
| A1 | me | retired |
| A2 | me | retired |
| A3 | me | retired |
| A4 | me | retired |
| A5 | me | retired |

## Tasks
| ID | Task | Status | Owner | Depends on | Notes |
|----|------|--------|-------|------------|-------|
| T1 | Request handling and the column square (plan Task 1) | done | A1 | | Done when: the test command in Task 1 Step 9 passes and the work is committed |
| T2 | The odd spiral (plan Task 2) | done | A2 | T1 | Done when: the test command in Task 2 Step 4 passes and the work is committed |
| T3 | The even spiral (plan Task 3) | done | A4 | T2 | Done when: the test command in Task 3 Step 4 passes and the work is committed. Same file as T2, so not in parallel |
| T4 | The season ring (plan Task 4) | done | A3 | T1 | Done when: the test command in Task 4 Step 4 passes and the work is committed. Can run beside T2 and T3; the only shared file is `engine.py`, one line each |
| T5 | Decision record, README and playbook, full check (plan Task 5) | done | A5 | T1, T2, T3, T4 | Done when: both checks under "Done when" above pass and the work is committed |

## Gaps found
