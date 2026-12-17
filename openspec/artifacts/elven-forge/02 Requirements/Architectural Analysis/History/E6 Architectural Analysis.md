# E6 Architectural Analysis (Status query, approval evidence and slice-to-full upgrades)

> One file per iteration, under `History/`. It is created once and never edited by a later
> iteration. The current state lives in `Architectural Analysis.md`; decisions live in
> `Architectural Decisions.md`.

- [Architectural Analysis](../Architectural%20Analysis.md)
- [Architectural Decisions](../Architectural%20Decisions.md)
- [Iteration Index](../Architectural%20Analysis.md#iteration-index)
- Anterior: [E5](E5%20Architectural%20Analysis.md) -> Siguiente: -

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E6 | 2026-12-17 | Iteration block created. | js-rom |

## Scope and Objectives

E6 covers S1 UC17 Consultar el estado del proceso (full), S2 UC18 Consultar la evidencia
de aprobaciones (full) and S3-S8 slice-to-full upgrades of UC10 Validar un artefacto, UC03
Ejecutar una iteracion de elaboracion, UC01 Iniciar un proyecto UP, UC04 Ejecutar una
iteracion de construccion, UC15 Instalar y actualizar el framework and UC05 Ejecutar la
transicion. Objectives: answer process status read-only with active-domain distinction
without mutating state (Drv-22), expose consultable approval evidence with token, date
and journal decisions without memory reconstruction (Drv-23), and complete full design
traceability for the existing slices while preserving their SSD, contracts and EP-005
TBDs so all 18 UCs reach full level (Drv-24). E1-E5 drivers remain in force; E6
contributes Drv-22 to Drv-24, decisions AD-023 to AD-025, VP-009 and EP-012.

## Inputs

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E6 |
| Domain Model, Semantics, Invariants | `01 Business Modeling/` | Persisted (E6 delta) |
| SSDs and Operation Contracts S1-S8 | `02 Requirements/SSDs/`, `02 Requirements/Operation Contracts/` | Updated/new in E6 (UC17/UC18); E1-E5 reused for upgrades |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Updated in E6 |
| Iteration Plan | `08 Project Management/05 E6 Plan.md` | Persisted in E6 |

## FURPS+ Factor Tables

### Functionality

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F-10 Read-only process status query | Scenario: `inspectProcessStatus()` returns active domain, phase, iteration, active step, pending steps and pending artifacts without mutating state, journal or artifacts; with several domains it distinguishes the active one and returns `activeDomainRequired` when ambiguous. | Varies by active domains and state shape | Lets the technical lead decide without interrupting; reuses state records without new persistence | High | Low - derived read view (I47) |

### Reliability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-07 Consultable approval evidence | Scenario: `getApprovalEvidence()` returns a consultable record of approved steps with phase, step, canonical token, date and related journal decisions; a missing journal index is rebuilt/read from the directory; querying never mutates approvals, journal or state. | Varies by domain history and journal availability | Makes audit traceable from stored evidence, not from memory reconstruction | High | Medium - derived read over approvals and journal (I48) |

### Supportability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S-06 Slice-to-full upgrade preserving contracts | Scenario: upgrading a slice to full adds DSD/UCR and design traceability while preserving original SSD, Operation Contract identifiers and postconditions, and keeping TBD markers for EP-005-dependent capabilities; all 18 UCs reach full documentation. | Varies by slice origin and TBD dependencies | Completes full coverage without reopening closed iterations or changing contracts | High | Medium - six upgrades and 14 slice DSDs |

### Usability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U-09 Actionable query results | Scenario: `activeDomainRequired(registeredDomains)` lists registered domains; status and approval-evidence results expose the active domain, pending steps/artifacts and approval fields plainly. | Varies by failure class and result shape | Makes status and audit answers directly usable | High | Low |

## Prioritized Architectural Factors

1. **F-10 and R-07**: read-only process status and consultable approval evidence close the
   remaining queries without new persistence.
2. **S-06**: slice-to-full upgrades preserve contracts and TBDs while completing 18/18
   full coverage.
3. **U-09**: explicit active-domain and evidence results keep queries actionable.
4. **EP-012** tracks executable query/report tooling beyond the orchestrator procedure;
   EP-005 keeps UC04/UC05 TBDs explicit.

## Over/Under Engineering Check

| Risk | Type | Affected Factor | Mitigation |
| :--- | :--- | :--- | :--- |
| Persisting a duplicate status view in state | Over-engineering | F-10 | Derive status on read from StateDocument/Artifact/Step; no new state key (AD-023, I47) |
| Reconstructing approval history from agent memory instead of stored approvals/journal | Under-engineering | R-07 | ApprovalEvidence derived from Approval entries and JournalIndex (AD-024, I48) |
| Reopening or rewriting closed slice contracts during upgrades | Under-engineering | S-06 | Reuse original SSD/Operation Contracts and preserve TBDs; add DSD/UCR only (AD-025) |
| Turning read-only queries into mutations or domain auto-selection | Under-engineering | F-10 / R-07 | Query paths are read-only; ambiguous active domain returns `activeDomainRequired` (AD-023, AD-024) |

## Technical Memo Set for E6

| Memo | Purpose |
| :--- | :--- |
| `Issue - Functionality - Read-only process status query.md` | AD-023 / VP-009: derived process status with active-domain distinction |
| `Issue - Reliability - Consultable approval evidence.md` | AD-024 / VP-009: consultable approvals plus journal decisions without memory reconstruction |
| `Issue - Supportability - Slice-to-full upgrade preserving contracts.md` | AD-025: slice-to-full upgrades add DSD/UCR while preserving contracts and TBDs |

## Unresolved Issues / Watch List

- EP-012 executable status and approval-evidence query/report tooling is deferred to E7+ step 7.
- EP-001 to EP-004, EP-007, EP-008 and EP-009 remain open and are retargeted to E7+ step 7.
- EP-005 construction and transition manifests remain open; UC04/UC05 full docs keep TBDs.
- EP-010 release/install automation and EP-011 adapter descriptor tooling remain open.
- EP-006 strict batch atomicity remains a later-iteration concern.
- Metrics baseline for business success criteria remains open from E2 step 18.

## Summary

E6 establishes read-only process status with active-domain distinction (AD-023, VP-009),
consultable approval evidence combining approvals and journal decisions without memory
reconstruction (AD-024, VP-009) and slice-to-full upgrades that preserve existing
contracts and EP-005 TBDs (AD-025). Full coverage reaches 18/18 UCs; executable query
tooling remains explicit in EP-012.
