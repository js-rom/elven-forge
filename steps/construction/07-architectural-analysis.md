# Step 7 — Architectural Analysis (delta)

## Inputs
- `Vision and Business Case`, `Use Case Model`, `Supplementary Specification`.
- Existing master `Architectural Analysis`, `Architectural Decisions`, `Architectural Analysis History` and `Technical Memo` artifacts from elaboration and previous iterations.
- Scope delta (`S1`) and decisions already recorded in the architecture baseline.
- Skill `architectural-analysis`, schema instruction and templates for analysis and memos.

## Output contract
- `Architectural Analysis`: update current drivers with measures, priorities, over/under-engineering risks and open issues for the iteration; never store per-iteration blocks in the master.
- `Architectural Decisions`: single registry of `AD-##`, `VP-##` and `EP-##` with iteration, status and supersession; ids are never renumbered.
- `Architectural Analysis History`: append the construction iteration's full block (`C#`, FURPS+ factor tables, priorities, risks, memo set, watch list, summary); never rewrite a previous block.
- `Technical Memo`: one file per significant decision or issue, using the memo template. Do not embed memos inside the analysis document.
- Refine `Supplementary Specification` when the analysis changes a quality requirement.
- Construction operates on the elaborated architecture baseline: significant changes to it are recorded as decisions/technical memos and made explicit at the gate; never redesign silently.

## Preconditions
- Requirements for the iteration approved (`OK 4`; step 5/6 resolved or skipped).
- Architectural drivers identified from the scope delta; existing master artifacts read.

## Rubric
- Every prioritized factor has scenario, response and measure.
- Every decision states the alternatives considered and why they were rejected.
- Variation and evolution points are explicit, not implied.
- Every driver has a stable `Drv-##` id and at least one `AD-##` reference.
- Delta decisions are consistent with the architecture baseline or explicitly supersede it with rationale.

## Evidence required
- Driver table summary and top drivers.
- List of technical memos created or updated.
- List of decisions, variation points and evolution points added or superseded.
- Explicit note when the architecture baseline is unaffected (`no architectural delta`).
- `OK 7` request.

## Anti-patterns
- Writing decisions without alternatives.
- Duplicating memo content in the analysis document.
- Prioritizing every factor as critical.
- Appending a per-iteration block to the master instead of the history.
- Reusing an iteration-local factor id (`F1`, `S1`, `R1`) as a global identifier.
- Renumbering or reusing an `AD-##`, `VP-##` or `EP-##`.
- Redesigning the architectural baseline without an explicit decision.
