# E2 Architectural Analysis (Domain management, inception lifecycle and project start)

> One file per iteration, under `History/`. It is created once and never edited by a later
> iteration. The current state lives in `Architectural Analysis.md`; decisions live in
> `Architectural Decisions.md`.

- [Architectural Analysis](../Architectural%20Analysis.md)
- [Architectural Decisions](../Architectural%20Decisions.md)
- [Iteration Index](../Architectural%20Analysis.md#iteration-index)
- Anterior: [E1](E1%20Architectural%20Analysis.md) -> Siguiente: -

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E2 | 2026-12-17 | Iteration block created. | js-rom |

## Scope and Objectives

E2 covers S1 UC08 Gestionar los dominios del repositorio, S2 UC02 Ejecutar la fase de inception and
S3 UC01 Iniciar un proyecto UP. Objectives: make domain registration and active-domain selection
explicit, guarantee that inception only closes after its approved batch is fully persisted, and make
project bootstrap deterministic before the first step is offered. E1 drivers remain in force; E2
contributes driver-local factor tables, new decisions AD-011 to AD-013 and memos for the three
decisions.

## Inputs

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E2 |
| Domain Model, Semantics, Invariants | `01 Business Modeling/` | Persisted (E2 delta) |
| SSDs and Operation Contracts S1-S3 | `02 Requirements/SSDs/`, `02 Requirements/Operation Contracts/` | Persisted in E2 |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Updated in E2 |

## FURPS+ Factor Tables

### Functionality

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F-04 Domain registry and lookup | Scenario: a valid domain registration creates one router entry and lists registered domains; an invalid config returns invalidDomainConfig with no entry. | Varies by number of domains per repository | Enables several products in one repository; adds a router entry contract | Critical | Medium - config and schema validation |
| F-05 Inception closure and handoff | Scenario: closeInception only succeeds when every approved artifact of the batch is persisted and batchComplete=true; incomplete batch leaves close blocked. | Phase-specific batch policy | Protects the inception-to-elaboration handoff | Critical | Medium - batch consistency |
| F-06 Deterministic project bootstrap | Scenario: startProject registers one domain, copies the seed and leaves state initialized with the first step visible; duplicate domain or unknown stack rejects. | Varies by repository stack | First-run experience and trust; prevents partial setup | High | Medium - stack detection profile |

### Usability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U-04 Explicit active-domain selection | Scenario: with several active domains and no selection, resolveActiveDomain returns activeDomainRequired; an unknown session pin returns unknownSessionBinding without fallback. | Varies by active domain count and session count | Prevents silent cross-domain work; costs one explicit selection | Critical | Medium - session binding lifecycle |
| U-05 Actionable bootstrap errors | Scenario: startProject returns domainAlreadyRegistered or stackUndetected with no seed or state side effects. | Varies by failure class | Reduces dead ends during project start | High | Low |

### Security

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sec-03 Domain config and schema validation | Scenario: registering a domain with a missing or malformed config, or an absent active schema, writes no router entry. | Varies by domain layout and schema availability | Prevents resolution against invalid roots | High | Medium - schema lookup order |

### Reliability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-05 Inception batch closure integrity | Scenario: after an incomplete batch, verifyBatch reports pendingArtifacts and closeInception is blocked; retrying persistBatch over pendingArtifacts writes only pending ones. | Varies by batch size and filesystem | Prevents a half-persisted phase handoff | Critical | High - no global transaction |
| R-06 Bootstrap all-or-nothing rejection | Scenario: duplicate domain registration or undetected stack leaves router, schema and state unchanged. | Varies by repository state | Avoids partial project setup | High | Low |

### Supportability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S-05 Explicit router and config structure | Scenario: a router duplicate or malformed entry is detected as a structural validation gap tracked in EP-007. | Varies by repository edits | Protects long-lived repositories | Medium | Medium - structural validation pending |
| S-06 Stack detection profile evolution | Scenario: a new stack or CLI type can add a detection profile without changing step contracts (EP-008). | Varies by repository and CLI ecosystem | Protects bootstrap coverage over time | Medium | Medium - detection heuristics |

### Implementation Constraints / Interfaces / Design Constraints / Physical Constraints

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Int-02 Domain configuration contract | Scenario: config declares domain, schema and artifacts_root; resolution uses it from the router entry. | Varies by domain layout | Couples router entries to local config files | High | Low |
| Des-02 Session binding lifecycle | Scenario: a session pins one domain under `.atl/sessions`; switching domain requires an explicit selection. | Varies by session id | Isolates parallel sessions but adds session state outside git | High | Medium |
| Phy-02 Repository-local router and config | Scenario: router, config, state and journal resolve on local filesystem under Windows/Linux. | Varies by filesystem and path shape | Requires portable path handling | High | Medium |

## Prioritized Architectural Factors

1. **R-05 and F-05**: inception closure integrity gates the handoff to elaboration.
2. **U-04 and Sec-03**: explicit domain selection and validated domain configuration prevent cross-domain writes.
3. **F-06 and R-06**: deterministic bootstrap protects first-run experience and avoids partial project state.
4. **F-04 and S-05**: domain registry is the entry point for all resolution; structural router validation remains a gap.
5. **S-06**: stack detection profile evolution is a bounded supportability gap.

## Over/Under Engineering Check

| Risk | Type | Affected Factor | Mitigation |
| :--- | :--- | :--- | :--- |
| Router duplicate entries and malformed config have no structural validation | Under-engineering | S-05 | EP-007; unique entry and active schema required during registration (AD-011) |
| Stack detection is limited to known repository/CLI profiles | Under-engineering | S-06 | EP-008; reject unknown stack without partial writes (AD-013) |
| Auto-selecting a domain when several are active to cut friction | Over-engineering | U-04 | Rejected: activeDomainRequired enforces explicit selection (AD-011, I25) |
| Lazy state initialization on the first approved step | Over-engineering | F-06 | Rejected: state is initialized before the first step (AD-013, I29) |

## Technical Memo Set for E2

| Memo | Purpose |
| :--- | :--- |
| `Issue - Usability - Explicit domain selection and session binding.md` | AD-011 / VP-005 / EP-007: router entry, config/schema validation and session binding without fallback |
| `Issue - Reliability - Inception batch closure before handoff.md` | AD-012: inception closes only after complete persisted batch |
| `Issue - Usability - Deterministic project bootstrap.md` | AD-013 / EP-008: single registration, seed copy and initial state before first step |

## Unresolved Issues / Watch List

- Router structural validation for duplicate entries and malformed config (EP-007) - target E3+ step 7.
- Stack detection profiles for additional repositories/CLIs (EP-008) - target E3+ step 7.
- EP-001 to EP-004 from E1 remain deferred to E3+; they were not part of the reduced E2 scope.
- Construction and transition manifests (EP-005) and strict atomicity (EP-006) remain future work.
- Metrics baseline for business success criteria - E2 step 18.

## Summary

E2 establishes explicit domain management (AD-011), inception batch closure before handoff (AD-012)
and deterministic project bootstrap (AD-013). Domain registration validates config and active schema,
session binding pins at most one active domain and ambiguous or unknown bindings fail loudly; inception
closes only after a complete persisted batch; project start registers one router entry, copies the seed
and initializes state before offering the first step. The remaining structural router validation and
stack detection evolution are explicit in EP-007 and EP-008.
