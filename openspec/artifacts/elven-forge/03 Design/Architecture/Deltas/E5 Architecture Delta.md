# E5 Architecture Delta (Transition boundary, CLI porting and publication gate)

> Un fichero por iteracion bajo `Deltas/`. Se crea una vez y nunca se edita en una iteracion posterior. El estado actual vive en el SW Architecture Document; las decisiones en `Design Decisions.md`.

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [Process Views](../Process%20Views)
- [E5 Plan](../../../08%20Project%20Management/04%20E5%20Plan.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E5 | 2026-12-17 | Iteration delta created: scope S1-S3, D22-D24, 3 process views and validation evidence. | js-rom |

## Scope and Architecture Drivers

E5 is the fifth elaboration iteration. After E4 covered 13/18 UCs, the navigator selected the next three pending ranking items: S1 UC05 Ejecutar la transicion as a slice (SSD and contracts with transition manifests TBD by EP-005, no DSD/UCR), S2 UC13 Portar el flujo a otro CLI as a full case (SSD, contracts, DSD and UCR) and S3 UC16 Publicar una version del framework as a full case (SSD, contracts, DSD and UCR). Expected coverage after E5 is 16/18 UCs; the remaining 2 use cases (UC17, UC18) are deferred to E6+. Tailoring remains: steps 5, 6, 11, 12, 14A-14D, 15 and 16 out of scope; no production code changes. The E5 timebox is 2 working days (2026-12-17 to 2026-12-18) derived from the calibrated 15.5 h task estimate, as recorded in the E5 Plan.

Drivers added in E5 (see [Architectural Analysis](../../../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)): Drv-19 explicit transition capability boundary with per-step approval and evidence; Drv-20 CLI porting verified against reference adapter contracts; Drv-21 publication gated by green parity, closed iteration and immutable tag. E1-E4 drivers Drv-01..Drv-18 remain active.

## Significant Decisions and Rationale

D22-D24 added in [Design Decisions](../Design%20Decisions.md), implementing AD-020..AD-022:

| Decision | Title | AD refs |
| :--- | :--- | :--- |
| D22 | Declarative transition capability boundary with per-step approval and evidence | AD-020 |
| D23 | CLI porting through AdapterSurface with contract conformance | AD-021 |
| D24 | Publication gated by green parity, closed iteration and immutable tag | AD-022 |

No supersessions or retired decisions in E5.

## Architecture Overview

### Processing elements

- `elvenforge.orchestration.phases`: `PhaseDriver` adds E5 operations `startTransition(domain)`, `verifyDeliveryStep(step, evidence)`, `closeTransition(domain)`, `checkTransitionManifest(phase)`, `publishVersion(tag)`, `verifyIterationClosed(iteration)` and `tagRevision(tag, revision)` (NEW in E5); transition v1 returns `transitionNotAvailable(phase)`, publication composes parity and ledger evidence.
- `elvenforge.adapters`: new class diagram `elvenforge.adapters.classDiagram` with `AdapterSurface` (NEW in E5 class) owning `portFlow(cli, surface)`, `describeCliSurface(cli, surface)`, `mapSurfaceToAdapter(cli, surface)` and `verifyAdapterContracts(adapter)`; it maps commands, skills and subagents and compares contracts against the reference adapter.
- `elvenforge.execution.parity`: `ParityChecker.checkParity` is reused unchanged by the publication gate with no new E5 operation.
- `elvenforge.storage.conventions`: `LedgerDocument.recordFor(iteration)`/`closeIteration(iteration)`, `StateDocument` working memory and `JournalRecord` supply iteration closure, transition working state and delivery evidence; no new class or state key is required in E5.
- `elvenforge.method.contracts` / `elvenforge.method.flows`: `ContractDocument`, `FlowManifest` and `FlowMap` provide reference step contracts and routes for portability checks; transition manifests remain absent in v1 (EP-005).

### Data elements

- `AdapterSurface` carries `cli`, `commands`, `skills` and `subagents` mappings and returns `flowPorted` or findings (`adapterSurfaceIncomplete`, `contractDivergence`) without mutating step contracts or domain artifacts (I23, I24, I44; AD-021).
- Transition state uses existing working memory and journal/ledger records: v1 returns `transitionNotAvailable(phase)` without `DeliveryStep`, `Approval`, `DeliveryRecord` or `JournalEntry`; in the planned path each `DeliveryStep` requires approval and evidence and `closure` leaves `DeliveryRecord` evidence (I42, I43; EP-005).
- `Publication`/tag is orchestrated by `PhaseDriver` over `ParityChecker` and `LedgerDocument` and references the current `MethodRevision` represented by `Installation`; green parity and closed iteration history are required, existing tags are immutable, and domain artifacts are never rewritten (I8, I39, I45, I46; VP-008; EP-010).
- `{artifacts_root}/{domain}/state.yaml` retains the E4 shape; no new state keys or iteration folders are introduced in E5.

### Connectors

- CLI/adapter surface -> `AdapterSurface.portFlow` (over `ContractDocument`, `FlowManifest`, `FlowMap`); adapter -> `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition` (transition boundary/TBD EP-005) and -> `PhaseDriver.publishVersion` (over `ParityChecker`, `LedgerDocument`, `Installation`); file system persists artifacts, journal and ledger; no network or database. Authoritative overview: [elvenforge.packageDiagram](../../Logical%20View/elvenforge.packageDiagram.plantuml); E5 updates the 6 package diagrams without new packages and adds `adapters -> method`, `adapters -> method.contracts` and `adapters -> method.flows`.

## 4+1 Views

### Use Case View

E5 adds 3 SSDs (UC05 2 scenarios, UC13 3 scenarios, UC16 4 scenarios = 9 scenarios), 3 Operation Contracts files (33 postconditions assigned in the transition map, 0 map TBD; 7 UC05 postcondition lines carry EP-005 TBD text), 7 DSD (UC13 S1-S3, UC16 S1-S4) and 2 UCR (UC13 and UC16) with 21/21 postconditions checked and 33 embedded SVGs. UC05 remains a slice with SSD and contracts only. Coverage after E5: 16/18 UCs; 2 deferred to E6+.

### Logical View

E5 updates the 6 master package diagrams to revision E5 (no new packages; 21 packages, 48 edges; adds `adapters -> method` in the root diagram and `adapters -> method.contracts/method.flows` in the adapters layer diagram), creates the `adapters` class diagram with `AdapterSurface` (NEW in E5 class), updates `orchestration.phases` with 11 NEW in E5 operations across `PhaseDriver`, adds 7 new DSD (UC13 S1-S3, UC16 S1-S4) and updates the [E5 transition map](../../Logical%20View/05%20E5%20domain-to-design-transition.md) (33/33 postconditions assigned, 0 TBD; Operation Name Registry 5 rows; 11 design operations NEW in E5). Logical view reaches 25 classifiers in 11 class diagrams and 38 DSDs. Links: [E5 transition map](../../Logical%20View/05%20E5%20domain-to-design-transition.md), [UCR UC13](../../Use%20Case%20Realization/UCR%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md), [UCR UC16](../../Use%20Case%20Realization/UCR%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md).

### Development View

No production code changes. E5 adds declarative documentation and one adapter class detail; validation uses `design-consistency.ps1` (errors=0, warnings=0, dcds=25, dsds=38), PlantUML `-checkonly`, `export-plantuml-svg.ps1` (55/55 SVG), `validate_step` and `check_parity.py`.

### Process View

Three new process views: [Transition Execution](../Process%20Views/Transition%20Execution.md), [CLI Porting](../Process%20Views/CLI%20Porting.md) and [Version Publication](../Process%20Views/Version%20Publication.md). Each owns its single PlantUML diagram; the SW Architecture Document links them from 4.4 and does not repeat them.

### Physical View

No deployment diagram in E5 (Deployment View remains `not_started`). Local-first execution; `.agents` submodule git pinned by `MethodRevision`; domain under `.agents/openspec/artifacts/elven-forge/`; session pins under `.atl/sessions`; exported SVGs live under `.agents/out/openspec/artifacts/elven-forge/...` (55 SVGs, committed in the submodule); host `out/` keeps host-domain exports only; Windows/Linux and paths with spaces/accents supported; EP-010 defers publication/tag automation and EP-011 adapter descriptor/tooling.

## Style and Pattern

E5 keeps layered packages with inward dependencies and declarative manifest-driven engines. Pattern candidates realized for E5 hotspots: Adapter for CLI porting (`AdapterSurface` mapping commands, skills and subagents against reference contracts, D23), Chain of Responsibility for the publication gate (`PhaseDriver.publishVersion` delegating parity, iteration-closure and tag checks, D24) and Special Case for `transitionNotAvailable(phase)` (D22). Rejected: running transition with placeholder delivery steps, changing step contracts per CLI, and publishing with non-green parity or rewriting existing tags.

## MVC and Presentation Architecture

No graphical UI. The presentation boundary remains `AdapterSurface` (OpenCode reference) mapping commands, skills and subagents to orchestration; in E5 it also models CLI porting as a first-class adapter class without adding a UI layer or moving domain rules into it. Transition and publication are orchestrated by `PhaseDriver`. Model: state, journal, schema, derived indexes, ledger, installation/publication tags; Controller: `PhaseDriver` and `AdapterSurface`. Decisions: D10, D22, D23, D24 (AD-007, AD-020, AD-021, AD-022).

## Package Principles

Layers remain `adapters -> orchestration -> execution -> method -> storage` with dependencies inward only, acyclic; `storage` depends on no external layer. E5 adds no package; the E5 package diagrams add `adapters -> method` and `adapters -> method.contracts/method.flows` for CLI contract conformance (inward, no cycle). Adapters may depend on orchestration and method; they may not depend on execution or storage. Forbidden dependencies remain any edge against inward direction or cycles.

## Quality Attributes and Scenarios

| Scenario | Stimulus | Response | Measure |
| :--- | :--- | :--- | :--- |
| Drv-19 transition capability boundary | `startTransition` without manifest or step contracts; planned delivery steps TBD | Returns `transitionNotAvailable(phase)` without offering steps or creating Approval/DeliveryRecord/JournalEntry; once declared, each DeliveryStep requires approval and evidence | 0 transition steps offered/approved without manifest/contracts; 0 recorded deliveries without per-step evidence |
| Drv-20 CLI porting conformance | CLI surface incomplete or contract divergence versus reference adapter | Rejects with `adapterSurfaceIncomplete` or `contractDivergence` without registering adapter or changing step contracts; conformant port returns `flowPorted` | 0 step contract changes per CLI; 0 ported adapters with contract divergence |
| Drv-21 publication gate | Non-green parity, open iteration/missing history, or existing tag | Rejects with `publicationBlockedByParity`, `publicationBlockedByIteration` or `publicationTagExists` without creating/rewriting tag or artifacts; valid state returns `versionPublished` | 0 publications with non-green parity or open iteration; 0 rewritten tags |
| E5 coverage advance | E5 scope S1-S3 completed | 16/18 UCs covered (4 E1 + 3 E2 + 3 E3 + 3 E4 + 3 E5); E5 map 33/33 assigned; UCR 21/21 | Coverage report updated at closure; remaining 2 UCs deferred to E6+ |

## Risks, Trade-offs and Technical Debt

| Risk | Type | Mitigation |
| :--- | :--- | :--- |
| EP-011 adapter porting descriptor and conformance checker missing | Technical debt | Manual CLI surface mapping with AdapterSurface; EP-011 tracks template/script and reference profiles |
| EP-005 transition/construction manifests missing | Technical debt / scope | UC05 slice documents `transitionNotAvailable` and TBD contracts (D22, I42, I43); revisit with EP-005 |
| EP-010 publication/tag automation and release governance missing | Technical debt | Publication gate and immutable tag modeled over existing ledger/parity; EP-010 tracks automation and governance |
| EP-001 path containment not enforced | Under-engineering / security | Deferred; remains open for E6+ |
| EP-002 placeholders for per-instance artifacts | Technical debt | Explicit `--file`; remains open for E6+ |
| EP-003 state structural validation | Under-engineering / reliability | Known-fields parser; remains open for E6+ |
| EP-004 aggregate batch hash | Trade-off / audit | Journal evidence plus hashes when present; remains open for E6+ |
| EP-006 strict all-or-nothing batch atomicity | Trade-off / reliability | Idempotent batch retry (D07, D14); remains open |
| EP-007 router structural validation | Under-engineering / usability | Unique entry and active schema required on registration (D13); remains open for E6+ |
| EP-008 stack detection profiles | Under-engineering / bootstrap | Unknown stack rejects without partial writes (D15); remains open for E6+ |
| EP-009 executable recovery and step-resolution helper missing | Technical debt | Recovery/step resolution remain orchestrator procedures (D16, D17); remains open for E6+ |
| 2 use cases deferred after E5 scope | Scope / coverage risk | E6+ must cover UC17 and UC18 to reach 18/18 before phase close |
| Glossary not persisted | Documentation debt | Terms follow Domain Model/Semantics; create on demand (step 0) |
| Steps 8/9A/9B have no declared step checks | Process debt | Manual checks + design-consistency.ps1; declare checks later |
| Deployment View not started | Scope | Physical view textual only; diagram in a later phase |

## Validation and Evolution Plan

- Step 13 validation: `validate_step --phase elaboration --step 13` (SW Architecture Document headings/patterns/links; Design Decisions headings/columns/registry D01-D24; Process Views folder profile with 16 files each with exactly 1 PlantUML block; Architecture Delta folder profile with E1, E2, E3, E4 and E5 files and no PlantUML).
- Process view diagrams checked with `plantuml.jar -checkonly` (3/3 new E5; 16/16 total).
- Logical view: `design-consistency.ps1` errors=0 warnings=0 dcds=25 dsds=38 source=no; `validate_step --step 10` ok on both E5 UCRs; `export-plantuml-svg.ps1` exported=55 failed=0.
- Evolution: E6+ covers the remaining 2 UCs (UC17, UC18) to reach 18/18 and then requests phase close (step 19); address EP-001..EP-011; create Glossary on demand; declare checks for steps 8/9A/9B.
- This delta is immutable; current state lives in the SW Architecture Document and decisions in `Design Decisions.md`.

## Traceability

| Requirement / decision | Views | Decisions | Evidence |
| :--- | :--- | :--- | :--- |
| S1 / UC05 Ejecutar la transición (slice) | Use Case, Logical, Process | D22 | SSD UC05, Operation Contracts UC05, [Transition Execution](../Process%20Views/Transition%20Execution.md) |
| S2 / UC13 Portar el flujo a otro CLI | Use Case, Logical, Process | D23 | [UCR UC13](../../Use%20Case%20Realization/UCR%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md), DSD UC13 S1-S3, [CLI Porting](../Process%20Views/CLI%20Porting.md) |
| S3 / UC16 Publicar una versión del framework | Use Case, Logical, Process | D24 | [UCR UC16](../../Use%20Case%20Realization/UCR%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md), DSD UC16 S1-S4, [Version Publication](../Process%20Views/Version%20Publication.md) |
| Drv-19 transition capability boundary | Process, Logical | D22 | [Transition Execution](../Process%20Views/Transition%20Execution.md), I42-I43, AD-020, EP-005 |
| Drv-20 CLI porting conformance | Process, Logical | D23 | [CLI Porting](../Process%20Views/CLI%20Porting.md), I23-I24, I44, AD-021, EP-011 |
| Drv-21 publication gate | Process, Logical, Physical | D24 | [Version Publication](../Process%20Views/Version%20Publication.md), I8, I39, I45-I46, VP-008, AD-022 |
| E5 postconditions | Logical, Use Case | D22, D23, D24 | [E5 transition map](../../Logical%20View/05%20E5%20domain-to-design-transition.md) (33/33 Assigned), UCR UC13/UC16 (21/21) |
