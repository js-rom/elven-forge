# Domain Invariants Instructions

## Purpose

Own the **testable constraints** of the active domain. Each invariant is one verifiable statement
with a stable id that Operation Contracts, the Design Model, the test plans and the acceptance
plans consume by reference.

## Required Inputs
- Domain Model (concepts the constraints refer to).
- Domain Rules (`RULE##`) and the iteration decisions (`Decision E##`).
- Use cases, Operation Contracts and previous Domain Invariants.

## Artifact Boundaries (MUST)

| Owns | MUST NOT contain |
| :--- | :--- |
| Testable constraints, one statement per row | Use case flow or step sequences |
| Stable ids (`I##`), scope, source, verification level, status | Class structure, attributes, associations |
| Retired and unassigned id documentation | Technology, schema, API or UI choices |

One statement has exactly one owner. Behavior belongs to the Domain Semantics or the use case; this
artifact only states what must always be true.

## Mandatory Workflow (Pair Programming)
The agent MUST execute this flow and MUST NOT reorder or skip steps unless the user explicitly requests it:

1. Identify the constraints introduced or changed by the iteration scope.
2. Express each one as a single verifiable statement.
3. Assign the next free id, the scope, the source and the verification level.
4. Ask/record navigator feedback before closing the table.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST assign each invariant a unique, stable id `I<n>`; ids are never reused and never renumbered.
- MUST keep ids in ascending order in the table.
- MUST fill `Scope` with the affected use case ids.
- MUST fill `Source` with `RULE##` from `domain-rules.md` or `Decision E##` for a product decision.
- MUST fill `Verification` with one of `unit`, `integration`, `acceptance`, `static`, `audit`.
- MUST fill `Status` with `Active` or `Retired`.
- MUST document retired and unassigned ids in the last section instead of deleting or reusing them.
- MUST NOT restate a use case flow, an interface detail or a persistence choice.
- MUST NOT merge several constraints into one row.

## Output Contract (MUST)
The produced artifact MUST:
- Contain the `Invariants` table with the six mandatory columns.
- Contain the `Retired or Unassigned Identifiers` section, even when empty.
- Contain a `Revision History` and a `Validation Checklist`.
- Keep every id cited by other artifacts resolvable.

## Validation Checklist (MUST run before finish)
1. Is every row a single verifiable constraint?
2. Are ids unique, ascending and never reused?
3. Does every `RULE##` cited exist in `domain-rules.md`?
4. Does every `Decision E##` cited exist in an iteration artifact or technical memo?
5. Is every row free of use case flow and implementation detail?
6. Are retired or skipped ids documented instead of removed?
