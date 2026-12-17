# E3 Architecture Delta (Construction boundary, context recovery and active-step resolution)

> Un fichero por iteracion bajo `Deltas/`. Se crea una vez y nunca se edita en una iteracion posterior. El estado actual vive en el SW Architecture Document; las decisiones en `Design Decisions.md`.

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [Process Views](../Process%20Views)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E3 | 2026-12-17 | Iteration delta created: scope S1-S3, D16-D18, 3 process views and validation evidence. | js-rom |

## Scope and Architecture Drivers

E3 is the third elaboration iteration. After E2 covered 7/18 UCs, the navigator confirmed the next three pending ranking items: S1 UC04 Ejecutar una iteracion de construccion as a slice (SSD and contracts with TBD manifests, no DSD/UCR), S2 UC07 Recuperar el contexto de trabajo as a full case (SSD, contracts, DSD and UCR) and S3 UC09 Resolver el paso actual as a full case (SSD, contracts, DSD and UCR). Expected coverage after E3 is 10/18 UCs; the remaining 8 use cases (UC05, UC12, UC13, UC14, UC15, UC16, UC17, UC18) are deferred to E4+. Tailoring remains: steps 5, 11, 12, 14A-14D, 15 and 16 out of scope; no production code changes.

Drivers added in E3 (see [Architectural Analysis](../../../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)): Drv-13 deterministic active-step resolution with minimal context; Drv-14 read-only recovery of working context; Drv-15 explicit construction-phase capability boundary. E1 and E2 drivers Drv-01..Drv-12 remain active.

## Significant Decisions and Rationale

D16-D18 added in [Design Decisions](../Design%20Decisions.md), implementing AD-014..AD-016:

| Decision | Title | AD refs |
| :--- | :--- | :--- |
| D16 | Deterministic active-step resolution | AD-014 |
| D17 | Read-only context recovery with derived-index fallback | AD-015 |
| D18 | Explicit construction capability boundary | AD-016 |

No supersessions or retired decisions in E3.

## Architecture Overview

### Processing elements

- `elvenforge.orchestration.phases`: `PhaseDriver` adds E3 operations `recoverContext` overloads, `loadStepContract` and construction operations TBD (`startConstructionIteration`, `verifyConstructionStep`, `closeConstructionIteration`, `proposeConstructionStep`, `checkConstructionManifest`, `verifyIteration`); it reuses `resolveCurrentStep(state)` for UC09.
- `elvenforge.execution.paths`: `DomainPaths` adds `resolveActiveDomain(domain)` (NEW in E3) beside E2 resolution operations; `SessionPin` reuses its binding read.
- `elvenforge.storage.conventions`: `StateDocument` adds working-memory attributes (`lastApprovedStep`, `pendingSteps`, `summary`) and read operations `pendingSteps()`, `approvedSteps()`, `approvals()` (NEW in E3); `JournalIndex` reuses `rebuild()`/`entries()`.
- `elvenforge.execution.indexing`: `ArtifactIndex` remains an optional derived collaborator; no new class.
- `elvenforge.method.flows`: `FlowManifest` supplies `stepRoute(step)`; construction manifest and step contracts remain absent (EP-005).

### Data elements

- `StateDocument` now exposes the working position needed by recovery and active-step resolution: `current_step`, `pending_steps`, `lastApprovedStep`, `approved_steps`, `summary` (I30, I34).
- `JournalIndex` is derived and reconstructible from the journal directory; `ArtifactIndex` is optional and regenerated only when a step needs it (VP-006, I35).
- Construction manifest, step contracts and iteration verification remain TBD in EP-005; UC04 S1 contracts keep explicit TBD markers.

### Connectors

- CLI/adapter -> `PhaseDriver` or `DomainPaths`; recovery and active-step resolution stay in orchestration over storage and method records; no network or database. Authoritative overview: [elvenforge.packageDiagram](../../Logical%20View/elvenforge.packageDiagram.plantuml); E3 updates the 6 package diagrams without new packages and adds `orchestration.phases ..> execution.indexing`.

## 4+1 Views

### Use Case View

E3 adds 3 SSDs (UC04 2 scenarios, UC07 4 scenarios, UC09 3 scenarios = 9 scenarios), 3 Operation Contracts files (33 postconditions: 26 Assigned and 7 TBD due EP-005), 7 DSD (UC07 S1-S4, UC09 S1-S3) and 2 UCR (UC07 and UC09) with 21/21 postconditions checked and 33 embedded SVGs. UC04 remains a slice with SSD and contracts only. Coverage after E3: 10/18 UCs; 8 deferred to E4+.

### Logical View

E3 updates the 6 master package diagrams to revision E3 (no new packages; adds `orchestration.phases -> execution.indexing`), adds 7 DSD (UC07 S1-S4, UC09 S1-S3), updates 3 class diagrams (`orchestration.phases`, `execution.paths`, `storage.conventions`) with 14 NEW in E3 operations, and updates the [E3 transition map](../../Logical%20View/03%20E3%20domain-to-design-transition.md) (33/33 postconditions: 26 Assigned + 7 TBD; Operation Name Registry 8 rows). Logical view remains at 21 classifiers and 24 DSDs. Links: [E3 transition map](../../Logical%20View/03%20E3%20domain-to-design-transition.md), [UCR UC07](../../Use%20Case%20Realization/UCR%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md), [UCR UC09](../../Use%20Case%20Realization/UCR%20UC09%20Resolver%20el%20paso%20actual.md).

### Development View

No production code changes. E3 adds declarative documentation only; validation uses `design-consistency.ps1` (errors=0, warnings=0, dcds=21, dsds=24), PlantUML `-checkonly`, `export-plantuml-svg.ps1` (39/39 SVG), `validate_step` and `check_parity.py`.

### Process View

Three new process views: [Construction Iteration](../Process%20Views/Construction%20Iteration.md), [Context Recovery](../Process%20Views/Context%20Recovery.md) and [Active Step Resolution](../Process%20Views/Active%20Step%20Resolution.md). Each owns its single PlantUML diagram; the SW Architecture Document links them from 4.4 and does not repeat them.

### Physical View

No deployment diagram in E3 (Deployment View remains `not_started`). Local-first execution; `.agents` submodule; domain under `.agents/openspec/artifacts/elven-forge/`; session pins under `.atl/sessions`; exported SVGs live under `.agents/out/openspec/artifacts/elven-forge/...` (39 SVGs, committed in the submodule); host `out/` keeps host-domain exports only; Windows/Linux and paths with spaces/accents supported.

## Style and Pattern

E3 keeps layered packages with inward dependencies and declarative manifest-driven engines. Pattern candidates realized for E3 hotspots: Facade for read-only recovery (`PhaseDriver.recoverContext`, D17), lazy derived-index fallback on existing `JournalIndex`/`ArtifactIndex` classes (D17, VP-006), and Null Object/Special Case for `noPendingStep(phase)` (D16). Rejected: falling back to another domain on an unknown recovery pin, and inventing placeholder construction steps or gates while EP-005 is open (D18).

## MVC and Presentation Architecture

No graphical UI. The presentation boundary remains `AdapterSurface` (OpenCode reference) mapping commands, skills and subagents to orchestration; E3 recovery and step resolution are exposed through the adapter without adding a UI layer or moving domain rules into it. Model: state, journal, schema, derived indexes and ledger records; Controller: `PhaseDriver`. Decisions: D10, D16, D17, D18.

## Package Principles

Layers remain `adapters -> orchestration -> execution -> method -> storage` with dependencies inward only, acyclic; `storage` depends on no external layer. E3 adds no package; the E3 package diagrams add `orchestration.phases -> execution.indexing` for optional `ArtifactIndex` use during recovery (inward, no cycle). Forbidden dependencies remain any edge against inward direction or cycles. The E2 resolution `execution.* -> storage.conventions` remains in force.

## Quality Attributes and Scenarios

| Scenario | Stimulus | Response | Measure |
| :--- | :--- | :--- | :--- |
| Drv-13 active-step resolution | State with pending current step, stale current step or empty pending list | Returns `current_step`, first pending step or `noPendingStep(phase)`; loads only active contract | 100% resolutions match I30; 1 contract per active step |
| Drv-14 read-only context recovery | Compaction/new session; missing journal index; ambiguous domain or unknown pin | Returns `workContext`; rebuilds/reads directory; rejects ambiguous or unknown pin without memory access | 0 memory mutations; 0 failures from missing derived index |
| Drv-15 construction capability boundary | `startConstructionIteration` without manifest or step contracts | Returns `constructionNotAvailable(phase)`; no Step, Approval, Artifact or JournalEntry changes | 0 construction steps offered or approved without manifest/contracts |
| E3 coverage advance | E3 scope S1-S3 completed | 10/18 UCs covered (4 E1 + 3 E2 + 3 E3); E3 postconditions 33/33 (26 Assigned + 7 TBD); UCR 21/21 | Coverage report updated at closure; remaining 8 UCs deferred to E4+ |

## Risks, Trade-offs and Technical Debt

| Risk | Type | Mitigation |
| :--- | :--- | :--- |
| EP-005 construction manifests and step contracts missing | Technical debt / scope | UC04 slice documents `constructionNotAvailable` and TBD contracts (D18, I31); revisit when construction phase starts |
| EP-009 executable recovery and step-resolution helper missing | Technical debt | Recovery/step resolution are orchestrator procedures (D16, D17); EP-009 tracks an executable helper |
| EP-001 path containment not enforced | Under-engineering / security | Deferred; remains open for E4+ |
| EP-002 placeholders for per-instance artifacts | Technical debt | Explicit `--file`; remains open for E4+ |
| EP-003 state structural validation | Under-engineering / reliability | Known-fields parser; remains open for E4+ |
| EP-004 aggregate batch hash | Trade-off / audit | Journal evidence plus hashes when present; remains open for E4+ |
| EP-006 strict all-or-nothing batch atomicity | Trade-off / reliability | Idempotent batch retry (D07, D14); remains open |
| EP-007 router structural validation | Under-engineering / usability | Unique entry and active schema required on registration (D13); remains open for E4+ |
| EP-008 stack detection profiles | Under-engineering / bootstrap | Unknown stack rejects without partial writes (D15); remains open for E4+ |
| 8 use cases deferred after E3 scope | Scope / coverage risk | E4+ must cover UC05, UC12, UC13, UC14, UC15, UC16, UC17, UC18 to reach 18/18 before phase close |
| Glossary not persisted | Documentation debt | Terms follow Domain Model/Semantics; create on demand (step 0) |
| Steps 8/9A/9B have no declared step checks | Process debt | Manual checks + design-consistency.ps1; declare checks later |
| Deployment View not started | Scope | Physical view textual only; diagram in a later phase |

## Validation and Evolution Plan

- Step 13 validation: `validate_step --phase elaboration --step 13` (SW Architecture Document headings/patterns/links; Design Decisions headings/columns/registry D01-D18; Process Views folder profile with 10 files each with exactly 1 PlantUML block; Architecture Delta folder profile with E1, E2 and E3 files and no PlantUML).
- Process view diagrams checked with `plantuml.jar -checkonly` (3/3 new E3; 10/10 total).
- Logical view: `design-consistency.ps1` errors=0 warnings=0 dcds=21 dsds=24 source=no; `validate_step --step 10` ok on both E3 UCRs; `export-plantuml-svg.ps1` exported=39 failed=0.
- Evolution: E4+ covers the remaining 8 UCs to reach 18/18 and then requests phase close (step 19); address EP-001..EP-009; create Glossary on demand; declare checks for steps 8/9A/9B.
- This delta is immutable; current state lives in the SW Architecture Document and decisions in `Design Decisions.md`.

## Traceability

| Requirement / decision | Views | Decisions | Evidence |
| :--- | :--- | :--- | :--- |
| S1 / UC04 Ejecutar una iteración de construcción (slice) | Use Case, Logical, Process | D05, D06, D18 | SSD UC04, Operation Contracts UC04, [Construction Iteration](../Process%20Views/Construction%20Iteration.md) |
| S2 / UC07 Recuperar el contexto de trabajo | Use Case, Logical, Process | D17 | [UCR UC07](../../Use%20Case%20Realization/UCR%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md), DSD UC07 S1-S4, [Context Recovery](../Process%20Views/Context%20Recovery.md) |
| S3 / UC09 Resolver el paso actual | Use Case, Logical, Process | D16 | [UCR UC09](../../Use%20Case%20Realization/UCR%20UC09%20Resolver%20el%20paso%20actual.md), DSD UC09 S1-S3, [Active Step Resolution](../Process%20Views/Active%20Step%20Resolution.md) |
| Drv-13 deterministic active-step resolution | Process, Logical | D16 | [Active Step Resolution](../Process%20Views/Active%20Step%20Resolution.md), I6, I30, AD-014 |
| Drv-14 read-only context recovery | Process, Logical | D17 | [Context Recovery](../Process%20Views/Context%20Recovery.md), I32-I35, VP-006, EP-009 |
| Drv-15 construction capability boundary | Process, Logical | D18 | [Construction Iteration](../Process%20Views/Construction%20Iteration.md), I31, EP-005 |
| E3 postconditions | Logical, Use Case | D16, D17, D18 | [E3 transition map](../../Logical%20View/03%20E3%20domain-to-design-transition.md) (33/33: 26 Assigned + 7 TBD), UCR UC07/UC09 (21/21) |
