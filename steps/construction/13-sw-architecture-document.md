# Step 13 — SW Architecture Document (delta)

## Inputs
- Skill `software-architecture-document`.
- Existing master `SW Architecture Document`, `Design Decisions`, `Process Views`, `Architectural Analysis`, `Technical Memo`, `Logical View`, `Data Model`, `JPA Mapping`.
- Approved decisions from previous steps and previous iterations.

## Output contract
- `SW Architecture Document`: update current-state 4+1 views with drivers, quality scenarios, risks, validation and traceability for the delta. It links decisions, process flows and deltas; it never accumulates per-iteration sections.
- `Design Decisions`: single registry of `D##` with iteration, status, supersession and mapping to `AD-##`; ids are never renumbered.
- `Process Views`: one file per runtime flow, owning its PlantUML diagram; linked from 4.4. Update or add a view only when the delta changes a runtime flow.
- `Architecture Delta`: append the construction iteration's delta (`C#`: scope, decisions, overview, 4+1 delta, style, MVC, packages, quality, risks, validation, traceability); never rewrite a previous delta.
- `Technical Memo`: one file per significant decision or issue, using the memo template.
- Refine `Supplementary Specification` when the analysis changes a quality requirement.

## Preconditions
- `OK 12` approved.
- Decisions and diagrams needed by the views are already approved; master architecture artifacts read before editing.

## Rubric
- Every architecturally significant decision in the iteration is represented in the registry and folded into the views when still valid.
- Quality scenarios have stimulus, response and measure.
- Traceability from drivers to decisions and views is explicit.
- The current-state views describe the current iteration, not a past one.
- If the architecture baseline is unchanged, the delta states `no architectural delta` explicitly.

## Evidence required
- Section map of the document.
- List of decisions added or revised.
- Architecture Delta path for `C#`.
- `OK 13` request.

## Anti-patterns
- Rewriting diagrams instead of referencing them.
- A document without rejected alternatives or consequences.
- Closing the step with open decisions not recorded as risks.
- Appending a `## <n>. E##` or `C##` section to the current-state document instead of a delta.
- Embedding the `D##` registry or a process diagram in the current-state document.
