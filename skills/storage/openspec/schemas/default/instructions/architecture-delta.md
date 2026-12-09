# Architecture Delta Instructions

## Purpose

Keep the evidence of each iteration's architecture work in **one file per iteration** under
`Deltas/`: scope, decisions, overview, 4+1 delta, style, MVC, packages, quality, risks, validation
and traceability. It is not the current state; it is what changed and why.

## Required Inputs
- The iteration's scope and approved decisions.
- The current SW Architecture Document, to fold only what is still valid.
- The technical memos and package diagrams of the iteration.

## Artifact Boundaries (MUST)

| Owns | MUST NOT contain |
| :--- | :--- |
| One iteration's architecture delta | The current state of the views |
| Evidence behind each decision | The decision registry duplicated |
| Risks, validation and traceability of that iteration | Edits to a previous iteration's file |

## Path and Naming (MUST)
- The schema resolves `03 Design/Architecture/Deltas/{Iteration} Architecture Delta.md`; do not invent a different name.
- Title: `# <Iteration> Architecture Delta (<scope>)`.
- The iteration in the file name must match the title.

## Mandatory Workflow (Pair Programming)
1. Create the new iteration file; never edit a previous one.
2. Record the scope and the drivers.
3. Reference the `D##` created or superseded; do not repeat their rationale.
4. Describe the delta of the 4+1 views and the package rules.
5. Close with quality scenarios, risks, validation and traceability.
6. Fold the still-valid content into the current architecture document.
7. Ask/record navigator feedback before closing the step.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST create one file per iteration; MUST NOT keep a cumulative delta section in the document.
- MUST keep subsections at `##` with no numeric prefixes.
- MUST link diagrams that already exist instead of embedding a second copy.
- MUST reference `D##`, `AD-##` and `I##` by id.
- MUST NOT modify a past delta; a correction appends a row to its revision history.

## Output Contract (MUST)
- `Revision History` plus the sections `Scope and Architecture Drivers`, `Significant Decisions and Rationale`,
  `Architecture Overview`, `4+1 Views`, `Style and Pattern`, `MVC and Presentation Architecture`,
  `Package Principles`, `Quality Attributes and Scenarios`, `Risks, Trade-offs and Technical Debt`,
  `Validation and Evolution Plan`, `Traceability`.

## Validation Checklist (MUST run before finish)
1. Is the file named after its iteration and does the title match?
2. Does it contain exactly one iteration delta?
3. Are the decisions referenced by id, not restated?
4. Did the current-state document receive the still-valid content?
