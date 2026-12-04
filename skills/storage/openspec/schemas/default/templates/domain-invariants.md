# Domain Invariants

> Single owner of the **testable constraints** of the domain. Ids are stable: they are never
> reused and never renumbered, because Operation Contracts, the design and the tests consume them.

- [Domain Model](./Domain%20Model.md)
- [Domain Semantics](./Domain%20Semantics.md)
- [Domain Rules](../02%20Requirements/domain-rules.md)

## Purpose

<One paragraph: what an invariant is here, what it is not (no use case flow, no UI, no
persistence choice), and how downstream artifacts consume the ids.>

## How to Read This Table

| Column | Meaning |
| :--- | :--- |
| `#` | Stable identifier. Never reused; retired ids are listed at the end. |
| `Invariant` | One verifiable statement. No use case flow, no interface, no technology. |
| `Scope` | Affected use cases; the filtering key for design and tests. |
| `Source` | Normative origin: `RULE##` from `domain-rules.md`, or `Decision E##` for a product or iteration decision. |
| `Verification` | Minimum level that can prove it: `unit`, `integration`, `acceptance`, `static` or `audit`. |
| `Status` | `Active` or `Retired`. |

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| {{iteration}} draft | {{date}} | <Added ids, revised ids, retired ids.> | <author> |

## Invariants

| # | Invariant | Scope | Source | Verification | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| I1 | <Verifiable statement.> | UC.. | RULE.. | unit | Active |

## Retired or Unassigned Identifiers

| # | Status | Note |
| :--- | :--- | :--- |
| I.. | Retired (E..) | <Why it was retired and where the rule lives now.> |
| I.. | Unassigned | <Numbering gap; never defined. Do not reference.> |

## Validation Checklist

- [ ] Every row has a stable id, a scope, a source and a verification level
- [ ] Ids are unique and in ascending order; none is renumbered or reused
- [ ] Every `RULE##` cited exists in `domain-rules.md`
- [ ] Every `Decision E##` cited exists in the iteration history or a technical memo
- [ ] No row restates a use case flow or an implementation choice
- [ ] Retired and unassigned ids are documented in the last section
