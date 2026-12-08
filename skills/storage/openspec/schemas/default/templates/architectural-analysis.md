# Architectural Analysis

> Current state only: drivers with measures, priorities, over/under-engineering risks and open issues.
> Decisions live in `Architectural Decisions.md`; per-iteration evidence lives in one file per
> iteration under `History/`. Do not append iteration blocks here.

- [Architectural Decisions](./Architectural%20Decisions.md)
- Historical per iteration: see `Iteration Index`; one file per iteration under `History/`

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| {{iteration}} draft | {{date}} | <Drivers added or revised, priorities changed.> | <author> |

## References

| Input | Path | Status |
| :--- | :--- | :--- |
| <artifact> | `<path>` | <Persisted / updated in this iteration> |

## Scope and Objectives

<Scope of the current iteration and the architectural objectives it must satisfy.>

## Architecture Drivers

| ID | Driver | FURPS+ | Measure / quality scenario | Since | Status | AD refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Drv-01 | <driver statement> | <Functionality / Usability / Security / Reliability / Performance / Supportability> | <measurable scenario> | <E##> | Active | AD-0.. |

## Prioritized Drivers

1. **Drv-..** <why it is first>
2. **Drv-.. / Drv-..** <why>

## Over-Engineering / Under-Engineering Risks

| Risk | Type | Driver | Mitigation |
| :--- | :--- | :--- | :--- |
| <risk> | Over | Drv-.. | <decision or deferral> |
| <risk> | Under | Drv-.. | <decision> |

## Unresolved Issues

| Issue | Target | Ref |
| :--- | :--- | :--- |
| <open question> | <iteration or step> | <EP-## / AD-##> |

## Iteration Index

| Iteration | Scope | Decisions | Evolution points | Memos | History |
| :--- | :--- | :--- | :--- | :--- | :--- |
| E## | <scope> | AD-0.. | VP-0.. / EP-0.. | <n> | [E##](History/E##%20Architectural%20Analysis.md) |

## Validation Checklist

- [ ] Every driver has a measure, a source iteration and at least one decision
- [ ] Driver ids (`Drv-##`) are unique and never reused; iteration factor ids are not used here
- [ ] Decisions, variation points and evolution points are only in `Architectural Decisions.md`
- [ ] Per-iteration factor tables and narratives are only in `Architectural Analysis History.md`
- [ ] Every open issue names a target and a reference
