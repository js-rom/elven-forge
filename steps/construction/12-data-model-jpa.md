# Step 12 — Data Model + JPA Mapping (delta)

## Inputs
- `Domain Model` delta, `System Sequence Diagrams`, `Operation Contracts`.
- Reviewed `Logical View` and `Use Case Realization` from steps 8-11.
- `Supplementary Specification`, `Glossary`, existing master data model and JPA mapping from elaboration and previous iterations.
- Skills `data-model`, `jpa-mapping`; PlantUML template and JPA mapping template.

## Output contract
- Physical data model in PlantUML, framework-agnostic: entities, keys, relationships, constraints, indexes, updated as a delta for the selected UC.
- `JPA Mapping`: entity boundaries, ownership, identifiers, inheritance, fetch/loading strategy, concurrency, migration notes and persistence trade-offs.
- Both artifacts in master-only mode: apply the iteration delta to the same files; never create per-iteration copies.
- Existing entities, constraints and indexes are preserved; changes are traced to the delta.
- If the iteration has no data scope (or the domain has no persistence), record `skipped: no data scope` with the tailoring rationale and still request the gate.

## Preconditions
- `OK 11` approved and no use case marked `NO`.
- Persisted artifacts refined in 11 reloaded before drafting.
- Existing data model and JPA mapping read before editing.

## Rubric
- Every persistence touchpoint of the scenario slice is covered.
- Constraints and indexes are justified by a query or invariant.
- No framework annotation appears in the domain model artifact.
- Migration notes identify whether a schema change affects the Deployment or Data Migration Plan.

## Evidence required
- Data model and mapping paths.
- Constraint/index list tied to invariants.
- Skip rationale when not applicable.
- `OK 12` request.

## Anti-patterns
- Mixing JPA annotations into the domain model.
- Creating per-iteration copies of the data model.
- Skipping the step silently.
- Breaking existing schema contracts without a migration note.
