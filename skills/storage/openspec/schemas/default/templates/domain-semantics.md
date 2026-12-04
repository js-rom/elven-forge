# Domain Semantics

> Single owner of the **meaning** of the domain. Structure (classes, attributes, associations)
> belongs to the Domain Model; testable constraints belong to the Domain Invariants and are
> cited by id (`I##`), never restated here.

- [Domain Model](./Domain%20Model.md)
- [Domain Invariants](./Domain%20Invariants.md)

## Purpose

<One paragraph: what this artifact owns, what it refuses to own, and the ownership rule
(one statement, one owner).>

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| {{iteration}} draft | {{date}} | <What changed and why.> | <author> |

## Related Invariants

| Section | Related invariants |
| :--- | :--- |
| {{area}} Semantics | I.. |

## {{area}} Semantics

- <Concept and its meaning in business language.>
- <Lifecycle or state meaning: what changes, when, and who can change it.>
- <Where a formal constraint exists, link the id: (I##).>

## {{area-2}} Semantics

- <...>

## Validation Checklist

- [ ] Every section describes meaning or behavior; no class list, no attributes, no associations
- [ ] No invariant is restated: each formal constraint is cited as `I##`
- [ ] No use case step sequence is repeated; behavior lives in the use case and its Operation Contracts
- [ ] Every concept named here exists in the Domain Model
- [ ] Vocabulary matches the Glossary; new terms are proposed for it
- [ ] Related invariants table links every section to existing ids
