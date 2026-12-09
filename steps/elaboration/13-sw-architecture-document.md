# Step 13 — SW Architecture Document

## Inputs
- Skill `software-architecture-document`.
- `Architectural Analysis`, `Technical Memo`, `Logical View`, `Data Model`, `JPA Mapping`.
- Approved decisions from previous steps.

## Output contract
- `SW Architecture Document`: current-state 4+1 views with drivers, quality scenarios, risks, validation and traceability. It links decisions, process flows and deltas; it never accumulates per-iteration sections.
- `Design Decisions`: single registry of `D##` with iteration, status, supersession and mapping to `AD-##`; ids are never renumbered.
- `Process Views`: one file per runtime flow, owning its PlantUML diagram; linked from 4.4.
- `Architecture Delta`: append the iteration's delta (scope, decisions, overview, 4+1 delta, style, MVC, packages, quality, risks, validation, traceability); never rewrite a previous delta.
- `Technical Memo`: one file per significant decision or issue, using the memo template. Do not embed memos inside the analysis document.
- Refine `Supplementary Specification` when the analysis changes a quality requirement.

## Preconditions
- `OK 12` approved.
- Decisions and diagrams needed by the views are already approved.

## Rubric
- Every architecturally significant decision in the iteration is represented in the registry and folded into the views when still valid.
- Quality scenarios have stimulus, response and measure.
- Traceability from drivers to decisions and views is explicit.
- The current-state views describe the current iteration, not a past one.

## Evidence required
- Section map of the document.
- List of decisions added or revised.
- `OK 13` request.

## Anti-patterns
- Rewriting diagrams instead of referencing them.
- A document without rejected alternatives or consequences.
- Closing the step with open decisions not recorded as risks.
- Appending a `## <n>. E##` section to the current-state document instead of a delta.
- Embedding the `D##` registry or a process diagram in the current-state document.
