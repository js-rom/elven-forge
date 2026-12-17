# E5 Architectural Analysis (Transition boundary, CLI porting and publication gate)

> One file per iteration, under `History/`. It is created once and never edited by a later
> iteration. The current state lives in `Architectural Analysis.md`; decisions live in
> `Architectural Decisions.md`.

- [Architectural Analysis](../Architectural%20Analysis.md)
- [Architectural Decisions](../Architectural%20Decisions.md)
- [Iteration Index](../Architectural%20Analysis.md#iteration-index)
- Anterior: [E4](E4%20Architectural%20Analysis.md) -> Siguiente: -

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E5 | 2026-12-17 | Iteration block created. | js-rom |

## Scope and Objectives

E5 covers S1 UC05 Ejecutar la transicion (slice), S2 UC13 Portar el flujo a otro CLI (full) and
S3 UC16 Publicar una version del framework (full). Objectives: keep transition as an explicit
capability boundary with per-step approval and evidence prepared for EP-005 (Drv-19), verify CLI
porting against the reference adapter contracts without changing step contracts per CLI (Drv-20)
and gate publication of a MethodRevision on green parity, closed iteration history and an immutable
tag (Drv-21). E1-E4 drivers remain in force; E5 contributes Drv-19 to Drv-21, decisions AD-020 to
AD-022, VP-008 and EP-011.

## Inputs

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E5 |
| Domain Model, Semantics, Invariants | `01 Business Modeling/` | Persisted (E5 delta) |
| SSDs and Operation Contracts S1-S3 | `02 Requirements/SSDs/`, `02 Requirements/Operation Contracts/` | Persisted in E5 |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Updated in E5 |
| Iteration Plan | `08 Project Management/04 E5 Plan.md` | Persisted in E5 |

## FURPS+ Factor Tables

### Functionality

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F-09 Transition capability boundary | Scenario: starting transition without manifest or step contracts returns `transitionNotAvailable(phase)` without offering a DeliveryStep, recording an approval or creating a DeliveryRecord; each delivery step requires its own approval and evidence once declared. | Varies per phase manifest availability | Keeps the phase map honest until EP-005; costs a documented gap | High | Medium - transition manifests pending (EP-005) |

### Reliability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-06 Publication gated by parity and closed iteration | Scenario: `publishVersion(tag)` records a Publication on the current MethodRevision only when parity is green and the iteration is closed with ledger and history evidence; parity errors, open iteration or existing tag reject without creating or rewriting a tag or domain artifacts. | Varies by published revision and tag | Makes releases coherent and reproducible for consumer projects; protects published identifiers | High | Medium - tag/release automation pending (EP-010) |

### Supportability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S-05 CLI porting conformance | Scenario: `portFlow(cli, surface)` maps commands, skills and subagents to an Adapter and a PortabilityCheck confirms every step executes the same Contract as the reference adapter; incomplete surface or contract divergence rejects without changing step contracts or registering the adapter. | Varies per CLI surface | Keeps the method independent of a particular CLI | High | Medium - descriptor tooling pending (EP-011) |

### Usability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U-08 Actionable transition, porting and publication results | Scenario: `transitionNotAvailable`, `adapterSurfaceIncomplete`, `contractDivergence`, `publicationBlockedByParity`, `publicationBlockedByIteration` and `publicationTagExists` name the phase, CLI surface, contract, iteration or tag causing rejection. | Varies by failure class | Reduces dead ends during transition, porting and publication | High | Low |

## Prioritized Architectural Factors

1. **S-05 and F-09**: CLI porting conformance and the transition capability boundary keep the method
   portable and the phase map honest.
2. **R-06**: publication gated by parity, closed iteration history and immutable tags protects
   consumers and the distributed method.
3. **U-08**: explicit rejection results keep transition, porting and publication failures actionable.
4. **EP-005, EP-010 and EP-011** track transition manifests, release automation and adapter
   descriptor/tooling beyond E5.

## Over/Under Engineering Check

| Risk | Type | Affected Factor | Mitigation |
| :--- | :--- | :--- | :--- |
| Running transition with placeholder steps instead of a manifest | Under-engineering | F-09 | `transitionNotAvailable` and UC05 slice with TBD (AD-020, I42, I43) |
| Letting each CLI change step contracts to pass portability | Under-engineering | S-05 | PortabilityCheck compares with reference adapter; step contracts immutable per CLI (AD-021, I23, I44) |
| Publishing with non-green parity, open iteration or rewriting a tag | Under-engineering | R-06 | Publication gate rejects and tag is immutable (AD-022, I45, I46) |
| Building transition manifests or release automation inside E5 | Over-engineering | F-09 / R-06 | Deferred to EP-005 and EP-010; documented boundary and manual/check part cover E5 |
| Building a CLI descriptor compiler or adapter generator in E5 | Over-engineering | S-05 | Deferred to EP-011; declarative `portFlow` and PortabilityCheck model cover E5 (AD-021) |

## Technical Memo Set for E5

| Memo | Purpose |
| :--- | :--- |
| `Issue - Functionality - Transition capability boundary.md` | AD-020: explicit transition boundary and per-step approval/evidence against EP-005 |
| `Issue - Supportability - Adapter porting with contract conformance.md` | AD-021 / EP-011: CLI surface mapping and PortabilityCheck against reference contracts |
| `Issue - Reliability - Publication gated by parity and closed iteration.md` | AD-022 / VP-008 / EP-010: publication requires green parity, closed iteration history and immutable tag |

## Unresolved Issues / Watch List

- EP-011 adapter porting descriptor and conformance checker is deferred to E6+ step 7.
- EP-010 flow-extension scaffolding, install/update automation and release governance remain open and are retargeted to E6+ step 7.
- EP-001 to EP-004, EP-007, EP-008 and EP-009 remain open and are retargeted to E6+ step 7.
- EP-005 construction and transition manifests remain open for the construction phase.
- EP-006 strict batch atomicity remains a later-iteration concern.
- Metrics baseline for business success criteria remains open from E2 step 18.

## Summary

E5 establishes an explicit transition capability boundary with per-step approval and evidence
preparation (AD-020), CLI porting verified against the reference adapter contracts without changing
step contracts (AD-021, EP-011) and a publication gate on green parity, closed iteration history and
immutable tags (AD-022, VP-008). Remaining manifests, release automation and adapter tooling are
explicit in EP-005, EP-010 and EP-011.
