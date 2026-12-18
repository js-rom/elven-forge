# Iteration Plan Purpose

The Unified Process is use case driven. Work is organized around completing use cases, but the practical unit of iteration planning is often a **use case scenario** rather than the full use case. When a complete use case is too large or risky for a single iteration, the iteration should select one or more scenarios or slices of that use case, together with any supporting features needed to deliver a meaningful increment.

## Instructions for the Agent

- Produce one Iteration Plan artifact per elaboration or construction iteration.
- Persist the approved artifact under `08 Project Management/{{#}} {Iteration} Plan.md`.
- In that file name, `{{#}}` is the zero-padded numeric part of `{Iteration}` (`E1 -> 01`, `E11 -> 11`).

### 1. Time Box

- Treat each iteration as a **2-week time box** unless the user states otherwise.
- Record the iteration dates and goal clearly.

### 2. Team Capacity

- Ask for the available hours of each team member during the 2-week period.
- Sum the hours and use that total as the planning capacity.

### 3. Planning Unit

- Prefer planning around a **use case scenario** or a thin vertical slice.
- A full use case may be selected only when it is realistically deliverable within the iteration.
- Features not tied to a single use case may also be selected when they are necessary for architecture, infrastructure, or cross-cutting concerns.
- In construction, the iteration plans one fully dressed use case (`S1`) plus one mandatory deployment/environment task (`D1`, a `D-xx` row of the `Deployment Backlog`); the deployment task may be `N/A` only with an explicit approved rationale.
- Construction `History Tracking` uses the same delivery types plus `deployment`; deployment tasks never count for the average of days per use case.

### 4. Scope Clarification

- Describe each selected use case, scenario, or feature in enough detail to support planning.
- Record resolved questions and outstanding questions.
- State the expected result for the selected scope.

### 5. History Tracking

- Add a `History Tracking` table for every selected scope item.
- Record the UC identifier when the item maps to a use case; use an empty value for pure support work.
- Classify each item as `full`, `slice`, `refactor`, `support`, or `retired`.
- Set `Counts for average` to `Yes` only for delivered `full` or `slice` use cases.
- This table is the authoritative scope input for the elaboration history ledger.

### 6. Historical Calibration

- Load `Elaboration Iterations History` and `Elaboration Iterations Ledger` in elaboration, or `Construction Iterations History` and `Construction Iterations Ledger` in construction.
- Use only high-confidence iterations and `full` or `slice` UCs.
- Record the sample size and confidence.
- Use the median effective days per UC as the primary reference, the weighted average as a secondary reference, and the min-max range as the uncertainty band.
- Apply the baseline only to comparable UCs; estimate refactors and support work separately.
- Reconcile the task-based estimate with the historical estimate. If the deviation exceeds 30% of the historical range, document the reason or adjust the estimate.
- If no valid sample exists, state `no historical baseline` and continue with normal estimation.

### 7. Task Breakdown

- Brainstorm a set of more detailed tasks with rough estimates.
- Include tasks across the relevant areas, such as UI, database, domain logic, testing, deployment, and external system integration.
- Keep the breakdown concrete enough to support a capacity decision, but do not over-engineer the estimates.

### 8. Running Total and Cut Line

- Sum all task estimates into a running total.
- Continue selecting and estimating work until the iteration is full enough to meet the goal without exceeding realistic team capacity.
- Make the cut line explicit so it is clear what work should be deferred first if estimates increase.

### 9. Risks and Dependencies

- Capture the main risks and dependencies that could threaten the iteration outcome.
- Note the mitigation or follow-up action for each one.