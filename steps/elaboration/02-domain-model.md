# Step 2 — Domain Model

## Inputs
- `Iteration Plan` (scope and selected use cases).
- `Use Case Model` and the brief or fully dressed use case for each selected use case.
- `Glossary`, `Supplementary Specification` and the existing master `Domain Model`.
- Active schema instruction and template for the domain model.

## Output contract
- Update the master `Domain Model` with the iteration delta; never a new file per iteration.
- General model diagram in PlantUML with concepts, attributes, associations and multiplicities.
- Structure only: the Domain Model never restates semantics or invariants; it links both artifacts and
  carries a `Trace to Use Cases` matrix (use case, concepts, invariant ids, semantics section).
- Update `Domain Semantics` with the meaning and lifecycle of the concepts touched by the delta.
- Update `Domain Invariants` with stable ids (I..), ascending order, scope, source (`RULE##` or
  `Decision E##`) and verification level; never renumber or reuse ids.
- Sub-domain diagrams only when they add clarity; workflow trace when the model changes lifecycle.
- No software classes, no JPA annotations, no persistence choices.

## Preconditions
- `OK 1` approved.
- Domain Model, Domain Semantics and Domain Invariants from previous iterations read before editing.

## Rubric
- Every concept in scope has attributes, associations and multiplicity.
- Every invariant is testable, has a stable id and declares scope, source and verification level.
- Semantics explains meaning and lifecycle; invariants hold the constraints; neither repeats the other.
- Vocabulary matches the Glossary; new terms are proposed for it.

## Evidence required
- Draft in chat.
- List of added/changed concepts, invariant ids and semantics sections.
- Proposed Glossary updates.
- `OK 2` request.

## Anti-patterns
- Including controllers, repositories, entities or table names.
- Renaming domain concepts without updating the Glossary.
- Restating invariants or semantics inside the Domain Model.
- Renumbering or reusing an invariant id.
- Creating an iteration-specific domain model file.
