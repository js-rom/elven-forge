# Step 17 — Cycle Close

## Inputs
- `state.yaml` for the domain.
- Approved and persisted artifacts of the iteration.
- `Iteration Plan` for the scope contract (`S1` and `D1`).
- `Iteration Verification` and `Deployment Backlog` evidence.

## Output contract
- Confirm that every approved artifact is persisted directly under `openspec/artifacts/{domain}/...`.
- List the files updated in this cycle.
- Confirm that the iteration's deployment task (`D1`) is `done` or approved `n/a` in the `Deployment Backlog`, and that the `Iteration Verification` is `READY`.
- Do NOT create, move or archive `openspec/iterations/` folders.
- Do NOT run delta-merge operations.
- Do NOT create new artifacts and do NOT set `status: completed`: the Construction phase is not closed.
- Treat this as an automatic step, not a user-driven action, but still request `OK 17`.

## Preconditions
- `OK 16` approved.
- No pending persistence for artifacts approved in this cycle.
- `Iteration Verification` exists and is `READY`; deployment task evidence recorded.

## Rubric
- The reported file list matches the artifacts touched in the cycle.
- The domain state still has `status: in_progress` and the phase remains construction.
- No iteration folder was created.
- The deployment task is closed or explicitly deferred with approval.

## Evidence required
- File list grouped by discipline.
- State snapshot: phase, iteration, `status: in_progress`.
- Deployment task status snapshot.
- `OK 17` request.

## Anti-patterns
- Archiving or merging deltas in master-only mode.
- Treating cycle close as phase close or starting the next cycle before step 18.
- Closing the cycle with a deployment task left `in_progress` or a `NOT READY` verification.
