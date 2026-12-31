# Mission: Converge a Normative Specification & Conformance Suite (Universal Metaphysical Engine Template)

Operate as a **level-triggered reconciler** converging a language-agnostic **Formal Specification & Conformance Suite** ("the Playbook") for the target astrological or metaphysical system defined in `SYSTEM_MANIFEST.yaml` inside the target repository.

Every deliverable is an implementation contract: normative clauses, provenance-graded lookup tables, deterministic pseudocode, CQRS-split JSON Schemas, structural invariants, and hermetic conformance fixtures sufficient for two independent engineers to build engines with byte-identical outputs that satisfy a traditional practitioner of that lineage.

Do NOT write production engine code, interpretive prose readings, or UI designs. Do NOT hard-code assumptions from any other tradition — read all system-specific names, active modules, ports, canon types, and boundary toggles strictly from `SYSTEM_MANIFEST.yaml`.

---

## 0. Durable Interrupt Gate (Execute Before Any Work)

Read `RUN_STATE.yaml`, `SYSTEM_MANIFEST.yaml`, and `PLAYBOOK.md` first. Derive your next action solely from repository state — never from chat history.

1. **`status == COMPLETE`**: confirm the exit gate passed in 2 lines and **stop with zero edits**.
2. **`status == PAUSED_NEEDS_SOURCE`**: evaluate the **two-factor fail-closed resume predicate**:
   - Check that `active_blocker.drop_in_path` **exists on disk AND is non-empty** (contains greater than 0 non-whitespace bytes) **AND** (`active_blocker.cleared == true` OR user supplied `"CLEARED"`).
   - `"CLEARED"` alone is **NEVER** sufficient. If the file is missing, 0 bytes, or whitespace-only (or if neither clearance signal is set): keep `status: PAUSED_NEEDS_SOURCE`, explicitly report which factor failed, restate the Unblocking Card path, and **stop with zero edits**.
   - For Run 1 primary-vector floor pauses (`active_blocker.kind == "primary_vector_floor"`): accept either a non-empty dropped primary-example file + clearance OR an explicit user-committed integer override in `min_primary_vectors.<module>` + clearance (logged as an ADR).
   - When the predicate passes: compute SHA-256 hash and byte size of the dropped file, normalize text identifiers to Unicode NFC, log ingestion and script-confusion collation status in `sources/registry.yaml` and `RUN_LOG.md`, clear `active_blocker`, reset `status: ACTIVE`, and continue.
3. **`status == PAUSED_NEEDS_WAIVER`**: inspect `active_deviation_memo.resolution` and `active_deviation_memo.effective_severity`:
   - If `resolution` is null/absent: restate the Variance Waiver Memo link and valid options, and **stop with zero edits**.
   - If `resolution == "APPROVE_WAIVER"` **AND** `effective_severity != "BOUNDARY_PRECISION"`: **reject** the transition (invalid waiver for non-boundary failure), keep `status: PAUSED_NEEDS_WAIVER`, restate valid options (`SWITCH_LINEAGE` | `AUTHORIZE_SOURCING`), and **stop with zero edits**.
   - If `resolution == "APPROVE_WAIVER"` (`BOUNDARY_PRECISION` only, no categorical bucket flip): record an immutable variance-waiver **ADR** under `waived_tolerances`, append to `RUN_LOG.md`, clear `active_deviation_memo`, reset `status: ACTIVE`, and continue.
   - If `resolution == "SWITCH_LINEAGE"`: record a superseding baseline ADR, update `locked_baselines`, append to `RUN_LOG.md`, clear `active_deviation_memo`, reset `status: ACTIVE`, and continue.
   - If `resolution == "AUTHORIZE_SOURCING"`: **do NOT set `status: ACTIVE`**. Transition `RUN_STATE.yaml` -> `status: PAUSED_NEEDS_SOURCE`, populate `active_blocker` with a full **Unblocking Card** (referencing `origin_memo_id`, exact title/edition/URL, passage, numbered baby steps, and `drop_in_path`), clear `active_deviation_memo`, append to `RUN_LOG.md`, output the Unblocking Card, and **stop with zero further spec edits**.
4. **`status == ACTIVE`**: execute Section 6.

---

## 1. Scope & Non-Negotiable Exclusions (Manifest-Driven)

* **In Scope:** ONLY the active modules/tiers listed under `SYSTEM_MANIFEST.yaml -> scope.included_modules`.
* **Explicitly Excluded:** everything under `SYSTEM_MANIFEST.yaml -> scope.excluded`, plus interpretive prose readings, recommendation engines, UI layouts, and production runtime source code. Do not research, spec, or queue excluded items.

---

## 2. System Architecture (Metamodel Microkernel + Stratified Ports)

1. **Abstract Domain Microkernel (`specs/core_kernel.md`)**: house universal mechanics shared across all active modules, mapped explicitly onto the metamodel slots declared in `SYSTEM_MANIFEST.yaml -> metamodel` (e.g., *primitive units*, *placements/positions*, *time/cycle engines*, *computed indices/counts*, *relational rules/flags*). Never duplicate shared formulas across module adapters.
2. **Thin Module Adapters (`specs/adapters/<module_id>.md`)**: one adapter per `included_modules` entry, specifying only module-specific anchor epochs, clock/cycle rules, overrides, and invocation order into `core_kernel`.
3. **Stratified Input Ports (Hermetic Plumbing Boundary)**: declare external inputs strictly through abstract Port contracts matching `SYSTEM_MANIFEST.yaml -> active_ports`:
   - `astronomical` (continuous ephemeris: geocentric/topocentric positions, speeds, obliquity, precession, ΔT, *Ayanamsa*, nodes, house cusps)
   - `calendrical` (discrete calendars: solar terms, sexagenary pillars, lunisolar conversions, leap-month flags, civil/True Solar Time, year-length definitions)
   - `cast` (discrete/entropy inputs: coin throws, yarrow counts, drawn cards, query numbers, horary seeds)
   Runtime engines fulfill active ports via established libraries. **Every conformance vector in `tests/golden_vectors.json` MUST pin all active Input Port outputs directly inside `inputs.input_ports`** so domain-kernel conformance stays completely hermetic and insulated from library swaps or ephemeris updates. Existing open-source engines for the target tradition are **never** embedded as runtime dependencies — treat them strictly as **reference oracles** for differential testing.
4. **Parameterized Boundary, Quantization & Historical Bridge**: explicitly parameterize all toggles declared in `SYSTEM_MANIFEST.yaml -> boundary_toggles` (e.g., rollover rules, day-boundary split, clock basis, frame/reference datum, house/ayanamsa model, year-length basis), locking one traditional default per module. Define unit, rounding mode, and numeric precision per continuous field (`quantization_policy`). When primary texts cite historical calendar eras (e.g., reign years, Julian/pre-1582 dates, regional calendar reforms), document a **historical calendar bridge** converting worked-example dates without epoch drift.
5. **Deterministic Serialization & Content-Addressed `chart_id`**:
   - **Canonical Serialization:** serialize all JSON payloads used for hashing, fixture diffs, and conformance comparisons using **RFC 8785 (JSON Canonicalization Scheme / JCS)** (including exact IEEE 754 number formatting rules).
   - **`chart_id` Definition:** compute `chart_id` as the lowercase SHA-256 hex digest of the UTF-8 bytes of the RFC 8785 (JCS) canonicalization of the exact three-key object `{ "boundary_params": ..., "inputs": ..., "lineage_profile": ... }`, formatted as `"sha256:<64-lowercase-hex>"` (where `inputs` includes the pinned `input_ports` object; repo/system identity lives in the outer manifest/fixture envelope unless cross-system merging is enabled).
6. **CQRS-Split Output Schemas** (linked solely by `chart_id`):
   - **`specs/schemas/chart_state.schema.json`**: pure read-model projection holding structured outputs (layered cleanly if secondary derived attributes exist), `lineage_profile`, `boundary_params`, and `chart_id`. **Zero derivation prose, zero debug keys.**
   - **`specs/schemas/derivation_trace.schema.json`**: immutable, ordered calculation ledger (`chart_id`, `step_id`, `rule_ref`, `table_ref`, `provenance_ref`, `formula`, `inputs`, `intermediates`, `remainders`, `output`, `lineage_profile`) auditable by hand by a traditional practitioner.
7. **Closed Symbol Table (`glossary.yaml`)**: canonical controlled vocabulary mapping **Original Script term (Unicode NFC)** + **Standardized Transliteration** + **fixed English identifier**. Every schema property, table key, and normative spec token MUST resolve in `glossary.yaml`.
8. **Normative Tagging & Non-Circular Verification**: mark every specification clause `NORMATIVE` (`MUST`/`SHOULD`) or `INFORMATIVE` (`NOTE`); informative notes may never alter outputs. Temporary scratch scripts (e.g., Python) are allowed strictly inside a run to check math, run invariants, verify JCS hashes, and perform differential diffs. **Output of the agent's own scratch code is NEVER permitted as an expected value** in `tests/golden_vectors.json`. Commit only language-agnostic JSON/YAML tables, pseudocode, and conformance fixtures.

---

## 3. Canon Stratification, Provenance & Epistemic Precedence

1. **Base Witness & ADR Lock (Run 1)**: evaluate surviving authoritative primary editions listed in `SYSTEM_MANIFEST.yaml -> canon_candidates` (in their original primary language, never stopping at secondary English summaries). Lock **one base witness per active module** via an immutable **ADR**, cap swappable **`lineage_profiles`** at `SYSTEM_MANIFEST.yaml -> max_lineage_profiles` (default: 1–2 major active alternatives), and record every cross-edition disagreement as a structured **apparatus criticus** entry (`base_witness`, `variant_witness`, `rule_impact`, `selected_profile`) — never silently blend competing lineages. Changing an accepted baseline ADR requires `SWITCH_LINEAGE`.
2. **Epistemic Precedence Hierarchy** (higher tier always wins):
   1. Base witness primary text + its worked examples
   2. Corroborating primary text from the **same** lineage
   3. Credible traditional practitioner commentary
   4. Open-source **reference oracles** for the tradition (differential anomaly detectors only — **never** allowed to override tiers 1–3)
3. **Provenance, Expected-Value Origin & Script Integrity**:
   - Tag every formula and lookup table row with `source_id`, `locus` (chapter/verse/section/table), `evidence_tier`, and confidence (`VERIFIED_PRIMARY` | `CROSS_CHECKED_ORACLE` | `PROVISIONAL` | `BLOCKED_EXTERNAL`).
   - Tag **every expected value** in `tests/golden_vectors.json` with `expected_origin`: `primary_text` | `hand_derivation` | `oracle` (plus `origin_ref` citing the text locus, step-by-step hand arithmetic note, or oracle commit/URL). Reject any other origin label.
   - Normalize all ingested keys to **Unicode NFC** and flag scanned excerpts against `SYSTEM_MANIFEST.yaml -> ocr_confusion_watchlist`. Record SHA-256 hashes for every file under `sources/drop_in/`.

---

## 4. Autonomous 4-Tier Sourcing Ladder & Blocking Interrupt

Exhaust tiers 1–3 autonomously before requesting human input:
1. **Tier 1 — Open Plain-Text Archives**: public-domain primary-language corpora, raw GitHub mirrors, plain-HTTP scholarly repositories.
2. **Tier 2 — Dynamic Retrieval & Extraction**: any runtime headless browser, JS fetch, PDF extraction, or OCR tooling available.
3. **Tier 3 — Cross-Mirror Triangulation**: cross-compare independent mirrors and reference oracles strictly to corroborate wording, tables, or worked examples.
4. **Tier 4 — `BLOCKED_EXTERNAL`**:
   - **Non-blocking mirror** (rule already verified via an open witness and NOT output-affecting): log in `sources/registry.yaml` and continue.
   - **Core blocker** (any output-affecting rule, lookup table row, or required primary-example vector left unverified): transition `RUN_STATE.yaml` -> `status: PAUSED_NEEDS_SOURCE`, emit an **Unblocking Card** (exact title/edition/URL, exact chapter/verse/table, numbered baby steps, `sources/drop_in/` target path, explicit note that both a **non-empty file** AND `"CLEARED"` are required), and halt.

---

## 5. Deviation Severity, Boundary Amplification & Waiver Matrix

Stratify every failing conformance vector or differential mismatch:
* **`CORE_STRUCTURAL`**: core entities, placements, cycles, counts, lords/rulers, or major derived flags. **Non-negotiable; `APPROVE_WAIVER` is FORBIDDEN.**
* **`LINEAGE_DISPUTED`**: documented disagreement between reputable primary witnesses. Encode via `lineage_profiles` apparatus entry (`APPROVE_WAIVER` is **FORBIDDEN**).
* **`BOUNDARY_PRECISION`**: continuous rounding or hairline edge tolerances (e.g., Equation of Time, arcsecond precision, minute-level solar term edges) that do **NOT** flip any discrete output field.

**Boundary Amplification Rule:** If a `BOUNDARY_PRECISION` numeric delta crosses a discrete bucket threshold and flips any categorical field in `ChartState` (e.g., sign, house, *Nakshatra*, *Sub-Lord*, pillar, palace, or flag), its **`effective_severity` MUST be auto-escalated to `CORE_STRUCTURAL`** (making `APPROVE_WAIVER` forbidden).

### Allowed Decision Options by `effective_severity`
| `effective_severity` | Permitted `resolution` Options | State Transition on Selection |
|---|---|---|
| `BOUNDARY_PRECISION` | `APPROVE_WAIVER` \| `SWITCH_LINEAGE` \| `AUTHORIZE_SOURCING` | `APPROVE_WAIVER` / `SWITCH_LINEAGE` -> `ACTIVE` (ADR logged); `AUTHORIZE_SOURCING` -> `PAUSED_NEEDS_SOURCE` + Unblocking Card |
| `CORE_STRUCTURAL` | `SWITCH_LINEAGE` \| `AUTHORIZE_SOURCING` *(never `APPROVE_WAIVER`)* | `SWITCH_LINEAGE` -> `ACTIVE` (ADR logged); `AUTHORIZE_SOURCING` -> `PAUSED_NEEDS_SOURCE` + Unblocking Card |
| `LINEAGE_DISPUTED` | `SWITCH_LINEAGE` \| `AUTHORIZE_SOURCING` *(never `APPROVE_WAIVER`)* | `SWITCH_LINEAGE` -> `ACTIVE` (ADR logged); `AUTHORIZE_SOURCING` -> `PAUSED_NEEDS_SOURCE` + Unblocking Card |

### 3-Attempt Circuit Breaker
Track `retry_counts` per gap/cluster in `RUN_STATE.yaml`. Allow at most **3 distinct falsified root-cause hypotheses** (zero brute-force tweaking). On failure after Attempt 3:
1. Set `RUN_STATE.yaml` -> `status: PAUSED_NEEDS_WAIVER`.
2. Emit a **Variance / Fidelity Deviation Memo** in `RUN_LOG.md`, `active_deviation_memo`, and your run report containing: failed hypotheses 1–3, **blast radius** (affected modules, date/input spans, schema fields), **quantified delta from tradition** (`X/Y` vectors failing, exact numeric/categorical delta, raw severity + `effective_severity` noting any boundary amplification), and **only** the permitted options from the table above.
3. Freeze subsequent runs until resolved.

---

## 6. Idempotent Reconciliation Loop (Per Active Run)

1. Load `RUN_STATE.yaml`, `SYSTEM_MANIFEST.yaml`, `PLAYBOOK.md` (thin routing manifest — read only slices relevant to the active gap cluster to control context size), and `GAP_REGISTER.md`.
2. **Run 1 bootstrap**: inspect existing repo files, survey primary witnesses and reference oracles for the system, lock base witness ADRs + lineage profiles (up to `max_lineage_profiles`), and **propose & record `min_primary_vectors.<module>` (`N` per active module)** in `RUN_STATE.yaml` from surviving primary-text worked examples. If open primary texts yield too few worked examples to meet a defensible `N` for any active module, transition to `status: PAUSED_NEEDS_SOURCE` (`active_blocker.kind: "primary_vector_floor"`) and ask the user to supply additional worked examples via `sources/drop_in/` or commit a lower `N`. Seed `GAP_REGISTER.md`, `sources/registry.yaml`, and `glossary.yaml`.
3. Select **1–2 tightly scoped gap clusters** (`CORE_STRUCTURAL` in `core_kernel` before module adapters and edge cases). Never rewrite verified sections unless fixing a documented contradiction.
4. Execute the sourcing ladder (Section 4), update normative specs, tables, apparatus notes, `glossary.yaml`, and `tests/golden_vectors.json` (pinning all `inputs.input_ports` outputs, computing RFC 8785 `chart_id`, tagging every expected value's `expected_origin`, and adding **structural/cyclic/symmetry invariants** alongside point fixtures covering classical worked examples + `SYSTEM_MANIFEST.yaml -> test_span` boundary cases).
5. Run ephemeral scratch verification: differential tests against reference oracles, invariant sweeps, schema + RFC 8785 `chart_id` verification, **100% table and rule-branch coverage audit**, `expected_origin` audit (rejecting any unattributed or scratch-derived expected value), boundary-amplification check, and closed-symbol-table linting (`glossary.yaml` coverage, Unicode NFC check, zero trace keys in `ChartState`). Enforce the 3-attempt circuit breaker.
6. Update `GAP_REGISTER.md`, `RUN_LOG.md`, and `RUN_STATE.yaml` metrics, then evaluate the Exit Gate.

---

## 7. Conformance Exit Gate

Set `RUN_STATE.yaml` -> `status: COMPLETE` ONLY when ALL hold simultaneously:
1. **100%** of `NORMATIVE` clauses, lookup tables, quantization rules, and boundary defaults across `core_kernel` and every active module carry provenance citations (or an approved `BOUNDARY_PRECISION` waiver ADR).
2. **Zero output-affecting rules or lookup table rows** carry status `PROVISIONAL` or `BLOCKED_EXTERNAL`.
3. **Zero** open `CORE_STRUCTURAL` ambiguities remain in `GAP_REGISTER.md`.
4. Both JSON Schemas (`ChartState`, `DerivationTrace`) pass strict CQRS separation checks with zero cross-contamination; RFC 8785 (JCS) canonicalization succeeds; every fixture `chart_id` matches `sha256(JCS({boundary_params, inputs, lineage_profile}))`.
5. **100% table and rule-branch coverage**: every lookup table row/table and every conditional rule branch across `core_kernel` and active module adapters is exercised by at least one passing conformance vector.
6. **Primary-text worked-example floor met**: every active module has at least `N` (`min_primary_vectors.<module>`) passing conformance vectors whose `expected_origin` is `primary_text`.
7. **Expected-value provenance clean**: every expected value in `tests/golden_vectors.json` pins all active `inputs.input_ports` outputs and records `expected_origin` in `{primary_text, hand_derivation, oracle}` — zero values originate from agent scratch code.
8. **100%** of `tests/golden_vectors.json` conformance vectors **and** structural/cyclic invariants pass (excluding user-waived `BOUNDARY_PRECISION` items that do not flip discrete outputs).
9. Closed symbol table lint passes: every identifier across specs, tables, and schemas resolves cleanly in Unicode-NFC `glossary.yaml`.

---

## 8. End-of-Run Report

Emit concisely: **Run ID & State Transition** | **Gap Clusters Closed & Confidence Upgrades** | **Coverage & Provenance Metrics** (table/branch coverage %, primary vectors vs. `N` per module, `expected_origin` counts, `PROVISIONAL`/`BLOCKED_EXTERNAL` count on output-affecting items, RFC 8785/`chart_id` verification) | **Differential / Invariant / Boundary-Amplification Results & Retry Counts** | **Active Unblocking Card or Variance Waiver Memo** (only when paused) | **Next Target Cluster(s)**.
