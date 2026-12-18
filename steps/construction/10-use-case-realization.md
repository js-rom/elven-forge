# Step 10 — Use Case Realization

## Inputs
- `Domain-to-Design Transition Map` from 9A.
- `Design Sequence Diagram` and `Logical View Class Diagram` delta from 9B.
- `System Sequence Diagrams`, `Operation Contracts`, `Supplementary Specification`, `Glossary`.
- Existing `Use Case Realization` documents when the UC was previously sliced; skill `design-principles`.

## Output contract
- One `Use Case Realization` per use case in scope (`UC{{#}}`), with:
  - scenario mapping table: UC step -> SSD -> Operation Contract -> design reference from 9A/9B;
  - references to the design diagrams and transition map, never recreated;
  - postcondition satisfaction checklist, cross-referenced with the 9A matrix;
  - alignment with Supplementary Specification and Glossary;
  - design rationale already produced in 9B.
- If a UCR already exists from a slice, revise it in master-only mode preserving its contract ids and adding the full traceability.
- Diagram export is mandatory before assembling: run `export-plantuml-svg.ps1`.
- Every diagram reference is an embedded image `![](relative-path-to-out-svg)`; the "Inputs and References" lists keep plain text links to `.plantuml` sources.

## Preconditions
- `OK 9B` approved.
- SVGs for every referenced diagram exist under `out/`.

## Rubric
- No new classes, responsibilities, packages or interactions.
- Every diagram link resolves to an existing exported SVG.
- Every in-scope postcondition appears in the checklist.
- Prior UCR identifiers and approved references are preserved.

## Evidence required
- Export command output; missing SVGs = 0.
- Scenario mapping table per use case.
- `OK 10` request.

## Anti-patterns
- Recreating or editing diagrams in this step.
- Adding design elements that were not approved in 9A/9B.
- Linking `.plantuml` sources where an embedded SVG is required.
- Dropping prior contract references when completing a sliced UCR.
