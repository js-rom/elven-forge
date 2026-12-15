# E1 Architectural Analysis — Architecture recovery of Elven-Forge

> One file per iteration, under `History/`. It is created once and never edited by a later
> iteration. The current state lives in `Architectural Analysis.md`; decisions live in
> `Architectural Decisions.md`.

- [Architectural Analysis](../Architectural%20Analysis.md)
- [Architectural Decisions](../Architectural%20Decisions.md)
- [Iteration Index](../Architectural%20Analysis.md#iteration-index)
- Anterior: — · Siguiente: —

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 | 2026-12-15 | Iteration block created. | js-rom |

## Scope and Objectives

Architecture recovery of Elven-Forge for the riskiest core use cases S1-S4 (UC11 Persistir, UC06
Aprobar, UC10 Validar, UC03 Iteracion de elaboracion). Objectives: derive drivers from the approved
requirements and the implementation, register the decisions that satisfy them, and expose every gap
as an evolution point or open issue. The content is evidence-first: every factor and decision traces
to a use case, an invariant (I##) or a file of the implementation.

## Inputs

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E1 |
| Domain Model, Semantics, Invariants | `01 Business Modeling/` | Persisted |
| Use Case Realization inputs (SSD, contracts) | `02 Requirements/SSDs/`, `02 Requirements/Operation Contracts/` | Persisted |
| Technical memos (inception) | `02 Requirements/Technical memos/` | Persisted |

## FURPS+ Factor Tables

### Functionality

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F-01 Evidence and traceability | Scenario: every approval returns phase, step, canonical token and date plus hashes when present; every persisted step has a JournalEntry. | Varies by phase: batch in inception, per step in elaboration | Enables audit; recording failure blocks the advance | Critical | Low - append-only journal |
| F-02 Declarative validation | 100% of gated steps declare checks or an explicit deferral; a failed declared check is an error, never a warning. | Checks vary per step; per-instance artifacts need explicit file | Protects quality; placeholder gaps force `--file` | Critical | Medium - placeholder resolution |
| F-03 CLI portability | Scenario: a new adapter executes the same step contracts with the same tokens. | Varies per CLI surface | Keeps the method independent of a vendor | High | Medium - adapter contract |

### Usability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U-01 Actionable errors | Scenario: an unknown domain lists the registered ones; an ambiguous lookup names the flag or binding; an unknown pin fails loudly. | Varies by failure class | Reduces dead ends; costs message work | High | Low |
| U-02 Controlled friction | 0 artifact writes before an approval gate; skipping a gate requires explicit confirmation. | Varies by skill | Protects judgment; may feel slow | High | Medium - depends on driver discipline |
| U-03 Session isolation | Scenario: two sessions pinned to different active domains resolve their own domain without `--domain`. | Varies by number of sessions and active domains | Enables parallel work; adds a session binding file | High | Medium - requires session id |

### Security

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sec-01 Path resolution without invention | Scenario: an unresolved placeholder or a missing config fails the artifact lookup; no path is invented. | Varies by domain layout | Prevents writes to guessed locations | Critical | Medium - placeholders |
| Sec-02 Path containment | Not implemented (EP-001): the resolved path is not checked to stay under `artifacts_root`. | Varies by `artifacts_root` shape | Risk of writing outside the domain tree | High | High - open gap |

### Reliability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-01 State integrity | Scenario: recording the same gate twice leaves one Approval; a token out of order is rejected without writing. | Independent of phase | Silent data loss when broken; defect fixed and tested | Critical | High - proven defect |
| R-02 Persistence without loss | Scenario: a write failure leaves the failed Artifact approved, reports an incomplete batch, and retry writes only pending ones. | Varies by filesystem and batch size | Prevents half-persisted state | Critical | High - no transaction (AD-004) |
| R-03 Batch audit binding | Inception approvals keep `draft_hash: null`; the JournalEntry is the evidence; aggregate hash is EP-004. | Batch mode only | Weaker audit in inception | Medium | Medium - accepted trade-off |
| R-04 Compaction recovery | Scenario: position is recovered from router, domain state and journal in at most three reads. | Independent of phase | Without it sessions restart from scratch | High | Low |

### Performance

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P-01 Context per step | Scenario: one step contract is loaded per step; later contracts are not read. | Varies by step size | Bounds token use | High | Low |
| P-02 Validation cost | Scenario: one step validates in under 2 seconds on a 44-artifact domain. | Varies by artifact count | Keeps the loop tight | Medium | Low |
| P-03 Resolution cost | Scenario: domain resolution including the router read stays under 100 ms. | Varies by domain count | Negligible | Low | Low |

### Supportability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S-01 Seed mirror parity | Scenario: any content difference between seed and host schema fails the parity check; EOL or BOM only warns. | Independent of project | Distributed method equals used method | Critical | Low |
| S-02 Method extensibility | Scenario: adding a step, skill or rubric touches only contracts and manifests; parity confirms alignment. | Varies by step kind | Lowers evolution cost | High | Medium - parity burden |
| S-03 Stdlib-only runtime | Scenario: every script runs on Python 3 standard library only. | Varies by Python minor version | Zero installation; fewer libraries | High | Low |
| S-04 Flow observability | Gate and validation events are recorded; the flow audit reconstructs days per step. | Varies by project | Enables process improvement | Medium | Medium - baseline missing |

### Implementation Constraints / Interfaces / Design Constraints / Physical Constraints

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Imp-01 +Technology: Python 3 standard library only | A checkout runs every script with no install step. | Varies by Python minor version | Limits libraries; keeps portability | Critical | Low |
| Imp-02 +Distribution: git submodule, no registry | A consumer pins a revision and inherits method and execution. | Varies by host repo | Couples release to git | Critical | Low |
| Int-01 +Interfaces: agent CLI contract (reference adapter OpenCode) | Commands, skills and subagents map onto the adapter surface. | Varies per CLI | Portability depends on it | High | Medium |
| Des-01 +Design: master-only persistence, no delta merge | One master path per artifact; no iteration folders. | Independent of phase | Simpler recovery; no per-iteration file history | High | Low |
| Phy-01 +Physical: local-first, Windows and Linux, paths with spaces and accents | A domain under a path with accents resolves and persists correctly. | Varies by filesystem | Encoding bugs surface here | High | Medium |

## Prioritized Architectural Factors

1. **R-01, R-02**: state integrity and persistence without loss; both had observed defects.
2. **Sec-01, Sec-02**: path resolution without invention is today's rule and containment is the open gap.
3. **F-01, F-02**: traceability and declarative validation are the product's differentiator.
4. **S-01, S-03, Imp-01**: parity and zero-dependency runtime keep the method deliverable as a submodule.
5. **P-01, U-03, S-02**: context economy, session isolation and extension cost stay bounded (AD-008, AD-009).

## Over/Under Engineering Check

| Risk | Type | Affected Factor | Mitigation |
| :--- | :--- | :--- | :--- |
| State files have no structural validation; duplicate keys are read as last-one-wins | Under-engineering | R-01 | EP-003; parser reads only known fields and the recording bug was fixed |
| Path containment is not enforced before writing | Under-engineering | Sec-02 | EP-001; AD-002 forbids inventing paths |
| Global transaction manager for artifact batches | Over-engineering | R-02 | Rejected: idempotent per-artifact persistence with incomplete-batch report (AD-004) |
| Expanding placeholder grammar for every per-instance artifact now | Over-engineering | Sec-01 | Deferred to EP-002; explicit `--file` works today |
| Forcing one active domain or mandatory `--domain` | Over-engineering | U-03 | Rejected: session pin keeps several active domains usable (AD-009) |
| Cryptographic aggregate hash on every batch now | Over-engineering | R-03 | Deferred to EP-004; journal evidence is accepted (AD-010) |

## Technical Memo Set for E1

| Memo | Purpose |
| :--- | :--- |
| `Issue - Maintainability - Domain resolution through the router.md` | AD-001: declarative domain location via `config_path` and `artifacts_root` |
| `Issue - Usability - Session binding for multiple active domains.md` | AD-009: session-keyed pin and resolution precedence chain |
| `Issue - Maintainability - Placeholder resolution for per-instance artifacts.md` | AD-002 / EP-002: explicit file for unresolved placeholders |
| `Issue - Security - Path containment for artifact writes.md` | Inherited from inception: Sec-02 / EP-001 |
| `Issue - Reliability - Batch persistence atomicity.md` | Inherited from inception: R-02 / AD-004 |
| `Issue - Maintainability - Approval to artifact binding in batch mode.md` | Inherited from inception: R-03 / AD-010 |

## Unresolved Issues / Watch List

- Path containment (EP-001) — resolve in E2 step 7.
- Placeholder expansion for per-instance artifacts (EP-002) — resolve in E2 step 7.
- State structural validation (EP-003) — resolve in E2 step 7.
- Aggregate persisted hash in batch mode (EP-004) — resolve in E2 step 7.
- Construction and transition manifests (EP-005) — start of construction.
- Strict batch atomicity (EP-006) — only if a strict requirement appears.
- Metrics baseline for success criteria — E2 step 18.

## Summary

E1 establishes the architectural picture of Elven-Forge: nine drivers with measurable scenarios and a
single decision registry AD-001 to AD-010 that explains how domains are located (AD-001), artifacts
are resolved (AD-002), gates are approved and persisted (AD-003, AD-004), memory is split (AD-005),
the method is kept in parity (AD-006), portability and validation are declarative (AD-007, AD-008) and
sessions pin their domain (AD-009, AD-010). The gaps are explicit: path containment (EP-001),
placeholder expansion (EP-002), state structural validation (EP-003), aggregate batch hash (EP-004),
construction and transition manifests (EP-005) and strict atomicity (EP-006).
