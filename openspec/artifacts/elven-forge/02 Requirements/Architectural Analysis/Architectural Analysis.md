# Architectural Analysis

> Current state only: drivers with measures, priorities, over/under-engineering risks and open issues.
> Decisions live in `Architectural Decisions.md`; per-iteration evidence lives in one file per
> iteration under `History/`. Do not append iteration blocks here.

- [Architectural Decisions](./Architectural%20Decisions.md)
- [E1 Architectural Analysis History](./History/E1%20Architectural%20Analysis.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-15 | Initial recovery: 9 drivers (Drv-01 to Drv-09), priorities, over/under-engineering risks and open issues. | js-rom |

## References

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted (inception) |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted (inception) |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E1 |
| Domain Model | `01 Business Modeling/Domain Model.md` | Persisted (E1) |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Created in E1 |
| Technical memos | `02 Requirements/Technical memos/` | 3 from inception, 3 created in E1 |

## Scope and Objectives

E1 recovers the architecture of Elven-Forge from its implementation and checks it against the
recovered requirements. Scope: the riskiest core use cases S1-S4 (UC11, UC06, UC10, UC03). Objective:
identify the architectural drivers with measurable scenarios, register the decisions that satisfy them
with trade-offs and rejected alternatives, and make every gap explicit as an evolution point or open
issue instead of hiding it.

## Architecture Drivers

| ID | Driver | FURPS+ | Measure / quality scenario | Since | Status | AD refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Drv-01 | State integrity across gates and approvals | Reliability | Scenario: recording the same gate twice leaves exactly one Approval entry; a token out of order is rejected and writes nothing. Measure: zero duplicated approvals. | E1 | Active | AD-003 |
| Drv-02 | Deterministic artifact path resolution | Security | Scenario: every Artifact of an approved Step resolves to a path under artifacts_root or fails with an explicit unresolved error; no path is invented. Measure: 0 unresolved paths silently ignored. | E1 | Active | AD-002 |
| Drv-03 | Persistence without silent loss | Reliability | Scenario: a write failure leaves the failed Artifact in approved, reports an incomplete batch, and a retry writes only the pending ones. Measure: 0 Artifacts marked persisted without a file. | E1 | Active | AD-004, AD-005 |
| Drv-04 | Evidence and auditability | Functionality | Scenario: querying an approval returns phase, step, canonical token and date, plus hashes when present; every persisted step has a JournalEntry. Measure: 100% of approved steps with evidence. | E1 | Active | AD-005, AD-010 |
| Drv-05 | Method parity between seed and host | Supportability | Scenario: any content difference between seed and host schema fails the parity check; EOL or BOM only yields a warning. Measure: 0 content differences. | E1 | Active | AD-006 |
| Drv-06 | Portability across agent CLIs with no external dependencies | Supportability | Scenario: every script runs on Python 3 standard library only and a new CLI is supported by adding an adapter. Measure: 0 third-party runtime dependencies. | E1 | Active | AD-007 |
| Drv-07 | Context economy and bounded validation cost | Performance | Scenario: the orchestrator loads only the contract of the current Step; validating one step takes under 2 seconds on a 44-artifact domain. Measure: 1 contract loaded per step. | E1 | Active | AD-008 |
| Drv-08 | Isolated sessions over several active domains | Usability | Scenario: two sessions pinned to different active domains each resolve their own domain without `--domain`; an unknown pin fails loudly. Measure: 0 cross-domain writes. | E1 | Active | AD-009 |
| Drv-09 | Method extensibility without code changes | Supportability | Scenario: adding a Step, Skill or Rubric touches only contracts and manifests; parity checks confirm alignment. Measure: 0 code changes required per new step. | E1 | Active | AD-008 |

## Prioritized Drivers

1. **Drv-01** and **Drv-03**: integrity and persistence without loss had proven defects in this very
   domain (duplicate `approvals` key; `artifacts_root` ignored); a failure is silent for the navigator.
2. **Drv-02**: path resolution decides where every write lands; containment is still missing (EP-001).
3. **Drv-04**: auditability is the product's differentiator against plain agent frameworks.
4. **Drv-05** and **Drv-06**: the method is distributed as a submodule and must arrive intact and portable.
5. **Drv-07**, **Drv-08**, **Drv-09**: context economy, concurrent sessions and extension cost stay
   bounded by the manifest and contract layout.

## Over-Engineering / Under-Engineering Risks

| Risk | Type | Driver | Mitigation |
| :--- | :--- | :--- | :--- |
| State files have no structural validation; duplicate keys are read as last-one-wins | Under | Drv-01 | Tracked as EP-003; no code change in E1 because the parser reads only known fields and the recording bug was fixed |
| Path containment is not enforced before writing | Under | Drv-02 | Tracked as EP-001; AD-002 already forbids inventing paths |
| Building a global transaction manager for artifact batches | Over | Drv-03 | Rejected: idempotent per-artifact persistence with an incomplete-batch report (AD-004, memo Reliability) |
| Expanding placeholder grammar for every per-instance artifact now | Over | Drv-02 | Deferred to EP-002; explicit `--file` works today (AD-002) |
| Forcing one active domain or mandatory `--domain` on every command | Over | Drv-08 | Rejected: session pin keeps several active domains usable (AD-009) |
| Computing a cryptographic aggregate hash on every batch right now | Over | Drv-04 | Deferred to EP-004; journal evidence plus hashes when present is accepted (AD-010) |

## Unresolved Issues

| Issue | Target | Ref |
| :--- | :--- | :--- |
| Path containment is not implemented before writing artifacts | E2 / step 7 | EP-001 |
| Placeholders for per-instance artifacts are not expanded from state | E2 / step 7 | EP-002 |
| State files have no structural validation | E2 / step 7 | EP-003 |
| Batch mode keeps `draft_hash: null` without an aggregate hash | E2 / step 7 | EP-004 |
| Construction and transition have no manifests or step contracts | construction phase | EP-005 |
| Strict batch atomicity would need rollback or staging | later iteration | EP-006 |
| Metrics baseline for the business success criteria | E2 / step 18 | SS Open Issues |

## Iteration Index

| Iteration | Scope | Decisions | Evolution points | Memos | History |
| :--- | :--- | :--- | :--- | :--- | :--- |
| E1 | Architecture recovery of Elven-Forge, S1-S4 | AD-001 to AD-010 | VP-001 to VP-004 / EP-001 to EP-006 | 3 new + 3 inherited | [E1](History/E1%20Architectural%20Analysis.md) |

## Validation Checklist

- [x] Every driver has a measure, a source iteration and at least one decision
- [x] Driver ids (`Drv-##`) are unique and never reused; no iteration-local factor id is used here
- [x] Decisions, variation points and evolution points live only in `Architectural Decisions.md`
- [x] Per-iteration factor tables and narratives live only in `Architectural Analysis History`
- [x] Every open issue names a target and a reference
