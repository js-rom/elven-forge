# E2 Architecture Delta (Domain management, inception lifecycle and project bootstrap)

> Un fichero por iteracion bajo `Deltas/`. Se crea una vez y nunca se edita en una iteracion posterior. El estado actual vive en el SW Architecture Document; las decisiones en `Design Decisions.md`.

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [Process Views](../Process%20Views)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E2 | 2026-12-17 | Iteration delta created: scope S1-S3, D13-D15, 3 process views and validation evidence. | js-rom |

## Scope and Architecture Drivers

E2 is the second elaboration iteration. After the E1 phase-close check showed 4/18 UCs covered, the navigator limited E2 to the top three pending ranking items: S1 UC08 Gestionar los dominios del repositorio and S2 UC02 Ejecutar la fase de inception as full cases (SSD, contracts, DSD and UCR), and S3 UC01 Iniciar un proyecto UP as a slice (SSD and contracts, no DSD/UCR). Expected coverage after E2 is 7/18 UCs; the remaining 11 use cases are deferred to E3+. Tailoring remains: steps 5, 11, 12, 14A-14D, 15 and 16 out of scope; no production code changes.

Drivers added in E2 (see [Architectural Analysis](../../../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)): Drv-10 explicit domain registry and unambiguous active-domain selection; Drv-11 inception batch closure integrity; Drv-12 deterministic project bootstrap. E1 drivers Drv-01..Drv-09 remain active.

## Significant Decisions and Rationale

D13-D15 added in [Design Decisions](../Design%20Decisions.md), implementing AD-011..AD-013:

| Decision | Title | AD refs |
| :--- | :--- | :--- |
| D13 | Explicit domain registry and session-scoped active-domain selection | AD-011 |
| D14 | Inception closes only after a verified persisted batch | AD-012 |
| D15 | Deterministic project bootstrap before the first step | AD-013 |

No supersessions or retired decisions in E2.

## Architecture Overview

### Processing elements

- `elvenforge.orchestration.phases`: `PhaseDriver` adds `startProject`, `startInception`, `persistBatch`, `closeInception` and `resolveCurrentStep` (NEW in E2) and coordinates the inception lifecycle and bootstrap.
- `elvenforge.execution.paths`: `DomainPaths` adds registration, listing, active-domain selection, resolution precedence and validation operations (NEW in E2); `SessionPin` keeps one active domain per session.
- `elvenforge.execution.validation`: `CheckEngine` is added as a new class (NEW in E2) with `validateArtifact`, `locateArtifact` and `applyChecks`; no new package is introduced.
- `elvenforge.storage.conventions`: `StateDocument` adds `startIteration`/`completeIteration`; `LedgerDocument` adds `registerIteration` (NEW in E2).

### Data elements

- Router entries (`configPath` per domain), domain config (`schema`, `artifacts_root`) and session pins under `.atl/sessions` make domain resolution explicit (I25-I27).
- `state.yaml` and the inception batch records keep the iteration lifecycle; `JournalRecord` records `incompleteBatch` evidence when a batch is not complete (I12, I13, I14, I28).

### Connectors

- CLI/adapter -> `PhaseDriver` or `DomainPaths`; git submodule distribution unchanged. Authoritative overview: [elvenforge.packageDiagram](../../Logical%20View/elvenforge.packageDiagram.plantuml); the execution layer diagram now includes `execution.* ..> storage.conventions`, closing the E1 documentation debt.

## 4+1 Views

### Use Case View

E2 adds 3 SSDs (UC08 5 scenarios, UC02 4 scenarios, UC01 3 scenarios), 3 Operation Contracts files (13 scenario-tied sections, 44 postconditions), 9 DSD (UC08 S1-S5, UC02 S1-S4) and 2 UCR (UC08 and UC02) with 33/33 postconditions checked and 44 embedded SVGs. UC01 remains a slice with SSD and contracts only; E1 UCRs remain current.

### Logical View

E2 revises the 6 master package diagrams to revision E2, adds execution.* -> storage.conventions edges, adds 9 DSD and 4 class diagram deltas (including the new `elvenforge.execution.validation` class diagram with `CheckEngine`), and updates the 9A transition map with section 7 (21 design operations NEW in E2). Links: [E2 transition map](../../Logical%20View/02%20E2%20domain-to-design-transition.md), [UCR UC08](../../Use%20Case%20Realization/UCR%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md), [UCR UC02](../../Use%20Case%20Realization/UCR%20UC02%20Ejecutar%20la%20fase%20de%20inception.md).

### Development View

No production code changes. E2 adds declarative documentation only; validation uses `design-consistency.ps1`, PlantUML `-checkonly`, `validate_step` and `check_parity.py`. `elvenforge.execution.validation` class diagram is new documentation for the existing validation package.

### Process View

Three new process views: [Domain Management](../Process%20Views/Domain%20Management.md), [Inception Execution](../Process%20Views/Inception%20Execution.md) and [Project Bootstrap](../Process%20Views/Project%20Bootstrap.md). Each owns its single PlantUML diagram; SW Architecture Document links them from 4.4 and does not repeat them.

### Physical View

No deployment diagram in E2 (Deployment View remains `not_started`). Local-first execution; `.agents` submodule; domain under `.agents/openspec/artifacts/elven-forge/`; session pins under `.atl/sessions`; exported SVGs live under `.agents/out/openspec/artifacts/elven-forge/...` (32 SVGs, committed in the submodule); host `out/` keeps host-domain exports only; Windows/Linux and paths with spaces/accents supported.

## Style and Pattern

E2 keeps layered packages with inward dependencies and declarative manifest-driven engines. Pattern candidates selected for E2 hotspots: Chain of Responsibility for domain-resolution precedence (D13), State for guarded iteration closure (D14), Strategy for schema/seed lookup (D15). Rejected: auto-selecting a domain when several are active, lazy state initialization on first approved step, and closing inception with warnings for missing artifacts.

## MVC and Presentation Architecture

No graphical UI. The presentation boundary remains `AdapterSurface` (OpenCode reference) mapping commands, skills and subagents to orchestration; E2 domain selection and project start are exposed through the adapter without adding a UI layer or moving domain rules into it. Decisions: D10, D13, D15.

## Package Principles

Layers remain `adapters -> orchestration -> execution -> method -> storage` with dependencies inward only, acyclic; `storage` depends on no external layer. E2 adds no package; the new `CheckEngine` document is inside the existing `elvenforge.execution.validation` package. The E1 documentation gap is closed: `elvenforge.execution.packageDiagram` now declares `execution.gates`, `execution.validation` and `execution.indexing` dependencies on `storage.conventions`. Forbidden dependencies remain any edge against inward direction or cycles.

## Quality Attributes and Scenarios

| Scenario | Stimulus | Response | Measure |
| :--- | :--- | :--- | :--- |
| Drv-10 explicit domain selection | Several active domains without selection or an unknown session pin | `activeDomainRequired` or `unknownSessionBinding` without fallback | 0 silent domain selections or cross-domain writes |
| Drv-11 inception batch closure | Inception batch with a failed artifact | Failed artifact stays `approved`; `verifyBatch` reports `pendingArtifacts`; `closeInception` is blocked | 0 closed inception iterations with approved artifacts outside `persisted` |
| Drv-12 deterministic bootstrap | `startProject` on a duplicate domain or undetected stack | Rejection with no router, seed or state changes | 0 projects started with duplicate entry, uninitialized state or partial seed |
| F-04/F-05 coverage advance | E2 scope S1-S3 completed | 7/18 UCs covered (4 E1 + 3 E2); 44/44 E2 postconditions assigned; 33/33 UCR postconditions verified | Coverage report updated at closure; remaining 11 UCs deferred to E3+ |

## Risks, Trade-offs and Technical Debt

| Risk | Type | Mitigation |
| :--- | :--- | :--- |
| EP-007 router structural validation missing (duplicate/malformed entries) | Under-engineering / usability | Unique entry and active schema validated on registration (D13, I26, I27); EP-007 remains open for E3+ |
| EP-008 stack detection profiles limited | Under-engineering / bootstrap | Unknown stack rejects without partial writes (D15); EP-008 remains open for E3+ |
| EP-001 path containment not enforced | Under-engineering / security | Deferred from E2 due reduced scope; remains open for E3+ |
| EP-002 placeholders for per-instance artifacts | Technical debt | Explicit `--file`; remains open for E3+ |
| EP-003 state structural validation | Under-engineering / reliability | Known-fields parser; remains open for E3+ |
| EP-004 aggregate batch hash | Trade-off / audit | Journal evidence plus hashes when present; remains open for E3+ |
| EP-005 construction/transition manifests | Technical debt / scope | UC04/UC05 deferred to E3+ |
| EP-006 strict all-or-nothing batch atomicity | Trade-off / reliability | Idempotent batch retry (D07, D14); remains open |
| 11 use cases deferred after E2 scope correction | Scope / coverage risk | E3+ must cover UC04, UC05, UC07, UC09, UC12, UC13, UC14, UC15, UC16, UC17 and UC18 to reach 18/18 before phase close (UC01 is covered in E2) |
| Glossary not persisted | Documentation debt | Terms follow Domain Model/Semantics; create on demand (step 0) |
| Steps 8/9A/9B have no declared step checks | Process debt | Manual checks + design-consistency.ps1; declare checks later |
| Deployment View not started | Scope | Physical view textual only; diagram in a later phase |

## Validation and Evolution Plan

- Step 13 validation: `validate_step --phase elaboration --step 13` (SW Architecture Document headings/patterns/links; Design Decisions headings/columns/registry D01-D15; Process Views folder profile with 4 E1 + 3 E2 files each with exactly 1 PlantUML block; Architecture Delta folder profile with E1 and E2 files and no PlantUML).
- Process view diagrams checked with `plantuml.jar -checkonly` (3/3 new E2; 7/7 total).
- Logical view: `design-consistency.ps1` errors=0 warnings=0 dcds=21 dsds=17 source=no; `validate_step --step 10` ok on both E2 UCRs; `export-plantuml-svg.ps1` exported=32 failed=0.
- Evolution: E3+ covers the remaining 11 UCs to reach 18/18 and then requests phase close (step 19); address EP-007, EP-008 and EP-001..EP-006; create Glossary on demand; declare checks for steps 8/9A/9B.
- This delta is immutable; current state lives in the SW Architecture Document and decisions in `Design Decisions.md`.

## Traceability

| Requirement / decision | Views | Decisions | Evidence |
| :--- | :--- | :--- | :--- |
| S1 / UC08 Gestionar los dominios del repositorio | Use Case, Logical, Process | D01, D02, D13 | `UCR UC08`, DSD UC08 S1-S5, `Domain Management` |
| S2 / UC02 Ejecutar la fase de inception | Use Case, Logical, Process | D05, D07, D11, D14 | `UCR UC02`, DSD UC02 S1-S4, `Inception Execution` |
| S3 / UC01 Iniciar un proyecto UP | Use Case, Logical, Process | D01, D13, D15 | `SSD UC01`, `Project Bootstrap` |
| Drv-10 explicit domain selection | Process, Logical | D13 | `Domain Management`, I25-I27 |
| Drv-11 inception batch closure | Process, Logical | D14 | `Inception Execution`, EP-006 |
| Drv-12 deterministic bootstrap | Process, Logical | D15 | `Project Bootstrap`, EP-008 |
| E2 postconditions | Logical, Use Case | D13, D14, D15 | E2 transition map (44/44), UCR UC08/UC02 (33/33) |
