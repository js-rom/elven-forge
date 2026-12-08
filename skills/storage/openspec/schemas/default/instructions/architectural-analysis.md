# Architectural Analysis Instructions

## Purpose

Maintain the **current state** of the architecture: the drivers that shape it, their measurable
quality scenarios, their priority, the over/under-engineering risks and the open issues. This
artifact is the entry point for architecture work; it does not store history or decision rationale.

## Required Inputs
- Vision and Business Case, Use Case Model, Supplementary Specification, Domain Model and Invariants.
- `Architectural Decisions` (registry) and `Architectural Analysis History`.
- Technical memos of the iteration.

## Artifact Boundaries (MUST)

| Artifact | Owns | Does NOT contain |
| :--- | :--- | :--- |
| Architectural Analysis | Current drivers with measures, priorities, over/under risks, open issues | Decision rationale, per-iteration factor tables, memos |
| Architectural Decisions | `AD-##`, `VP-##`, `EP-##` with status and supersession | Drivers, iteration narratives |
| Architectural Analysis History | One file per iteration under `History/` (FURPS+ tables, priorities, risks, memos, watch list) | Current state, decision registry |

One statement has exactly one owner. A driver appears once, with a stable `Drv-##` id; a decision
appears once, in the registry; an iteration's factor table appears once, in the history.

## Mandatory Workflow (Pair Programming)
The agent MUST execute this flow and MUST NOT reorder or skip steps unless the user explicitly requests it:

1. Identify the architectural drivers of the iteration scope.
2. Create `History/<Iteration> Architectural Analysis.md` with the iteration's full block (factor tables, priorities, risks, memos, watch list, summary).
3. Fold the still-relevant drivers into the curated `Architecture Drivers` table, with measure, `Since` and `AD refs`.
4. Register new or superseded decisions, variation points and evolution points in `Architectural Decisions.md`.
5. Update priorities, risks, open issues and the `Iteration Index` (with the link to the new history file) in the master.
6. Ask/record navigator feedback before closing the step.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST give every driver a stable id `Drv-<n>` and keep ids unique and never reused.
- MUST give every driver a measurable scenario (number, threshold or observable outcome).
- MUST keep `Since` as the iteration that introduced the driver and `Status` in `Active | Retired`.
- MUST reference at least one `AD-##` per driver and keep those ids resolvable in the registry.
- MUST append the iteration block to the history; MUST NOT create per-iteration sections in the master.
- MUST create the history file for the current iteration; MUST NOT edit a previous iteration's file.
- MUST NOT restate decision rationale in the master; link the `AD-##`.
- MUST NOT reuse an iteration-local factor id (`F1`, `S1`, `R1`) as a global identifier.

## Output Contract (MUST)
The produced artifact MUST:
- Contain `Revision History`, `References`, `Scope and Objectives`, `Architecture Drivers`,
  `Prioritized Drivers`, `Over-Engineering / Under-Engineering Risks`, `Unresolved Issues`,
  `Iteration Index` and `Validation Checklist`.
- Link `Architectural Decisions.md` and `Architectural Analysis History.md`.
- Keep the iteration index in sync with the history files.

## Validation Checklist (MUST run before finish)
1. Does every driver have a measure, a `Since`, a `Status` and at least one `AD` reference?
2. Are driver ids unique and never reused?
3. Is the current iteration's block present in the history and absent from the master?
4. Are priorities and risks expressed in terms of `Drv-##`?
5. Does every open issue name a target and a reference?
6. Is no decision restated here?
