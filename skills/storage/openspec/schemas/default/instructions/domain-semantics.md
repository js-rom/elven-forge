# Domain Semantics Instructions

## Purpose

Capture the **meaning** of the active domain: identity, lifecycle, state and business behavior in
plain language, per sub-domain. This artifact answers "what does this concept mean and how does it
evolve", not "which classes exist" and not "which constraint must hold".

## Required Inputs
- Domain Model (structure of the current iteration).
- Domain Invariants (to cite ids instead of restating constraints).
- Glossary, Domain Rules, use cases and Operation Contracts.

## Artifact Boundaries (MUST)

| Owns | MUST NOT contain |
| :--- | :--- |
| Meaning of concepts, identity, lifecycle, state transitions in business language | Class lists, attributes, associations or multiplicities |
| Business behavior that is not a testable constraint (why, who, when) | Invariants restated as prose |
| Links to `I##` where a formal constraint exists | Use case step sequences |

One statement has exactly one owner. If the statement is a constraint, it belongs to the Domain
Invariants and is cited here as `I##`.

## Mandatory Workflow (Pair Programming)
The agent MUST execute this flow and MUST NOT reorder or skip steps unless the user explicitly requests it:

1. List the sub-domain areas touched by the iteration scope.
2. For each area, state what the concept means and how it changes over time.
3. Cite the invariant ids that constrain it; do not restate them.
4. Ask/record navigator feedback before moving to the next area.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST write in the stakeholders' business language.
- MUST keep one section per area, with a stable heading (`## <Area> Semantics`).
- MUST cite invariant ids (`I##`) for every formal constraint.
- MUST link concepts to the Domain Model (they must exist there).
- MUST record terminology changes and propose Glossary updates.
- MUST NOT restate class structure or association multiplicities.
- MUST NOT restate a use case flow; behavior belongs to the use case and its Operation Contracts.
- MUST NOT introduce concepts absent from the Domain Model.

## Output Contract (MUST)
The produced artifact MUST:
- Contain a `Related Invariants` table mapping each section to existing ids.
- Contain a `Revision History` with one row per change.
- Contain a `Validation Checklist` with every item checked.
- Reference the Domain Model and Domain Invariants artifacts in the header.

## Validation Checklist (MUST run before finish)
1. Does every section describe meaning or behavior instead of structure?
2. Is every formal constraint cited as `I##` and not restated?
3. Does every cited id exist in the Domain Invariants?
4. Does every named concept exist in the Domain Model?
5. Is use case behavior left to the use case and its Operation Contracts?
6. Does the Vocabulary match the Glossary, with new terms proposed?
