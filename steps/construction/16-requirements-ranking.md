# Step 16 — Refine Requirements Ranking

## Inputs
- Current `Requirements Ranking` and `Use Case Model`.
- Iteration feedback: defects, discoveries, new features or use cases, priority changes.
- `Iteration Plan` and the acceptance/TDD/verification evidence from the iteration.
- `Deployment Backlog` and `Release Plan` when deployment findings change release priorities.

## Output contract
- Refined master `Requirements Ranking` based on risk, coverage and criticality.
- Updated coverage counts: implemented, pending, retired, refactor pending. A UC counts as implemented only with acceptance and iteration verification evidence.
- Deployment tasks do not inflate use case coverage; they remain tracked in the `Deployment Backlog`.
- Explicit rationale for every priority change; new candidates enter as brief items, not as detailed use cases.

## Preconditions
- `OK 15` approved.
- Iteration evidence available.

## Rubric
- Every change is justified by evidence from the iteration.
- Coverage counts reconcile with the Use Case Model and the Use Cases marked implemented.
- No use case is marked implemented without 14C/15 evidence.
- New candidates remain brief until they go through elaboration.

## Evidence required
- Diff summary of ranking changes.
- Coverage counts before and after.
- `OK 16` request.

## Anti-patterns
- Re-ranking by intuition without iteration evidence.
- Adding a new use case directly in fully dressed format.
- Inflating coverage without acceptance evidence.
- Marking a UC implemented while its deployment task is still pending when release readiness required it.
