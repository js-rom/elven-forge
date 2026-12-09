# SW Architecture Document Instructions

## Purpose

Document the **current state** of the architecture through the 4+1 views, with quality scenarios,
risks, validation and traceability. It is a living document: each iteration folds what is still
true into the views and appends the rest as a delta.

## Required Inputs
- Architectural Analysis (drivers `Drv-##`, `AD-##`, `EP-##`).
- Design Decisions, Process Views and the iteration's Architecture Delta.
- Domain Model, Logical View package diagrams, Data Model and JPA Mapping.
- Use Case Realizations, DSDs and Operation Contracts.

## Artifact Boundaries (MUST)

| Artifact | Owns | Does NOT contain |
| :--- | :--- | :--- |
| SW Architecture Document | Current 4+1 views, quality scenarios, risks, validation, traceability | Decision registry, process diagrams, per-iteration deltas |
| Design Decisions | `D##` registry with iteration, status and `AD-##` mapping | Views, diagrams, iteration narratives |
| Process Views | One flow per file with its PlantUML diagram | Decisions or current-state summaries |
| Architecture Delta | One file per iteration with scope, deltas, risks and traceability | Current state (it is evidence) |

## Mandatory Workflow (Pair Programming)
1. Fold the still-valid parts of the iteration into the 4+1 views and the drivers.
2. Create `Deltas/<Iteration> Architecture Delta.md` with the iteration's evidence.
3. Register new or superseded `D##` in `Design Decisions.md`, with the `AD-##` it implements.
4. Move any new process flow to `Process Views/` and link it from 4.4.
5. Update the `Sources` table and the traceability matrix.
6. Ask/record navigator feedback before closing the step.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST keep the current state in the views; MUST NOT append `## <n>. E##` sections.
- MUST link diagrams that already live in `Logical View/` or `Process Views/`; MUST NOT embed a second copy.
- MUST link the `D##` registry; MUST NOT restate decision rationale.
- MUST keep `Sources` compact (one row per kind), not a per-iteration link dump.
- MUST preserve the historical scopes in Appendix A; new iterations do not extend it.

## Output Contract (MUST)
- Sections `Sources`, `1. Scope and Architecture Drivers` ... `11. Traceability Matrix` and `Validation Checklist`.
- At least one diagram per 4+1 view, embedded or linked.
- Traceability from drivers to decisions and views.

## Validation Checklist (MUST run before finish)
1. Do the four views describe the current iteration?
2. Is every decision only in the registry?
3. Is every process flow only in `Process Views/`?
4. Is the iteration's delta present and the previous ones untouched?
5. Does every quality scenario have stimulus, response and measure?
