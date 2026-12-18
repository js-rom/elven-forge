# Step 2 — Domain Model (delta)

## Inputs
- `Iteration Plan` (scope `S1` and selected use case) and the fully dressed use case.
- Existing master `Domain Model`, `Domain Semantics` and `Domain Invariants` from elaboration and previous iterations.
- `Glossary`, `Supplementary Specification` and active schema instruction/template for the domain model.

## Output contract
- Update the master `Domain Model` with the construction iteration delta for `S1`; never create an iteration-specific file or rewrite prior concepts.
- General model diagram in PlantUML with concepts, attributes, associations and multiplicities relevant to the delta.
- Structure only: the Domain Model never restates semantics or invariants; it links both and carries a `Trace to Use Cases` matrix.
- Update `Domain Semantics` with the meaning and lifecycle of concepts touched by the delta.
- Update `Domain Invariants` with stable ids (I..), ascending order, scope, source (`RULE##` or `Decision C##`) and verification level; never renumber or reuse ids.
- Sub-domain diagrams only when they add clarity; workflow trace when the model changes lifecycle.
- No software classes, no JPA annotations, no persistence choices.

## Preconditions
- `OK 1` approved.
- Existing master domain artifacts read before editing; the iteration is a delta over the elaborated architecture baseline.

## Rubric
- Every concept in scope has attributes, associations and multiplicity.
- Every invariant is testable, has a stable id and declares scope, source and verification level.
- Semantics explains meaning and lifecycle; invariants hold the constraints; neither repeats the other.
- Vocabulary matches the Glossary; new terms are proposed for it.
- Existing concepts and ids are preserved; changes are additive or explicitly superseded.

## Evidence required
- Draft in chat.
- List of added/changed concepts, invariant ids and semantics sections.
- Proposed Glossary updates.
- `OK 2` request.

## Anti-patterns
- Including controllers, repositories, entities or table names.
- Rebuilding the domain model from scratch or renaming elaborated concepts.
- Restating invariants or semantics inside the Domain Model.
- Renumbering or reusing an invariant id.
- Creating an iteration-specific domain model file.
