# Handoff — Construction to Transition

Construction ends with `status: completed`, the planned use cases delivered and a release baseline ready for delivery. Transition executes deployment, migration, training and stabilization; it does not redesign or rebuild the constructed scope.

## What transition inherits

- `Vision and Business Case`, `Use Case Model`, `Use Case fully dressed`, `Requirements Ranking`, `Supplementary Specification`, `Glossary`.
- Delivered design and code baseline: `Logical View`, `Use Case Realization`, `Data Model` / `JPA Mapping`, `SW Architecture Document`, `Design Decisions`, `Architecture Delta`, `Technical Memo` and UI artifacts when applicable.
- Test evidence: iteration `Test Plan`, `Acceptance Test Plan`, `Iteration Verification` and quality/mutation evidence for the delivered scope.
- Release and deployment preparation: `Release Plan`, `Deployment View`, `Deployment Plan`, `Data Migration Plan`, `Deployment Backlog` (including residual tasks), `Environment Setup`, `Configuration Management Plan`, `Change Control`.
- `Construction Iterations Ledger`, `Construction Iterations History`, `Flow Audit Ledger`, `Flow Audit Report` and journal tail.

## What transition must do at start

1. Read the router, the domain state and the journal tail.
2. Read the inherited artifacts from the paths in `state.yaml`; do not copy their content.
3. Confirm the release baseline and the residual deployment tasks from the `Deployment Backlog`; any open construction debt is explicit input, not a hidden assumption.
4. Switch state to `phase: transition`, iteration `T1`, `status: in_progress`, and the transition pending steps when the transition flow exists. Keep artifact ids, statuses and `created_at_step`.
5. Execute the delivery: deployment, data migration, training and stabilization per the inherited plans, with approval and evidence per delivery step.

## Invariants

- Never create a second domain for the same project.
- Never rename or renumber use cases, contract ids, decisions or iteration identifiers.
- Never reset artifact statuses to `not_started`.
- New artifacts go to master paths, never to iteration folders.
- History goes to `journal/T1/` (and later iterations), not to `state.yaml`.
- Transition does not silently redesign the constructed architecture; a discovered defect routes back to the owning construction artifact/iteration.

## Evidence

- List of inherited artifacts with their status.
- Release readiness summary: release, deployment, migration, environment and residual deployment tasks.
- New state snapshot (`phase: transition`, `iteration: T1`) when the transition flow exists.
- Journal record for the transition.
