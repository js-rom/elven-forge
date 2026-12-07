# Architectural Analysis History

> Append-only per-iteration architectural analysis. Every iteration appends one block with its full
> FURPS+ factor tables, priorities, over/under-engineering check, technical memo set, watch list and
> summary. The current state lives in `Architectural Analysis.md`; decisions live in
> `Architectural Decisions.md`.

- [Architectural Analysis](./Architectural%20Analysis.md)
- [Architectural Decisions](./Architectural%20Decisions.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| {{iteration}} draft | {{date}} | Appended the {{iteration}} analysis block. | <author> |

## {{iteration}} Architectural Analysis (<scope>)

### Scope and Objectives

<Scope and architectural objectives of the iteration.>

### Inputs

| Input | Path | Status |
| :--- | :--- | :--- |
| <artifact> | `<path>` | Persisted |

### FURPS+ Factor Tables

#### Functionality

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| <factor> | <measure + scenario> | <variation> | <impact> | <critical/high/medium/low> | <high/medium/low + reason> |

#### Usability / Security / Reliability / Performance / Supportability

<One table per category, same columns.>

#### Implementation Constraints / Interfaces / Design Constraints / Physical Constraints

<One table per category, same columns.>

### Prioritized Architectural Factors

1. <factor ids and why>

### Over/Under Engineering Check

| Risk | Type | Affected Factor | Mitigation |
| :--- | :--- | :--- | :--- |
| <risk> | Over-engineering | <factor> | <mitigation> |
| <risk> | Under-engineering | <factor> | <mitigation> |

### Technical Memo Set for {{iteration}}

| Memo | Purpose |
| :--- | :--- |
| `Issue - <Category> - <name>.md` | <what it fixes> |

### Unresolved Issues / Watch List

- <open question with the step or iteration that resolves it>

### Summary

<What the architecture of this iteration establishes.>
