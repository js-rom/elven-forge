# Step 1 — Construction Iteration Plan

## Inputs
- `Requirements Ranking`, `Use Case Model` and the fully dressed use case for the selected pending UC.
- Master architecture and design baseline from elaboration and previous construction iterations.
- `Construction Iterations History` and `Construction Iterations Ledger`; run `get-calibration-baseline.ps1` against the ledger.
- Calibration sample: only `high` construction iterations and `full` or `slice` use cases. Exclude low, medium, open, refactor-only, support, deployment-only and retired records.
- `Deployment Backlog` (or the deployment readiness ladder when the backlog does not exist yet) to select one deployment/environment task.
- `Supplementary Specification`, config tailoring (UI, persistence, quality, mutation) and active schema instruction/template for the iteration plan.

## Output contract
- Master `Iteration Plan` for iteration `C#`: scope, selected use case, tasks, estimates, risks, buffer and exit criteria.
- Every scope item has a stable `Scope ID`: one `S1` for the selected fully dressed use case (or a justified slice) and one `D1` for the mandatory deployment/environment task (`D-xx` from the `Deployment Backlog`). Additional items require explicit justification.
- `D1` may be `N/A` only with an explicit approved rationale; the backlog records the status and the reason.
- Every scope item declares its planned outcome and its verifiable evidence; the `D1` outcome is a deployable increment (artifact, pipeline, environment, migration or smoke check).
- When `Code Quality` is `on`, the plan declares the local Community host, project key, binding, early-feedback mode (`SonarQube for IDE Connected Mode` + official MCP `analyze_file_list`), changed-line scope, strict blocking policy for all four finding types, exact allowlist policy and outage/bridge fallback.
- Deferred or out-of-scope items are listed with a `Scope ID` and a reason.
- `Historical Calibration` section with sample size, confidence and the three references; or `no historical baseline`.
- A task-based estimate outside 30% of the historical range must be justified, or the estimate adjusted before the gate.
- Open the iteration record in `Construction Iterations Ledger` with the calibration snapshot; update the selected `Deployment Backlog` row to `in_progress`.

## Preconditions
- Phase is construction and there is no active iteration, or the previous cycle was closed.
- The selected use case is fully dressed; if it is still brief, stop and route to elaboration for fully dressed completion.
- The architecture baseline and schema instruction/template are loaded; history and ledger loaded.

## Rubric
- Scope selects one pending UC by ranking, risk and coverage, plus one bounded deployment/environment task.
- Every scope item traces to a use case or ranking row or to a `D-xx` backlog row.
- Every scope item has a unique `Scope ID`; deferred items have a reason.
- When Code Quality is enabled, the early local feedback bridge and the final server gate are both declared.
- Exit criteria include the deployable increment and design/acceptance evidence; estimates follow the calibration contract, not intuition.
- No design or code is produced in this step.

## Evidence required
- Calibration numbers, sample size and confidence (or `no historical baseline`).
- Scope list with `S1`, `D1`, exclusions and rationale.
- Ledger record opened; `Deployment Backlog` row marked `in_progress`.
- `OK 1` request.

## Anti-patterns
- Planning several use cases, or a UC that is not fully dressed, without justification.
- Omitting the deployment/environment task or silently marking it `N/A`.
- Designing or coding before the plan is approved.
- Estimating from prose without opening the ledger.
- Averaging low-confidence, open or deployment-only iterations.
- Copying the previous iteration plan without re-ranking.
