# Design Decisions Instructions

## Purpose

Own the single registry of design decisions (`D##`). Each decision states what was decided, why,
what was rejected and which architecture decision (`AD-##`) it implements. Ids are consumed by test
plans, UCRs and memos, so they are never renumbered.

## Required Inputs
- Architectural Analysis and its `AD-##` registry.
- The current SW Architecture Document and the iteration delta.
- Technical memos and package diagrams.

## Artifact Boundaries (MUST)

| Owns | MUST NOT contain |
| :--- | :--- |
| Decision, rationale, consequences, rejected alternatives | 4+1 views or diagrams |
| Stable ids, iteration, status, supersession | Iteration narratives |
| Explicit mapping `AD-##` → `D##` | Memo content |

## Mandatory Workflow (Pair Programming)
1. Add one row per new decision with the next free id.
2. State the rejected alternatives and their consequences.
3. Reference the `AD-##` it implements; if none exists, say so explicitly.
4. Mark replaced decisions as `Superseded` and fill `Superseded by`.
5. Update the inverse mapping table.
6. Ask/record navigator feedback before closing the step.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST use `D<n>`; `D50b`-style suffixes only for a refinement of the same number.
- MUST keep the table ordered by numeric id and never renumber.
- MUST fill `Iteration`, `Status` (`Active | Superseded | Retired`), `Superseded by` (`-` when active) and `AD refs`.
- MUST record supersessions in both the row and the lineage table.
- MUST NOT merge several decisions into one row.
- MUST NOT restate the decision in the architecture document.

## Output Contract (MUST)
- `Revision History`, `Decisions`, `Decision Lineage`, `Architecture to Design Mapping`, `Validation Checklist`.
- Every id cited by a test plan, UCR or memo remains resolvable.

## Validation Checklist (MUST run before finish)
1. Is every decision a statement of intent with rationale and consequences?
2. Are ids unique, ordered and never reused?
3. Does every supersession point to an existing id?
4. Does every `AD-##` cited exist in the architecture registry?
