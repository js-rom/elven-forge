# Step 19 — Phase Close & Handoff

## Inputs
- `state.yaml` with `status: in_progress`.
- Requirements coverage report, `Requirements Ranking`, `Construction Iterations History`.
- `Release Plan`, `Deployment Plan`, `Data Migration Plan`, `Deployment View`, `Environment Setup` and `Deployment Backlog` readiness summary.
- Handoff contract `.agents/contracts/handoff-construction-transition.md`.
- Explicit user decision to end the Construction phase.

## Output contract
- Close the phase only when the requirements coverage target is achieved, the construction queue is complete (no pending fully dressed UC scheduled for this phase), the release/deployment artifacts are ready for Transition, and the user explicitly approves.
- Set `status: completed` and update `date`.
- If coverage is below target, do NOT close: loop to step 1 for a new iteration.
- Confirm the persisted artifacts and the deployment backlog state; list residual deployment tasks explicitly as input for Transition.
- Closing one cycle never closes the phase; closing the phase never starts Transition implicitly.
- Point the user to `.agents/contracts/handoff-construction-transition.md`; Transition starts from the release baseline, not from a blank phase.
- Do NOT create, move or archive `openspec/iterations/` folders and do NOT run delta merges.

## Preconditions
- `OK 18` approved.
- Coverage target met; `Release Plan` and `Deployment Plan` ready for Transition; any remaining deployment task is explicitly recorded as Transition input or approved debt.
- Explicit approval to end the Construction phase is recorded.

## Rubric
- The coverage report is generated from the ranking and iteration evidence.
- The approval to end the phase is explicit, not inferred from a cycle close.
- The state reflects the closure and the handoff is referenced.
- Residual deployment tasks are listed rather than hidden.

## Evidence required
- Coverage numbers.
- Readiness summary of Release Plan, Deployment Plan, Data Migration Plan, Deployment View, Environment Setup and Deployment Backlog.
- Explicit approval statement.
- Handoff reference and journal record.
- State update (`status: completed`).

## Anti-patterns
- Closing the phase with pending requirements, unverified deployability or hidden residual deployment tasks.
- Starting Transition without an explicit phase decision.
- Treating 100% coverage as automatic approval.
- Archiving or merging deltas in master-only mode.
