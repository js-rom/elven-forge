# Step 7 — Architectural Analysis

## Inputs
- `Vision and Business Case`, `Use Case Model`, `Supplementary Specification`.
- Existing `Architectural Analysis` and `Technical Memo` artifacts.
- Skill `architectural-analysis`, schema instruction and templates for analysis and memos.

## Output contract
- `Architectural Analysis`: current drivers with measures, priorities, over/under-engineering risks and open issues. It links the decision registry and the iteration history and never stores per-iteration blocks.
- `Architectural Decisions`: single registry of `AD-##`, `VP-##` and `EP-##` with iteration, status and supersession; ids are never renumbered.
- `Architectural Analysis History`: append the iteration's full block (FURPS+ factor tables, priorities, risks, memo set, watch list, summary); never rewrite a previous block.
- `Technical Memo`: one file per significant decision or issue, using the memo template. Do not embed memos inside the analysis document.
- Refine `Supplementary Specification` when the analysis changes a quality requirement.

## Preconditions
- Requirements from the iteration approved (`OK 4`; step 5/6 resolved or skipped).
- Architectural drivers identified from the scope.

## Rubric
- Every prioritized factor has scenario, response and measure.
- Every decision states the alternatives considered and why they were rejected.
- Variation and evolution points are explicit, not implied.
- Every driver has a stable `Drv-##` id and at least one `AD-##` reference.

## Evidence required
- Driver table summary and top drivers.
- List of technical memos created or updated.
- List of decisions, variation points and evolution points added or superseded.
- `OK 7` request.

## Anti-patterns
- Writing decisions without alternatives.
- Duplicating memo content in the analysis document.
- Prioritizing every factor as critical.
- Appending a per-iteration block to the master instead of the history.
- Reusing an iteration-local factor id (`F1`, `S1`, `R1`) as a global identifier.
- Renumbering or reusing an `AD-##`, `VP-##` or `EP-##`.
