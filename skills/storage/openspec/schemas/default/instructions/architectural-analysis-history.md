# Architectural Analysis History Instructions

## Purpose

Keep the append-only evidence of the architectural analysis, one complete block per iteration:
FURPS+ factor tables, prioritized factors, over/under-engineering check, technical memo set, watch
list and summary. This is the record of what was analysed and why at that point, not the current state.

## Required Inputs
- The iteration scope and its requirements artifacts.
- The previous block, to avoid duplicating a factor already covered.
- `Architectural Decisions` for the ids created by the iteration.

## Artifact Boundaries (MUST)

| Owns | MUST NOT contain |
| :--- | :--- |
| One block per iteration with its factor tables and narrative | Current curated drivers or priorities |
| The evidence behind each decision | Decision rationale duplicated from the registry |
| Watch lists and summaries of that iteration | Edits to previous blocks |

## Mandatory Workflow (Pair Programming)
1. Append a new `## E## Architectural Analysis (<scope>)` block; never edit a previous one.
2. Fill the FURPS+ categories relevant to the scope; one row per factor with measure, priority and risk.
3. Write the over/under-engineering check for that iteration.
4. List the technical memos created or updated.
5. Close with the watch list and the summary.
6. Ask/record navigator feedback before closing the step.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST append; MUST NOT rewrite, reorder or delete a previous block.
- MUST keep the block headings stable: `Scope and Objectives`, `Inputs`, `FURPS+ Factor Tables`,
  `Prioritized Architectural Factors`, `Over/Under Engineering Check`, `Technical Memo Set`,
  `Unresolved Issues / Watch List`, `Summary`.
- MUST express factor ids inside the block only; they are iteration-local and MUST NOT be cited elsewhere.
- MUST NOT copy the current driver table here or the history block into the master.
- MUST record the date of a correction inside the same block, without changing past text.

## Output Contract (MUST)
- `Revision History` with one row per appended block.
- One `## E## Architectural Analysis` section per iteration, in chronological order.
- Links to the analysis and the decision registry.

## Validation Checklist (MUST run before finish)
1. Is the new block appended at the end and the previous blocks untouched?
2. Does every factor row have a measure, a priority and a risk?
3. Is the over/under-engineering check present?
4. Are the technical memos listed?
5. Does the watch list name the step or iteration that resolves each item?
