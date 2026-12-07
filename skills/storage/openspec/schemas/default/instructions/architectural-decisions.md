# Architectural Decisions Instructions

## Purpose

Own the single registry of architectural decisions (`AD-##`), variation points (`VP-##`) and
evolution points (`EP-##`). Downstream artifacts consume the ids by reference, so ids are stable
and never renumbered.

## Required Inputs
- `Architectural Analysis` (current drivers) and `Architectural Analysis History` (per-iteration evidence).
- Technical memos and the SW Architecture Document for references.

## Artifact Boundaries (MUST)

| Owns | MUST NOT contain |
| :--- | :--- |
| Decision, rationale, trade-offs, rejected alternatives | Drivers or quality measures |
| Stable ids, iteration, status, supersession | Iteration narratives or factor tables |
| Variation and evolution points with trigger | Memo content |

## Mandatory Workflow (Pair Programming)
1. Add one row per new decision, with the next free id.
2. State the rejected alternatives and why they were rejected.
3. Mark any decision the new one replaces as `Superseded` and fill `Superseded by`.
4. Register new variation and evolution points with their source or trigger.
5. Ask/record navigator feedback before closing the step.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST use `AD-<n>` zero-padded to three digits, `VP-<n>` and `EP-<n>` likewise.
- MUST keep the table ordered by numeric id and never renumber.
- MUST fill `Iteration`, `Status` (`Active | Superseded | Retired`) and `Superseded by` (`-` when active).
- MUST record supersession in both directions: status on the old row and a lineage note.
- MUST NOT merge several decisions into one row.
- MUST NOT restate a decision in the analysis or the history.

## Output Contract (MUST)
- `Revision History`, `Decisions`, `Decision Lineage`, `Variation Points`, `Evolution Points`,
  `Validation Checklist`.
- Every id cited by the analysis, the SWAD, a memo or a test plan must remain resolvable.

## Validation Checklist (MUST run before finish)
1. Is every decision testable as a statement of intent (not a task)?
2. Does every row have rationale, trade-offs and rejected alternatives?
3. Are ids unique, ordered and never reused?
4. Does every supersession point to an existing id?
5. Are variation and evolution points traceable to a source or trigger?
