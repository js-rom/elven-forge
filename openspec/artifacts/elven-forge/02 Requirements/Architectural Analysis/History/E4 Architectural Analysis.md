# E4 Architectural Analysis (Flow extension, method parity and revision-pinned installation)

> One file per iteration, under `History/`. It is created once and never edited by a later
> iteration. The current state lives in `Architectural Analysis.md`; decisions live in
> `Architectural Decisions.md`.

- [Architectural Analysis](../Architectural%20Analysis.md)
- [Architectural Decisions](../Architectural%20Decisions.md)
- [Iteration Index](../Architectural%20Analysis.md#iteration-index)
- Anterior: [E3](E3%20Architectural%20Analysis.md) -> Siguiente: -

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E4 | 2026-12-17 | Iteration block created. | js-rom |

## Scope and Objectives

E4 covers S1 UC12 Extender el flujo (full), S2 UC14 Verificar la paridad del metodo (full) and
S3 UC15 Instalar y actualizar el framework (slice). Objectives: keep flow extensions aligned across
FlowMap, FlowManifest, contracts and Schema; separate content parity errors from format warnings;
and make install/update reproducible by pinned MethodRevision without rewriting domain artifacts.
E1-E3 drivers remain in force; E4 contributes Drv-16 to Drv-18, decisions AD-017 to AD-019,
VP-007 and EP-010.

## Inputs

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E4 |
| Domain Model, Semantics, Invariants | `01 Business Modeling/` | Persisted (E4 delta) |
| SSDs and Operation Contracts S1-S3 | `02 Requirements/SSDs/`, `02 Requirements/Operation Contracts/` | Persisted in E4 |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Updated in E4 |
| Iteration Plan | `08 Project Management/04 E4 Plan.md` | Persisted in E4 |

## FURPS+ Factor Tables

### Functionality

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F-08 Revision-pinned installation and update | Scenario: install fixes an Installation to a MethodRevision bringing method and execution in the same revision; update moves the revision without rewriting existing domain artifacts; verifyInstallation reports match or mismatch. | Varies by consumer project and pinned revision | Adoption path; protects existing domain history | Critical | Medium - no install script yet (EP-010) |

### Reliability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-08 Method parity separates content errors from format warnings | Scenario: parity compares host schema and seed mirror plus flow map/manifest/contracts; missing or content differences fail with findings by path, while only EOL/BOM differences warn. | Varies by phase tree and checkout EOL/BOM | Without it, distributed method can drift silently | Critical | Medium - dual schema/flow scope |

### Supportability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S-08 Declarative flow extension with aligned map and manifest | Scenario: adding a step, skill or rubric updates contract, FlowMap, FlowManifest and gates; ids, required sections and produced artifact ids are checked; mismatch rejects without partial state. | Varies by new step or skill/rubric kind | Keeps method executable without code changes | High | Medium - manifest/contract drift risk |

### Usability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U-07 Actionable extension, parity and installation results | Scenario: flowParityMismatch, invalidStepContract, parityFailed and installationMismatch name the diverging paths, sections or revisions. | Varies by failure class | Reduces dead ends during extension and adoption | High | Low |

### Implementation Constraints / Interfaces / Design Constraints / Physical Constraints

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Int-04 Schema seed mirror contract | Scenario: host schema and seed mirror compare byte-wise except EOL/BOM; missing or content differences fail. | Varies by checkout format | Keeps distributed seed identical to the used schema | Critical | Low |
| Des-04 Declarative flow documents | Scenario: FlowMap and FlowManifest remain aligned with step contracts and schema ids on extension. | Varies by phase and extension kind | Keeps routing data and contracts coherent | High | Medium |

## Prioritized Architectural Factors

1. **R-08 and S-08**: parity and aligned declarative extensions protect the method from silent drift.
2. **F-08**: revision-pinned installation/update makes adoption reproducible and preserves domain history.
3. **U-07**: explicit findings/revisions keep extension and installation failures actionable.
4. **Int-04 and Des-04**: seed mirror and flow document alignment are the structural basis for parity.
5. **EP-010** tracks scaffolding/install automation and version governance beyond E4.

## Over/Under Engineering Check

| Risk | Type | Affected Factor | Mitigation |
| :--- | :--- | :--- | :--- |
| Treating EOL/BOM differences as content errors | Under-engineering | R-08 | Parity separates format warnings from content errors (AD-018, I38, I39) |
| Allowing map/manifest drift during extension | Under-engineering | S-08 | Flow parity rejects mismatched ids without partial state (AD-017, I36) |
| Code-generating flow extensions or install scripts in E4 | Over-engineering | S-08 / F-08 | Deferred to EP-010; declarative editing and check_parity cover E4 |
| Auto-rewriting artifacts or resolving revision mismatch on update | Over-engineering | F-08 | Update preserves artifacts and mismatch is reported (AD-019, I40, I41) |

## Technical Memo Set for E4

| Memo | Purpose |
| :--- | :--- |
| `Issue - Supportability - Declarative flow extension.md` | AD-017: aligned FlowMap/FlowManifest/contracts and parity-gated extension |
| `Issue - Reliability - Method parity content versus format.md` | AD-018 / VP-007: schema mirror and flow parity with content errors vs format warnings |
| `Issue - Functionality - Revision-pinned installation and update.md` | AD-019 / EP-010: submodule MethodRevision pin, artifact preservation and mismatch reporting |

## Unresolved Issues / Watch List

- EP-010 flow-extension scaffolding and install/update automation plus release/version governance is deferred to E5+ step 7.
- EP-001 to EP-004, EP-007, EP-008 and EP-009 remain open and are retargeted to E5+ step 7.
- EP-005 construction/transition manifests remain open for construction phase.
- EP-006 strict batch atomicity remains a later-iteration concern.
- Metrics baseline for business success criteria remains open from E2 step 18.

## Summary

E4 establishes parity-gated declarative flow extension (AD-017), method parity that separates content
errors from format warnings (AD-018, VP-007), and revision-pinned installation/update that preserves
domain artifacts and reports revision mismatch (AD-019). The remaining tooling and version governance
is explicit in EP-010.
