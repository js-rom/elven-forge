# E3 Architectural Analysis (Construction boundary, context recovery and active-step resolution)

> One file per iteration, under `History/`. It is created once and never edited by a later
> iteration. The current state lives in `Architectural Analysis.md`; decisions live in
> `Architectural Decisions.md`.

- [Architectural Analysis](../Architectural%20Analysis.md)
- [Architectural Decisions](../Architectural%20Decisions.md)
- [Iteration Index](../Architectural%20Analysis.md#iteration-index)
- Anterior: [E2](E2%20Architectural%20Analysis.md) -> Siguiente: -

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E3 | 2026-12-17 | Iteration block created. | js-rom |

## Scope and Objectives

E3 covers S1 UC04 Ejecutar una iteracion de construccion (slice with TBD manifests), S2 UC07
Recuperar el contexto de trabajo and S3 UC09 Resolver el paso actual. Objectives: make active-step
resolution deterministic and load only the active contract, guarantee read-only recovery of the
working context with derived-index fallback, and define an explicit capability boundary for the
construction phase while EP-005 is open. E1 and E2 drivers remain in force; E3 contributes three
new drivers (Drv-13 to Drv-15), decisions AD-014 to AD-016, VP-006 and EP-009.

## Inputs

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E3 |
| Domain Model, Semantics, Invariants | `01 Business Modeling/` | Persisted (E3 delta) |
| SSDs and Operation Contracts S1-S3 | `02 Requirements/SSDs/`, `02 Requirements/Operation Contracts/` | Persisted in E3 |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Updated in E3 |
| Iteration Plan | `08 Project Management/03 E3 Plan.md` | Persisted in E3 |

## FURPS+ Factor Tables

### Functionality

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F-06 Deterministic active-step resolution | Scenario: resolving a state returns `current_step` when pending, otherwise the first pending step, and `noPendingStep` when `pending_steps` is empty; only the resolved contract is loaded. | Varies by state shape and tailored steps | Bounds context and gives every step one routing rule | Critical | Low - rule over state (I6, I30) |
| F-07 Construction capability boundary | Scenario: starting construction without manifest or step contracts returns `constructionNotAvailable(phase)` and creates no Step, Approval, Artifact or JournalEntry; construction contracts stay TBD. | Varies by manifest availability | Keeps the phase map honest until EP-005; costs a documented capability gap | High | Medium - manifests pending (EP-005, I31) |

### Usability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U-06 Actionable recovery and construction failures | Scenario: ambiguous recovery returns `activeDomainRequired`, an unknown pin returns `unknownSessionBinding`, and construction start returns `constructionNotAvailable(phase)` with no side effects. | Varies by failure class | Avoids dead ends and silent cross-domain or invented work | High | Low - explicit result values |

### Reliability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-07 Read-only recovery and derived-index fallback | Scenario: recovery resolves the active domain, reads state and the last two journal entries, returns position and approvals, and modifies no state, artifact or journal; a missing journal index is rebuilt or read from the directory and `ArtifactIndex` remains optional. | Varies by index presence and active domain count | Work must survive compaction without corrupting the audit trail | Critical | Medium - read-only boundary and index fallback (I32-I35) |

### Supportability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S-07 Executable recovery helper deferred | Scenario: recovery and active-step resolution are documented orchestrator rules; no script implements them yet and EP-009 tracks the helper. | Varies by runtime adapter | Keeps E3 documentary while making automation debt visible | Medium | Medium - automation pending (EP-009) |

### Implementation Constraints / Interfaces / Design Constraints / Physical Constraints

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Int-03 Recovery read model | Scenario: `workContext` carries domain, phase, iteration, active step, pending and approved steps, latest approvals and last journal entries. | Varies by phase and iteration | Gives the navigator and agent one resumable context shape | High | Low |
| Des-03 Orchestrator-owned recovery | Scenario: recovery and step resolution are executed by the orchestrator using router, state and journal; no subagent reads another domain's memory. | Varies by runtime adapter | Protects isolation and auditability | High | Low |

## Prioritized Architectural Factors

1. **R-07 and F-06**: read-only recovery and deterministic active-step resolution decide whether work survives compaction and starts at the right step.
2. **F-07**: the construction capability boundary prevents invented steps and gates while EP-005 is open.
3. **U-06**: explicit failure results keep recovery and construction boundaries actionable.
4. **Int-03 and Des-03**: the recovery read model and orchestrator ownership keep context complete and isolated.
5. **S-07**: executable recovery automation is a visible, bounded supportability gap.

## Over/Under Engineering Check

| Risk | Type | Affected Factor | Mitigation |
| :--- | :--- | :--- | :--- |
| Treating derived indexes as source of truth | Under-engineering | R-07 | Recovery rebuilds or reads the journal directory and treats `ArtifactIndex` as optional (AD-015, I35) |
| Auto-selecting or falling back to another domain during recovery | Over-engineering | U-06 | Rejected: ambiguous domain or unknown pin fails without reading memory (AD-015, I25, I32) |
| Loading all pending contracts to find the active step | Over-engineering | F-06 | Rejected: only the resolved step contract is loaded (AD-014, I6, I30) |
| Implementing construction manifests and gates in E3 | Over-engineering | F-07 | Deferred to EP-005; UC04 slice keeps TBD and returns `constructionNotAvailable` (AD-016, I31) |

## Technical Memo Set for E3

| Memo | Purpose |
| :--- | :--- |
| `Issue - Functionality - Active step resolution.md` | AD-014: deterministic active-step rule and single-contract loading |
| `Issue - Reliability - Read-only context recovery.md` | AD-015 / VP-006 / EP-009: read-only recovery, domain isolation and derived-index fallback |
| `Issue - Functionality - Construction phase capability boundary.md` | AD-016 / EP-005: construction unavailable without manifest and step contracts |

## Unresolved Issues / Watch List

- Construction and transition manifests and step contracts (EP-005) remain open; UC04 documents the boundary with TBD until the construction phase work starts.
- Executable recovery and active-step resolution helper (EP-009) is deferred to E4+ step 7.
- EP-001 to EP-004, EP-007 and EP-008 remain open and are retargeted to E4+ step 7.
- Strict batch atomicity (EP-006) remains a later-iteration concern.
- Metrics baseline for business success criteria remains open from E2 step 18.

## Summary

E3 establishes deterministic active-step resolution (AD-014), read-only context recovery with
explicit domain isolation and derived-index fallback (AD-015, VP-006), and an explicit construction
phase capability boundary (AD-016) while EP-005 remains open. The three technical memos record the
alternatives rejected for each decision, and EP-009 makes the missing executable recovery helper a
visible evolution point instead of an implicit manual procedure.
