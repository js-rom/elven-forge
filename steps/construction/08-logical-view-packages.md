# Step 8 — Logical View (packages delta)

## Inputs
- `Iteration Plan`, `Domain Model` delta, `Architectural Analysis`, `Supplementary Specification`, `Glossary`.
- Existing master Logical View package diagrams, package catalog and dependency rules.
- Skill `packages-logical-view` and the existing master logical view.

## Output contract
- Package catalog delta for the iteration scope: name, responsibility, inbound and outbound dependency rules, and the scenarios expected to touch it.
- UML package diagrams per package, subsystem or layer touched by the delta, in PlantUML, at package level only.
- Explicit package-to-scenario traceability list consumable by step 9A.
- Layer and dependency-direction rules stated and enforced; unchanged packages are referenced, not redrawn.
- If a new package, subsystem or layer is needed, justify the delta against the architecture baseline.

## Preconditions
- `OK 7` approved.
- Scope scenarios are known and the existing package catalog is loaded.
- If a scenario cannot be placed cleanly, resolve it here before 9A.

## Rubric
- No cycles; dependency direction matches the declared layers.
- Every scenario in scope is placed in at least one package.
- No class-level, method-level or sequence detail.
- Existing package names remain stable; additions are justified.

## Evidence required
- Package catalog delta and traceability list.
- Diagram list with paths (or `no package delta` when unchanged).
- `OK 8` request.

## Anti-patterns
- Designing classes or methods in this step.
- One package per class.
- Redrawing or renaming untouched packages.
- Leaving a scenario without a package assignment.
