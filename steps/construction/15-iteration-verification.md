# Step 15 — Iteration Verification

## Inputs
- `Iteration Plan`: Scope IDs `S1` and `D1`, Iteration Exit Criteria.
- `Test Plan`: Test IDs, Scope IDs, Status, Test file and Evidence.
- `Acceptance Test Plan`: A-IDs, Scope IDs, Feature file, Executed and Result; when the iteration has UI scope, `UI Evidence (14C)` and `UI Visual Review (14C)`.
- `Deployment Backlog`, `Iteration Plan` and the deployment increment evidence from 14D (`D1`, commands, files, artifact updates).
- Approved `Logical View` diagrams, `Use Case Realization`, `Domain-to-Design Transition Map`, `SW Architecture Document`.
- Approved `Design System`, `Visual Specs`, `Interaction Spec`, `UI Technology Mapping` and screen assets when the iteration has UI scope.
- Feature and test baselines from 14A and 14B; production source tree and build layout.
- If mutation is enabled: `Test Quality` block of the Iteration Plan, PIT report from 14B, `mutation-baseline.json`, allowlist and triage table.
- If quality is enabled: `Code Quality` block of the Iteration Plan, Sonar gate, `quality-baseline.json`, allowlist and triage table.

## Output contract
- Produce the `Iteration Verification` artifact for the iteration (master path, iteration-scoped). Do not write it into the Test Plan.
- **Design Conformance (14D)**: one row per checked element: element | source | implementation | verdict (`MATCH`, `MISSING`, `EXTRA`, `DIVERGENT`) | action.
- **UI Conformance (14D)** when the iteration has UI scope: one row per `(state, component_states.id)` pair declared in `Implementation Non-Negotiables`: state | component state | mock | implementation | evidence | verdict (`MATCH` only). Every row needs a visual evidence file under `05 Test/evidence/{iteration}/ui/`; a row may be `MATCH` only when its state has a `MATCH` row in the 14C `UI Visual Review` with the same capture file, equal mock/capture dimensions, reviewer and date. When the iteration has no UI scope, keep the section with `not applicable` and the tailoring rationale.
- **Iteration Plan Coverage (14D)**: one row per `Scope ID`, including `S1` and `D1`: UC/scenario | design | implementation | Test IDs | A-IDs | evidence | verdict (`COVERED`, `DEFERRED`, `MISSING`, `PARTIAL`). For `D1`, design/tests columns may be `n/a` and the evidence is the 14D verification evidence.
- **Iteration Exit Criteria (14D)**: one row per criterion: evidence | verdict (`MET`, `NOT MET`).
- **Deployability (15)**: one row per deployment Scope ID (`D1`, or `D-xx` when more than one is approved): Scope ID | Task | Evidence | Verdict (`DONE`, `DEFERRED`, `MISSING`). `DONE` requires the executed verification evidence from 14D; `DEFERRED` requires an approved row in Uncovered and Deferred; `MISSING` blocks the gate.
- **Build Evidence** and **Verdict** (`Overall: READY` or `NOT READY`).
- **Test Quality (Mutation)** when the Iteration Plan enables it: one row per slice with score, target, killed, survived, no coverage, trend and verdict; survivor triage with class, measure, owner and status. Omit when mutation is off.
- **Code Quality** when the Iteration Plan enables it: one row with gate, coverage, duplication, issues, critical findings and verdict; finding triage with class, measure, owner and status. Omit when quality is off.
- No code edits. The Test Plan is not modified here; it closes in 14B.

## Preconditions
- `OK 14D` approved (deployment increment complete or explicitly deferred with approval).
- `test_guard.py --features --verify` and `test_guard.py --tests --verify` pass; `ui_guard.py --verify` passes when the domain has UI artifacts.
- The build tree compiles before reviewing: run the project's compile command.
- Scope IDs and exit criteria are present in the Iteration Plan; the `Deployment Backlog` reflects the real 14D status.
- If mutation is enabled: `mutation_report.py` produced a triage with no `UNCLASSIFIED` survivor and protected invariants are clean.
- If quality is enabled: `quality_report.py` produced a triage with no `UNCLASSIFIED` finding, the gate is green and no new non-allowlisted blocking finding remains.

## Rubric
- Design Conformance: every row `MATCH`; no `MISSING`, `EXTRA` or `DIVERGENT`.
- UI Conformance: every `(state, component_states.id)` pair `MATCH` with visual evidence and a matching 14C `UI Visual Review` row; no `MISSING` or `DIVERGENT`. A UI deviation routes to 14B, never fixed here.
- Plan Coverage: every Scope ID (`S` and `D`) `COVERED` or `DEFERRED` with approval; no `MISSING` or `PARTIAL`.
- Exit Criteria: every criterion `MET`.
- Deployability: every deployment Scope ID `DONE` or approved `DEFERRED`; `DONE` is backed by a real executed command or check, never by a documentation claim.
- `Overall: READY` only when all checks above are green; a `COVERED` item without tests is valid only with an explicit no-test rationale in `Evidence`.
- A design element that contradicts an approved postcondition is a stale diagram: route it to 9B, not to code.
- Test Quality: `rubrics/mutation-quality.md` verdict is `YES`, or `CONDITIONAL` with recorded debt under advisory. Under blocking, `CRITICAL` or `REGRESSION` blocks `READY`.
- Code Quality: `rubrics/code-quality.md` verdict is `YES`, or `CONDITIONAL` with recorded debt under advisory. Under blocking, any new non-allowlisted blocking finding blocks `READY`; the final server gate is authoritative.

## Evidence required
- Build command and result.
- Design conformance matrix; UI conformance matrix with one visual evidence file per state when UI scope.
- Plan coverage matrix (includes `D1`); exit criteria table.
- Deployability table with executed evidence for every `D-xx`.
- Test and feature guard OK; the orchestrator runs `gate.py --guard` for `OK 15`.
- `up-reviewer` verdict using `rubrics/conformance.md`; a `NO` blocks the gate.
- If mutation is enabled: report path, triage table and effect evidence per measure; `up-reviewer` verdict using `rubrics/mutation-quality.md`.
- If quality is enabled: gate, scorecard, triage, early-feedback closure evidence and effect evidence per measure; `up-reviewer` verdict using `rubrics/code-quality.md`.
- Non-`MATCH` rows with route: 14B TDD item, 9B, 9A or 8.
- `OK 15` request.

## Anti-patterns
- Using the Test Plan as the home of the coverage matrix.
- Marking a `MISSING` item or deployment task as `DEFERRED` without approval.
- Re-running test suites here; 14C owns execution and the Test Plan owns unit/integration evidence.
- Declaring `READY` with an uncovered Scope ID, a `NOT MET` criterion, or a `MISSING`/`DEFERRED` deployment task without approval.
- Declaring `DONE` from documentation alone without running the 14D verification command.
- Reviewing the whole Logical View folder on every iteration.
- A test or feature changed after approval; hiding blind spots behind a high score, or allowlisting without evidence.
- Blocking on legacy debt or treating the first quality baseline as a pass.
- Declaring UI `MATCH` from class existence, roles or a browserless structure test without the mock regions and the visual evidence file.
- Aligning or fixing the view or deployment artifacts in this step; a deviation routes to 14B or 14D.
