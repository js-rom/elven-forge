# Architectural Analysis History Instructions

## Purpose

Keep the evidence of each architectural analysis in **one file per iteration** under
`History/`. Each file contains the full FURPS+ factor tables, prioritized factors, over/under
check, technical memo set, watch list and summary of that iteration. It is not the current state.

## Required Inputs
- The iteration scope and its requirements artifacts.
- The current drivers in `Architectural Analysis.md`, to avoid repeating a factor already covered.
- `Architectural Decisions` for the ids created by the iteration.

## Artifact Boundaries (MUST)

| Owns | MUST NOT contain |
| :--- | :--- |
| One iteration block: factor tables, priorities, risks, memos, watch list, summary | Current curated drivers or priorities |
| The evidence behind each decision | Decision rationale duplicated from the registry |
| The iteration's own revision history | Edits to another iteration's file |

One statement has exactly one owner. A driver belongs to the master, a decision to the registry,
an iteration's factor table to that iteration's file.

## Path and Naming (MUST)
- The schema resolves `02 Requirements/Architectural Analysis/History/{Iteration} Architectural Analysis.md`; do not invent a different name.
- The file title MUST be `# <Iteration> Architectural Analysis (<scope>)`.
- The iteration in the file name MUST match the iteration in the title.

## Mandatory Workflow (Pair Programming)
1. Create the new iteration file; never edit a previous iteration's file.
2. Fill the FURPS+ categories relevant to the scope; one row per factor with measure, priority and risk.
3. Write the over/under-engineering check for that iteration.
4. List the technical memos created or updated.
5. Close with the watch list and the summary.
6. Add the row to the master's `Iteration Index`, linking this file.
7. Ask/record navigator feedback before closing the step.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST create one file per iteration; MUST NOT keep a cumulative history file.
- MUST keep subsections at `##` with stable names and no numeric prefixes (`## Inputs`, not `## 10.2 Inputs`).
- MUST keep factor ids inside the iteration only; they are iteration-local and MUST NOT be cited elsewhere.
- MUST NOT copy the driver table here or the iteration block into the master.
- MUST record a correction by appending a row to this file's revision history, without rewriting past text.

## Output Contract (MUST)
- `Revision History` with one row per change to this file.
- Subsections: `Scope and Objectives`, `Inputs`, `FURPS+ Factor Tables`, `Prioritized Architectural Factors`,
  `Over/Under Engineering Check`, `Technical Memo Set`, `Unresolved Issues / Watch List`, `Summary`.
- Links to the analysis, the decision registry and the iteration index.

## Validation Checklist (MUST run before finish)
1. Is the file named after its iteration and does the title match?
2. Does the file contain exactly one iteration analysis?
3. Does every factor row have a measure, a priority and a risk?
4. Is the over/under-engineering check present?
5. Are the technical memos listed?
6. Did the master's `Iteration Index` get the new row and the correct link?
