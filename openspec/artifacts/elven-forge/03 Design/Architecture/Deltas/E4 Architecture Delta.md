# E4 Architecture Delta (Flow extension, method parity and revision-pinned installation)

> Un fichero por iteracion bajo `Deltas/`. Se crea una vez y nunca se edita en una iteracion posterior. El estado actual vive en el SW Architecture Document; las decisiones en `Design Decisions.md`.

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [Process Views](../Process%20Views)
- [E4 Plan](../../../08%20Project%20Management/04%20E4%20Plan.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E4 | 2026-12-17 | Iteration delta created: scope S1-S3, D19-D21, 3 process views and validation evidence. | js-rom |

## Scope and Architecture Drivers

E4 is the fourth elaboration iteration. After E3 covered 10/18 UCs, the navigator selected the next three pending ranking items: S1 UC12 Extender el flujo as a full case (SSD, contracts, DSD and UCR), S2 UC14 Verificar la paridad del metodo as a full case (SSD, contracts, DSD and UCR) and S3 UC15 Instalar y actualizar el framework as a slice (SSD and contracts, no DSD/UCR). Expected coverage after E4 is 13/18 UCs; the remaining 5 use cases (UC05, UC13, UC16, UC17, UC18) are deferred to E5+. Tailoring remains: steps 5, 6, 11, 12, 14A-14D, 15 and 16 out of scope; no production code changes. The E4 timebox is derived from the calibrated task-hour estimate (2 working days: 2026-12-17 to 2026-12-18).

Drivers added in E4 (see [Architectural Analysis](../../../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)): Drv-16 declarative flow extension with aligned map, manifest and contracts; Drv-17 method parity separating content errors from format warnings; Drv-18 revision-pinned installation and update without artifact rewrites. E1-E3 drivers Drv-01..Drv-15 remain active.

## Significant Decisions and Rationale

D19-D21 added in [Design Decisions](../Design%20Decisions.md), implementing AD-017..AD-019:

| Decision | Title | AD refs |
| :--- | :--- | :--- |
| D19 | Declarative, parity-gated flow extension | AD-017 |
| D20 | Read-only parity separating content errors from format warnings | AD-018 |
| D21 | Revision-pinned installation and update with explicit mismatch reporting | AD-019 |

No supersessions or retired decisions in E4.

## Architecture Overview

### Processing elements

- `elvenforge.orchestration.phases`: `PhaseDriver` adds E4 operations `extendFlow(phase, extension)`, `validateStepContract(step, contract)` and `validateSkillOrRubric(extension)` (NEW in E4); it delegates manifest validation to `FlowManifest`, artifact-id checks to `SchemaCatalog` and parity to `ParityChecker`.
- `elvenforge.method.flows`: `FlowMap` (NEW in E4) captures the readable phase map (`phase`, `stepIds`) and stays aligned with `FlowManifest`; `FlowManifest` adds `validateExtension(phase, extension)` and `compareMapAndManifest(phase)` (NEW in E4), plus the existing `FlowManifest` routes, gates, checks and budgets.
- `elvenforge.execution.parity`: existing execution layer gains `ParityChecker` (NEW in E4 class), owning `checkParity()`, `checkFlowParity(phase)`, `compareSchemaMirror()` and `compareFlowParity()` as read-only checks returning findings by path and kind.
- `elvenforge.execution.paths`: `DomainPaths` adds `seedMirrorPath(schema)` (NEW in E4); `Installation` (NEW in E4 class) adds `installFramework(revision)`, `updateFramework(revision)` and `verifyInstallation()`, pinning an `installedRevision`/`declaredRevision` outside domain artifacts; `SessionPin` is unchanged.
- `elvenforge.storage.schema`: `SchemaCatalog` supplies `templateFor`/artifact ids for extension checks and the method seed for installation; `storage.conventions` records remain untouched by parity, extension rejection and install/update.

### Data elements

- `FlowMap` and `FlowManifest` are two aligned views of a phase (step ids, gates); E4 extension validation checks required contract sections, produced artifact ids against the active Schema and map/manifest parity (I36, I37; AD-017).
- `ParityCheck` results carry `ParityFinding` items with path and kind (`missing`, `content`, `format`); missing/content fail parity and only EOL/BOM warnings pass without blocking (I38, I39; VP-007; AD-018).
- `Installation` stores `path`, `installedRevision`, `declaredRevision` and `status` and references one `MethodRevision`; domain artifacts in `{artifacts_root}/{path}` are never rewritten by install/update (I40, I41; AD-019).
- `{artifacts_root}/{domain}/state.yaml` keeps the evolving state shape from E3; no new state keys are required by E4 (`Installation` is project-level metadata outside domain artifacts).

### Connectors

- CLI/adapter -> `PhaseDriver` for flow extension, -> `ParityChecker` for read-only parity and -> `Installation` for install/update/verify; `SchemaCatalog` and `DomainPaths` resolve schema seed and installation paths; file system persists artifacts, journal and ledger; no network or database. Authoritative overview: [elvenforge.packageDiagram](../../Logical%20View/elvenforge.packageDiagram.plantuml); E4 updates the 6 package diagrams without new packages and adds `orchestration.phases ..> execution.parity` and `orchestration.phases ..> storage.schema`.

## 4+1 Views

### Use Case View

E4 adds 3 SSDs (UC12 4 scenarios, UC14 3 scenarios, UC15 4 scenarios = 11 scenarios), 3 Operation Contracts files (32 postconditions, all Assigned, 0 TBD), 7 DSD (UC12 S1-S4, UC14 S1-S3) and 2 UCR (UC12 and UC14) with 22/22 postconditions checked and 39 embedded SVGs. UC15 remains a slice with SSD and contracts only. Coverage after E4: 13/18 UCs; 5 deferred to E5+.

### Logical View

E4 updates the 6 master package diagrams to revision E4 (no new packages; 21 packages, 45 edges; adds `orchestration.phases -> execution.parity` and `orchestration.phases -> storage.schema`), creates the `execution.parity` class diagram with `ParityChecker` (NEW in E4), updates `orchestration.phases`, `method.flows` and `execution.paths` class diagrams with `FlowMap`, `Installation` and 13 NEW in E4 operations, adds 7 DSD (UC12 S1-S4, UC14 S1-S3) and updates the [E4 transition map](../../Logical%20View/04%20E4%20domain-to-design-transition.md) (32/32 postconditions assigned, 0 TBD; Operation Name Registry 5 rows; 13 design operations NEW in E4). Logical view reaches 24 classifiers in 10 class diagrams and 31 DSDs. Links: [E4 transition map](../../Logical%20View/04%20E4%20domain-to-design-transition.md), [UCR UC12](../../Use%20Case%20Realization/UCR%20UC12%20Extender%20el%20flujo.md), [UCR UC14](../../Use%20Case%20Realization/UCR%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md).

### Development View

No production code changes. E4 adds declarative documentation only; validation uses `design-consistency.ps1` (errors=0, warnings=0, dcds=24, dsds=31), PlantUML `-checkonly`, `export-plantuml-svg.ps1` (47/47 SVG), `validate_step` and `check_parity.py`.

### Process View

Three new process views: [Flow Extension](../Process%20Views/Flow%20Extension.md), [Method Parity](../Process%20Views/Method%20Parity.md) and [Installation and Update](../Process%20Views/Installation%20and%20Update.md). Each owns its single PlantUML diagram; the SW Architecture Document links them from 4.4 and does not repeat them.

### Physical View

No deployment diagram in E4 (Deployment View remains `not_started`). Local-first execution; `.agents` submodule git pinned by `MethodRevision`; domain under `.agents/openspec/artifacts/elven-forge/`; session pins under `.atl/sessions`; exported SVGs live under `.agents/out/openspec/artifacts/elven-forge/...` (47 SVGs, committed in the submodule); host `out/` keeps host-domain exports only; Windows/Linux and paths with spaces/accents supported; EP-010 defers install/update automation and release governance.

## Style and Pattern

E4 keeps layered packages with inward dependencies and declarative manifest-driven engines. Pattern candidates realized for E4 hotspots: Strategy for parity scopes (`ParityChecker.checkParity` with `compareSchemaMirror`/`compareFlowParity`, D20), Memento for the revision pin (`Installation` referencing `MethodRevision`, D21) and Chain of Responsibility for ordered extension validation (`PhaseDriver.extendFlow` delegating manifest, schema and parity checks, D19). Rejected: treating EOL/BOM differences as parity errors (D20), allowing map/manifest drift (D19), and rewriting artifacts or silently resolving revision mismatch on update (D21).

## MVC and Presentation Architecture

No graphical UI. The presentation boundary remains `AdapterSurface` (OpenCode reference) mapping commands, skills and subagents to orchestration; E4 flow extension, parity and install/update are exposed through the adapter without adding a UI layer or moving domain rules into it. Model: state, journal, schema, derived indexes, ledger and installation records; Controller: `PhaseDriver`. Decisions: D10, D19, D20, D21 (AD-007, AD-017, AD-018, AD-019).

## Package Principles

Layers remain `adapters -> orchestration -> execution -> method -> storage` with dependencies inward only, acyclic; `storage` depends on no external layer. E4 adds no package; the E4 package diagrams add `orchestration.phases -> execution.parity` and `orchestration.phases -> storage.schema` for flow extension and parity validation (inward, no cycle). Forbidden dependencies remain any edge against inward direction or cycles. Existing resolutions `execution.* -> storage.conventions` and E3 `orchestration.phases -> execution.indexing` remain in force.

## Quality Attributes and Scenarios

| Scenario | Stimulus | Response | Measure |
| :--- | :--- | :--- | :--- |
| Drv-16 declarative flow extension | Adding a step/skill/rubric with incomplete contract, unknown artifact id or map/manifest mismatch | Rejects with `flowParityMismatch` or `invalidStepContract` without partial state; valid extension returns `flowExtended` with green parity | 0 extensions with mismatched ids/gates or unknown artifact ids; 0 code changes per extension |
| Drv-17 method parity | Host/schema mirror missing or content-different; flow docs misaligned; only EOL/BOM differs | Missing/content return `parityFailed(errors)` by path/kind; format-only returns `parityPassedWithWarnings`; read-only | 0 content differences reported as warnings; 0 format warnings blocking parity |
| Drv-18 revision-pinned install/update | Install at a MethodRevision, update to another, verify installed vs declared | Install/update pin the revision without rewriting domain artifacts; verify returns `installationConsistent` or `installationMismatch` | 0 artifacts rewritten during install/update; 0 silent revision mismatches |
| E4 coverage advance | E4 scope S1-S3 completed | 13/18 UCs covered (4 E1 + 3 E2 + 3 E3 + 3 E4); E4 postconditions 32/32 assigned; UCR 22/22 | Coverage report updated at closure; remaining 5 UCs deferred to E5+ |

## Risks, Trade-offs and Technical Debt

| Risk | Type | Mitigation |
| :--- | :--- | :--- |
| EP-010 extension scaffolding and install/update automation plus version governance missing | Technical debt | Extension remains declarative manual editing validated by parity; `Installation` documents the pin; EP-010 tracks automation and release governance |
| EP-001 path containment not enforced | Under-engineering / security | Deferred; remains open for E5+ |
| EP-002 placeholders for per-instance artifacts | Technical debt | Explicit `--file`; remains open for E5+ |
| EP-003 state structural validation | Under-engineering / reliability | Known-fields parser; remains open for E5+ |
| EP-004 aggregate batch hash | Trade-off / audit | Journal evidence plus hashes when present; remains open for E5+ |
| EP-005 construction/transition manifests missing | Technical debt / scope | UC04 slice documents `constructionNotAvailable` and TBD contracts (D18, I31); remains open for construction phase |
| EP-006 strict all-or-nothing batch atomicity | Trade-off / reliability | Idempotent batch retry (D07, D14); flow extension rejects before applying; remains open |
| EP-007 router structural validation | Under-engineering / usability | Unique entry and active schema required on registration (D13); remains open for E5+ |
| EP-008 stack detection profiles | Under-engineering / bootstrap | Unknown stack rejects without partial writes (D15); remains open for E5+ |
| EP-009 executable recovery and step-resolution helper missing | Technical debt | Recovery/step resolution remain orchestrator procedures (D16, D17); remains open for E5+ |
| 5 use cases deferred after E4 scope | Scope / coverage risk | E5+ must cover UC05, UC13, UC16, UC17, UC18 to reach 18/18 before phase close |
| Glossary not persisted | Documentation debt | Terms follow Domain Model/Semantics; create on demand (step 0) |
| Steps 8/9A/9B have no declared step checks | Process debt | Manual checks + design-consistency.ps1; declare checks later |
| Deployment View not started | Scope | Physical view textual only; diagram in a later phase |

## Validation and Evolution Plan

- Step 13 validation: `validate_step --phase elaboration --step 13` (SW Architecture Document headings/patterns/links; Design Decisions headings/columns/registry D01-D21; Process Views folder profile with 13 files each with exactly 1 PlantUML block; Architecture Delta folder profile with E1, E2, E3 and E4 files and no PlantUML).
- Process view diagrams checked with `plantuml.jar -checkonly` (3/3 new E4; 13/13 total).
- Logical view: `design-consistency.ps1` errors=0 warnings=0 dcds=24 dsds=31 source=no; `validate_step --step 10` ok on both E4 UCRs; `export-plantuml-svg.ps1` exported=47 failed=0.
- Evolution: E5+ covers the remaining 5 UCs (UC05, UC13, UC16, UC17, UC18) to reach 18/18 and then requests phase close (step 19); address EP-001..EP-010; create Glossary on demand; declare checks for steps 8/9A/9B.
- This delta is immutable; current state lives in the SW Architecture Document and decisions in `Design Decisions.md`.

## Traceability

| Requirement / decision | Views | Decisions | Evidence |
| :--- | :--- | :--- | :--- |
| S1 / UC12 Extender el flujo | Use Case, Logical, Process | D19 | [UCR UC12](../../Use%20Case%20Realization/UCR%20UC12%20Extender%20el%20flujo.md), DSD UC12 S1-S4, [Flow Extension](../Process%20Views/Flow%20Extension.md) |
| S2 / UC14 Verificar la paridad del método | Use Case, Logical, Process | D20 | [UCR UC14](../../Use%20Case%20Realization/UCR%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md), DSD UC14 S1-S3, [Method Parity](../Process%20Views/Method%20Parity.md) |
| S3 / UC15 Instalar y actualizar el framework (slice) | Use Case, Logical, Process | D21 | SSD UC15, Operation Contracts UC15, [Installation and Update](../Process%20Views/Installation%20and%20Update.md) |
| Drv-16 declarative flow extension | Process, Logical | D19 | [Flow Extension](../Process%20Views/Flow%20Extension.md), I36-I37, AD-017, EP-010 |
| Drv-17 method parity | Process, Logical | D20 | [Method Parity](../Process%20Views/Method%20Parity.md), I38-I39, VP-007, AD-018 |
| Drv-18 revision-pinned install/update | Process, Logical, Physical | D21 | [Installation and Update](../Process%20Views/Installation%20and%20Update.md), I40-I41, AD-019, EP-010 |
| E4 postconditions | Logical, Use Case | D19, D20, D21 | [E4 transition map](../../Logical%20View/04%20E4%20domain-to-design-transition.md) (32/32 Assigned), UCR UC12/UC14 (22/22) |
