# E6 Architecture Delta (Process status query, approval evidence and slice-to-full upgrades)

> Un fichero por iteracion bajo `Deltas/`. Se crea una vez y nunca se edita en una iteracion posterior. El estado actual vive en el SW Architecture Document; las decisiones en `Design Decisions.md`.

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [Process Views](../Process%20Views)
- [E6 Plan](../../../08%20Project%20Management/05%20E6%20Plan.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E6 | 2026-12-17 | Iteration delta created: scope S1-S8, D25-D27, 2 process views, 20 DSDs and validation evidence. | js-rom |

## Scope and Architecture Drivers

E6 is the sixth elaboration iteration. After E5 covered 16/18 UCs, the navigator confirmed the two remaining ranking UCs as full cases (S1 UC17 Consultar el estado del proceso, S2 UC18 Consultar la evidencia de aprobaciones) and expanded the scope to elevate the six existing slice UCs to full (S3 UC10 Validar un artefacto, S4 UC03 Ejecutar una iteracion de elaboracion, S5 UC01 Iniciar un proyecto UP, S6 UC04 Ejecutar una iteracion de construccion, S7 UC15 Instalar y actualizar el framework, S8 UC05 Ejecutar la transicion). Coverage target after E6 is 18/18 UCs, all at full level; no use cases remain deferred. Tailoring remains: steps 5, 6, 11, 12, 14A-14D, 15 and 16 out of scope; no production code changes. The E6 timebox is 3 working days (2026-12-17 to 2026-12-21) derived from the calibrated 21.0 h task estimate.

Drivers added in E6 (see [Architectural Analysis](../../../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)): Drv-22 read-only process status query with active-domain distinction; Drv-23 consultable approval evidence without memory reconstruction; Drv-24 slice-to-full upgrade preserving contracts and TBDs. E1-E5 drivers Drv-01..Drv-21 remain active.

## Significant Decisions and Rationale

D25-D27 added in [Design Decisions](../Design%20Decisions.md), implementing AD-023..AD-025:

| Decision | Title | AD refs |
| :--- | :--- | :--- |
| D25 | Read-only process status query with active-domain distinction | AD-023 |
| D26 | Consultable approval evidence without memory reconstruction | AD-024 |
| D27 | Slice-to-full upgrade preserving contracts and TBDs | AD-025 |

No supersessions or retired decisions in E6.

## Architecture Overview

### Processing elements

- `elvenforge.orchestration.phases`: `PhaseDriver` adds 10 E6 operations (NEW in E6): `startIteration`, `closeIteration` wrappers for UC03 plus `inspectProcessStatus`, `readProcessState`, `listOtherDomains`, `listActiveDomains`, `getApprovalEvidence`, `readApprovals`, `readJournalDecisions` and `rebuildJournalIndex`; no new class or package.
- `elvenforge.execution.validation`: `CheckEngine` supplies `validateArtifact`/`locateArtifact`/`applyChecks` for UC10 full design; unchanged.
- `elvenforge.execution.paths`: `DomainPaths.listDomains`/`checkDomainEntry`/`registerRouterEntry`/`schemaPath` and `Installation` supply domain, bootstrap and installation flows; unchanged.
- `elvenforge.execution.indexing` / `storage.conventions`: `ArtifactIndex`, `StateDocument`, `ApprovalRegistry`, `JournalIndex` and `LedgerDocument` provide the read-only status/evidence projections and iteration closure evidence; unchanged.
- `elvenforge.method.flows` / `method.contracts`: `FlowManifest`, `FlowMap` and `ContractDocument` keep slice validation/construction/transition design mappings; UC04/UC05 TBDs remain by EP-005.

### Data elements

- `ProcessStatus` is derived on read from `StateDocument` (`currentStep`, `pendingSteps`, `approvedSteps`), `ArtifactIndex` and `DomainPaths` (registered domains); no new state key or persisted view is introduced (I47, AD-023).
- `ApprovalEvidence` is derived on read from `StateDocument.approvals` and `JournalIndex.entries`; missing journal index is rebuilt or read from the directory, and no audit cache is persisted (I35, I48, AD-024).
- Slice upgrades reuse existing SSD/contracts/postconditions and retain 14 TBD contract texts in UC04/UC05 from EP-005; no contract identifier changes (AD-025).
- `{artifacts_root}/{domain}/state.yaml` keeps the E5 shape; no new keys or iteration folders are introduced.

### Connectors

- CLI/adapter -> `PhaseDriver` query operations over `DomainPaths`, `StateDocument`, `ArtifactIndex`, `JournalIndex` and `ApprovalRegistry`; slice full-design flows reuse existing `PhaseDriver`, `CheckEngine`, `ApprovalRegistry`, `Installation` and `LedgerDocument` connectors; no network or database. Authoritative overview: [elvenforge.packageDiagram](../../Logical%20View/elvenforge.packageDiagram.plantuml); E6 updates the 6 package diagrams without new packages or edges (21 packages, 48 edges).

## 4+1 Views

### Use Case View

E6 adds 2 new SSDs (UC17 3 scenarios, UC18 3 scenarios = 6 scenarios) and 2 Operation Contracts (18 postconditions), bringing the domain to 18 SSDs, 18 contract files and 206 postconditions (14 with TBD EP-005 text in UC04/UC05). Upgraded slices reuse their existing SSDs and contracts. E6 adds 20 DSDs (14 upgrade scenarios + 6 for UC17/UC18) and 8 UCRs (UC10, UC03, UC01, UC04, UC15, UC05, UC17, UC18) covering 78/78 postconditions with 103 embedded SVGs. All 18 UCs have UCRs at full level; coverage 18/18.

### Logical View

E6 updates the 6 master package diagrams to revision E6 (no new packages or edges; 21 packages, 48 edges), updates the E6 transition map (20 scenarios, 78/78 postconditions assigned, 0 TBD; Operation Name Registry with all E6 UCs; 10 design operations NEW in E6), updates `orchestration.phases` class diagram with 10 E6 PhaseDriver operations, adds 20 DSDs and creates no new class or package. Logical view reaches 25 classifiers in 11 class diagrams and 58 DSDs; `design-consistency.ps1` errors=0 warnings=0 dcds=25 dsds=58. Links: [E6 transition map](../../Logical%20View/06%20E6%20domain-to-design-transition.md), [UCR upgraded/new list](../../Use%20Case%20Realization).

### Development View

No production code changes. E6 adds declarative documentation and DSD/UCR traceability; validation uses `design-consistency.ps1` (0 errors, 0 warnings, dcds=25, dsds=58), PlantUML `-checkonly`, `export-plantuml-svg.ps1` (75/75 SVG), `validate_step` and `check_parity.py`.

### Process View

Two new process views: [Process Status Query](../Process%20Views/Process%20Status%20Query.md) and [Approval Evidence Query](../Process%20Views/Approval%20Evidence%20Query.md). The six upgraded slices keep their existing process views from E1-E5. Each process view owns its single PlantUML diagram; the SW Architecture Document links them from 4.4 and does not repeat them (18 process views total).

### Physical View

No deployment diagram in E6 (Deployment View remains `not_started`). Local-first execution; `.agents` submodule git pinned by `MethodRevision`; domain under `.agents/openspec/artifacts/elven-forge/`; session pins under `.atl/sessions`; exported SVGs live under `.agents/out/openspec/artifacts/elven-forge/...` (75 SVGs, committed in the submodule); host `out/` keeps host-domain exports only; Windows/Linux and paths with spaces/accents supported; EP-012 defers executable status/evidence query/report tooling.

## Style and Pattern

E6 keeps layered packages with inward dependencies and declarative manifest-driven engines. Pattern candidates realized for E6 hotspots: Facade for the read-only query surface (`PhaseDriver.inspectProcessStatus`/`getApprovalEvidence` over state, approvals and journal, D25/D26), Query Object/Projection for derived `ProcessStatus`/`ApprovalEvidence` result payloads (D25/D26) and Special Case for `activeDomainRequired(registeredDomains)` (D25). Rejected: persisting a duplicate status view or audit cache, reconstructing approval history from memory, reopening/rewriting closed slice contracts during upgrades and double-counting upgrades in the cumulative average.

## MVC and Presentation Architecture

No graphical UI. The presentation boundary remains `AdapterSurface` (OpenCode reference) mapping commands, skills and subagents to orchestration; E6 status and approval-evidence queries are exposed through `PhaseDriver` and the adapter without adding a UI layer or moving domain rules into it. Model: state, journal, schema, derived indexes, ledger, installation and derived `ProcessStatus`/`ApprovalEvidence` projections; Controller: `PhaseDriver`. Decisions: D10, D25, D26, D27 (AD-007, AD-023, AD-024, AD-025).

## Package Principles

Layers remain `adapters -> orchestration -> execution -> method -> storage` with dependencies inward only, acyclic; `storage` depends on no external layer. E6 adds no package and no edge; the 6 package diagrams remain at 21 packages and 48 edges. Adapters may depend on orchestration and method; they may not depend on execution or storage. Forbidden dependencies remain any edge against inward direction or cycles.

## Quality Attributes and Scenarios

| Scenario | Stimulus | Response | Measure |
| :--- | :--- | :--- | :--- |
| Drv-22 read-only process status query | Inspect status with resolved active domain, several domains or ambiguous active domain | Returns `processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)` or `activeDomainRequired(registeredDomains)`; no state, journal, artifacts or selection mutated | 0 mutations; 0 reads of non-active domain memory |
| Drv-23 consultable approval evidence | Query approval evidence with approvals, without approvals or with missing JournalIndex | Returns `approvalEvidence(approvals, journalEntries)` from stored approvals and journal (rebuilding/reading index if absent); empty approvals without error | 100% approvals with phase/step/token/date; 0 memory reconstructions or mutations |
| Drv-24 slice-to-full upgrade | Elevate six existing slices to full design documentation | Adds DSD/UCR/transition traceability preserving SSD, contract identifiers/postconditions and EP-005 TBDs; 18/18 UCs full | 0 contract ids/postconditions changed or TBD dropped; 18/18 UCs with UCR |
| E6 coverage completion | E6 scope S1-S8 completed | 18/18 UCs covered at full level; E6 map 78/78 assigned; UCR 78/78 | Coverage report updated at closure; no UCs deferred |

## Risks, Trade-offs and Technical Debt

| Risk | Type | Mitigation |
| :--- | :--- | :--- |
| EP-012 executable status/approval-evidence query/report tooling missing | Technical debt | Read-only queries are orchestrator procedure; EP-012 tracks tooling |
| EP-005 construction/transition manifests missing | Technical debt / scope | UC04/UC05 full docs preserve TBD markers and frontier scenarios (D27, I42, I43) |
| EP-010 publication/tag automation and release governance missing | Technical debt | Publication gate modeled; EP-010 tracks automation/governance |
| EP-011 adapter descriptor and conformance checker missing | Technical debt | AdapterSurface porting modeled; EP-011 tracks tooling |
| EP-001 path containment not enforced | Under-engineering / security | Deferred; remains open for E7+ |
| EP-002 placeholders for per-instance artifacts | Technical debt | Explicit `--file`; remains open for E7+ |
| EP-003 state structural validation | Under-engineering / reliability | Known-fields parser; remains open for E7+ |
| EP-004 aggregate batch hash | Trade-off / audit | Journal evidence plus hashes when present; remains open for E7+ |
| EP-006 strict all-or-nothing batch atomicity | Trade-off / reliability | Idempotent batch retry (D07, D14); remains open |
| EP-007 router structural validation | Under-engineering / usability | Unique entry and active schema required on registration (D13); remains open for E7+ |
| EP-008 stack detection profiles | Under-engineering / bootstrap | Unknown stack rejects without partial writes (D15); remains open for E7+ |
| EP-009 executable recovery/step-resolution helper missing | Technical debt | Recovery/step resolution remain orchestrator procedures; remains open for E7+ |
| Glossary not persisted | Documentation debt | Terms follow Domain Model/Semantics; create on demand (step 0) |
| Steps 8/9A/9B have no declared step checks | Process debt | Manual checks + design-consistency.ps1; declare checks later |
| Deployment View not started | Scope | Physical view textual only; diagram in a later phase |

## Validation and Evolution Plan

- Step 13 validation: `validate_step --phase elaboration --step 13` (SW Architecture Document headings/patterns/links; Design Decisions headings/columns/registry D01-D27; Process Views folder profile with 18 files each with exactly 1 PlantUML block; Architecture Delta folder profile with E1-E6 files and no PlantUML).
- Process view diagrams checked with `plantuml.jar -checkonly` (2/2 new E6; 18/18 total).
- Logical view: `design-consistency.ps1` errors=0 warnings=0 dcds=25 dsds=58 source=no; `validate_step --step 10` ok on all 8 E6 UCRs; `export-plantuml-svg.ps1` exported=75 failed=0.
- Evolution: coverage is complete at 18/18 full UCs; the next step 19 phase-close evaluation remains subject to explicit navigator approval. Address EP-001..EP-012; create Glossary on demand; declare checks for steps 8/9A/9B; produce Deployment View and metrics baseline in later phases.
- This delta is immutable; current state lives in the SW Architecture Document and decisions in `Design Decisions.md`.

## Traceability

| Requirement / decision | Views | Decisions | Evidence |
| :--- | :--- | :--- | :--- |
| S1 / UC17 Consultar el estado del proceso | Use Case, Logical, Process | D25 | [UCR UC17](../../Use%20Case%20Realization/UCR%20UC17%20Consultar%20el%20estado%20del%20proceso.md), DSD UC17 S1-S3, [Process Status Query](../Process%20Views/Process%20Status%20Query.md) |
| S2 / UC18 Consultar la evidencia de aprobaciones | Use Case, Logical, Process | D26 | [UCR UC18](../../Use%20Case%20Realization/UCR%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md), DSD UC18 S1-S3, [Approval Evidence Query](../Process%20Views/Approval%20Evidence%20Query.md) |
| S3-S8 / Slice-to-full upgrades (UC10, UC03, UC01, UC04, UC15, UC05) | Use Case, Logical, Process | D27 | UCR UC10/UC03/UC01/UC04/UC15/UC05, 14 DSDs, existing process views preserved, [E6 transition map](../../Logical%20View/06%20E6%20domain-to-design-transition.md) |
| Drv-22 process status query | Process, Logical | D25 | [Process Status Query](../Process%20Views/Process%20Status%20Query.md), I25, I30, I47, AD-023, VP-009, EP-012 |
| Drv-23 approval evidence query | Process, Logical | D26 | [Approval Evidence Query](../Process%20Views/Approval%20Evidence%20Query.md), I5, I14, I35, I48, AD-024, VP-009, EP-012 |
| Drv-24 slice-to-full upgrade | Use Case, Logical | D27 | 6 upgraded UCRs, 14 DSDs, I8, I42, I43, AD-025, EP-005 |
| E6 postconditions | Logical, Use Case | D25, D26, D27 | [E6 transition map](../../Logical%20View/06%20E6%20domain-to-design-transition.md) (78/78 Assigned), E6 UCRs (78/78) |
