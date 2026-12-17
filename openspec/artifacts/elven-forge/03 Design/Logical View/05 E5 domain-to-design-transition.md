# Domain-to-Design Transition - E5

- [Iteration Plan](../../08%20Project%20Management/04%20E5%20Plan.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Package diagram](./elvenforge.packageDiagram.plantuml)

## Scenario Queue

| # | Use Case | Scenario | SSD Ref | OC Ref |
|---|---|---|---|---|
| 1 | UC05 Ejecutar la transición | S1 TRANSICION NO DISPONIBLE EN V1 | SSD UC05 S1 | UC05-S1-P1..P3 |
| 2 | UC05 Ejecutar la transición | S2 FLUJO PLANIFICADO DE TRANSICION (TBD) | SSD UC05 S2 | UC05-S2-P1..P9 |
| 3 | UC13 Portar el flujo a otro CLI | S1 PORTAR EL FLUJO CON ADAPTADOR COMPLETO | SSD UC13 S1 | UC13-S1-P1..P3 |
| 4 | UC13 Portar el flujo a otro CLI | S2 SUPERFICIE DEL CLI INCOMPLETA | SSD UC13 S2 | UC13-S2-P1..P3 |
| 5 | UC13 Portar el flujo a otro CLI | S3 CONTRATO DIVERGENTE RESPECTO AL ADAPTADOR DE REFERENCIA | SSD UC13 S3 | UC13-S3-P1..P3 |
| 6 | UC16 Publicar una versión del framework | S1 PUBLICACION DE UNA REVISION | SSD UC16 S1 | UC16-S1-P1..P3 |
| 7 | UC16 Publicar una versión del framework | S2 PARIDAD NO VERDE | SSD UC16 S2 | UC16-S2-P1..P3 |
| 8 | UC16 Publicar una versión del framework | S3 ITERACION ABIERTA O SIN HISTORIAL | SSD UC16 S3 | UC16-S3-P1..P3 |
| 9 | UC16 Publicar una versión del framework | S4 ETIQUETA YA EXISTENTE | SSD UC16 S4 | UC16-S4-P1..P3 |

## 1. Domain-to-Software Transformation Map

| Domain Concept | Software Class/Interface | Divergence | Rationale |
|---|---|---|---|
| Transition | `PhaseDriver` (`startTransition`, `verifyDeliveryStep`, `closeTransition`) + `StateDocument` | split | Transition is a declared phase without manifest; v1 boundary stays in `PhaseDriver`, while running delivery steps reuse working memory (AD-020, I42, I43). |
| DeliveryStep | `StepContractDocument` + `StateDocument` (`pendingSteps`/`approvedSteps`) + `ApprovalRecord` | split | Delivery steps (deployment, migration, training, stabilization) reuse step contract and approval machinery; transition manifests remain TBD until EP-005 (I42, I43). |
| DeliveryRecord | `JournalRecord` + `LedgerDocument` (`recordFor`, `closeIteration`) | split | Record of what was delivered is kept as journal and ledger evidence instead of a new class in the UC05 slice (I13, I14, I43). |
| Phase | `FlowManifest` (`PhaseManifest`) + `FlowMap` | split | A phase is documented by FlowMap and configured by FlowManifest; both stay aligned (I36, AD-017). |
| FlowMap | `FlowMap` | none | Readable phase map (`phase`, `stepIds`) compared with FlowManifest (AD-017, I36). |
| FlowManifest | `FlowManifest` | none | Machine manifest gains no new E5 operation; it supplies reference steps/contracts for porting checks. |
| Step | `FlowManifest` (`StepRoute`) + `StepContractDocument` + `StateDocument` | split | Routing metadata, step contract and working memory remain separated (I6, I37). |
| Gate | `FlowManifest` (`GateToken`) + `ApprovalRegistry` + `ApprovalRecord` | split | Gate grammar remains manifest data; transition approval reuses the same gate/approval machinery (I1, I4, I5). |
| Check | `FlowManifest` (`CheckSpec`) + `CheckEngine` | split | Declarative checks remain data plus engine; no E5 change (I18, I19). |
| Rubric | `RubricDocument` | none | Existing rubric concept; no E5 change (I20). |
| Contract | `ContractDocument` + `StepContractDocument` | split | Cross-cutting and step contracts are compared by `AdapterSurface` for CLI porting (I22, I23, I44). |
| Skill | `SkillManifest` + `AdapterSurface` (`skills`) | split | Skill identity stays declarative; AdapterSurface maps the skills exposed by a CLI (I23, I24, I44). |
| Command | `AdapterSurface` (`commands`) | embedded | CLI command names and purposes travel as AdapterSurface mapping data; no anemic class needed in the portability slice (AD-021, I44). |
| Subagent | `AdapterSurface` (`subagents`) | embedded | CLI subagent names and roles travel as AdapterSurface mapping data until EP-011 tooling (AD-021, I44). |
| Adapter | `AdapterSurface` (NEW in E5 class in `elvenforge.adapters`) | renamed | Reference adapter becomes a concrete class with `portFlow`, `describeCliSurface`, `mapSurfaceToAdapter` and `verifyAdapterContracts` (I23, AD-021). |
| PortabilityCheck | `AdapterSurface` (`verifyAdapterContracts` result/findings) | embedded | Portability outcome and findings travel as the method result; no separate finding type is justified yet (I23, I44, AD-021). |
| ArtifactDefinition | `SchemaCatalog` (`ArtifactSpec`) | renamed | Schema-level artifact definitions remain the authority (I15, I22). |
| Schema | `SchemaCatalog` | renamed | Active schema remains authority for artifact ids and templates (I15, I22). |
| SeedMirror | `DomainPaths.seedMirrorPath` + `ParityChecker` | split | Seed mirror path and comparison remain as in E4 (AD-018, I38). |
| ParityCheck | `ParityChecker` | renamed | `checkParity()` is reused by publication to require green parity before tagging (AD-018, AD-022, I39). |
| ParityFinding | `ParityChecker` (`findings` result item) | embedded | Findings keep path/kind embedded in parity results (I38, I39). |
| MethodRevision | `Installation` (`installedRevision`/`declaredRevision`) + `SchemaCatalog` | split | Publication tags the current MethodRevision represented by Installation and schema catalog (AD-019, AD-022, I40, I45, I46). |
| Publication | `PhaseDriver` (`publishVersion`, `verifyIterationClosed`, `tagRevision`) + `LedgerDocument` | split | Publication declaration and tag are orchestrated by PhaseDriver over ledger/parity evidence; no new class for the UC16 full case keeps the class set stable (AD-022, I45, I46). |
| Installation | `Installation` | none | Existing E4 class remains the source of installed/declared revision for publication (AD-019, I40, I41). |
| Iteration | `StateDocument` + `LedgerDocument` | split | Iteration state lives in working memory and its closed record in the ledger; publication verifies the closed ledger record (I7, I8, I45). |
| Ledger | `LedgerDocument` (`recordFor`, `closeIteration`) | renamed | Publication verifies closed iteration evidence through the ledger record (I8, I45). |
| Domain | `DomainPaths` + `DomainConfig` + `StateDocument` | split | Existing domain concepts remain; transition and publication do not rewrite domain artifacts (I9, I40). |
| Artifact | `ArtifactRecord` + `DomainPaths` | split | Lifecycle record remains unchanged by transition rejection, porting check and publication (I12, I40, I45). |
| Approval | `ApprovalRecord` | renamed | Approval records remain unchanged by porting and publication; transition reuses approval order (I4, I5). |
| JournalEntry | `JournalRecord` + `JournalIndex` | split | Journal evidence remains append-only; transition and publication rejections create no journal entry (I13, I14). |
| Evidence | embedded attribute (`JournalRecord.raw`, result findings) | attribute-to-field | Evidence stays embedded in journal raw content and result payloads (I13, I38, I43). |

## 2. Responsibility Assignment Matrix

| Software Class | Knowing Responsibilities | Doing Responsibilities | Driven By |
|---|---|---|---|
| `PhaseDriver` | Current phase, transition boundary state, iteration closure and publication rules, collaborator references (`DomainPaths`, `StateDocument`, `LedgerDocument`, `ParityChecker`, `JournalRecord`, `FlowManifest`) | `startTransition`, `verifyDeliveryStep`, `closeTransition`, `checkTransitionManifest` for UC05; `publishVersion`, `verifyIterationClosed`, `tagRevision` for UC16; reject without partial state | UC05 S1-S2; UC16 S1-S4; I7, I8, I39, I42, I43, I45, I46; AD-020, AD-022 |
| `AdapterSurface` (NEW in E5 class) | CLI surface (`cli`, `commands`, `skills`, `subagents`), reference adapter surface and portability findings | `portFlow`, `describeCliSurface`, `mapSurfaceToAdapter`, `verifyAdapterContracts`; reject incomplete surface or contract divergence without registering the adapter | UC13 S1-S3; I23, I24, I44; AD-021 |
| `ParityChecker` | Schema mirror and flow copies, parity findings | `checkParity` for publication gate; read-only green/failed/warnings result | UC16 S1-S2; I21, I38, I39; AD-018, AD-022 |
| `LedgerDocument` | Iteration records, planned/actual dates, reliability and effective days | `recordFor(iteration)` and `closeIteration(iteration)` supply closed-iteration evidence for publication | UC16 S1, S3; I8, I45 |
| `StateDocument` | Working memory (`current_step`, `pending_steps`, `approved_steps`, approvals, artifacts) | Keep transition working state and unchanged state on rejections; no publication mutation | UC05 S1-S2; UC16 S1-S4; I6, I13, I30 |
| `DomainPaths` | Router, domain config, artifacts root and seed mirror path | Resolve domain and active schema for transition, porting and publication | UC05 S1-S2; UC13 S1-S3; UC16 S1-S4; I9, I25, I27 |
| `SchemaCatalog` | Active schema, artifact definitions, templates, seed files | Supply schema/template references used by transition and publication checks; unchanged by publication rejection | UC05 S1; UC16 S1-S4; I15, I22 |
| `ContractDocument` | Cross-cutting contract rules and step contract documents | Supply reference contracts compared by AdapterSurface; never changed per CLI | UC13 S1-S3; I22, I23, I44 |
| `FlowManifest` | Phase routes, steps, gates, checks and budgets | Supply reference step routes and contracts for portability checks; supply transition manifest boundary check | UC05 S1-S2; UC13 S1, S3; I6, I30, I36, I42, I44 |
| `FlowMap` | Phase and stepIds of the readable map | Keep readable map aligned with FlowManifest for reference steps; unchanged by porting/publication | UC13 S1, S3; UC16 S1; I36 |
| `Installation` | Installed/declared revision and installation status | Supply the MethodRevision snapshot that publication tags; tag/state unchanged on rejection | UC16 S1-S4; I40, I41, I45, I46 |
| `ApprovalRecord` | Phase, step, canonical token, token, hashes and date | Remain unchanged by porting/publication rejection and transition v1 boundary | UC05 S1-S2; UC13 S2; UC16 S1-S4; I4, I5 |
| `JournalRecord` | Note type, step, date, chars, raw evidence, file | Supply delivery/evidence record content for transition; unchanged by porting/publication rejections | UC05 S1-S2; UC13 S2; UC16 S1, S4; I13, I14, I43 |
| `ArtifactRecord` | Artifact id, path, status and lifecycle fields | Remain unchanged by transition boundary, porting check and publication | UC05 S1-S2; UC13 S1-S3; UC16 S1-S4; I12, I40 |
| `JournalIndex` | Iteration journal entries and derived listing | Keep journal evidence indexed and unchanged by transition/publication rejections | UC05 S1; UC16 S1; I14 |

## 3. Postcondition Traceability Matrix

| OC Ref | Postcondition | Satisfied By | Status |
|---|---|---|---|
| UC05-S1-P1 | La operacion se rechazo con `transitionNotAvailable(phase)` (I42, EP-005). | `PhaseDriver.startTransition` -> `checkTransitionManifest`; result `transitionNotAvailable(phase)` | Assigned |
| UC05-S1-P2 | No se creo ni modifico `Transition`, `DeliveryStep`, `DeliveryRecord`, `Gate`, `Approval` ni `Artifact`; no se ofrecio ningun `DeliveryStep` como actual ni se cargo ningun contrato (I6, I30, I42). | `PhaseDriver`; `StateDocument`, `ApprovalRecord`, `ArtifactRecord`, `JournalRecord` unchanged | Assigned |
| UC05-S1-P3 | No se creo ninguna `JournalEntry` ni se registro evidencia de inicio de transicion. | `PhaseDriver`; `JournalRecord` unchanged | Assigned |
| UC05-S2-P1 | `TBD (EP-005)`: la `Transition` del `Domain` quedo iniciada en estado `in_progress` y asociada a la `Phase` de transicion y al `Domain` (I7, I8, I42). | `PhaseDriver.startTransition`; `StateDocument` | Assigned |
| UC05-S2-P2 | `TBD (EP-005)`: quedo como activo el primer `DeliveryStep` declarado por el manifiesto de transicion y el resultado devolvio `currentDeliveryStep(step, contract)` (I6, I30, I42). | `PhaseDriver.startTransition`; `FlowManifest`, `FlowMap` | Assigned |
| UC05-S2-P3 | No se creo ni modifico ningun `Artifact` en esta operacion. | `PhaseDriver`; `ArtifactRecord` unchanged | Assigned |
| UC05-S2-P4 | `TBD (EP-005)`: la `Evidence` aportada por el Agente quedo asociada al `DeliveryStep` y registrada en una `JournalEntry` de la iteracion (I13, I14, I43). | `PhaseDriver.verifyDeliveryStep`; `JournalRecord` | Assigned |
| UC05-S2-P5 | `TBD (EP-005)`: el resultado devolvio `verificationResult(errors, warnings)`; si habia errores el `DeliveryStep` permanecio pendiente y no se creo ninguna `Approval` (I3, I18, I43). | `PhaseDriver.verifyDeliveryStep`; `ContractDocument`, `ApprovalRecord` unchanged | Assigned |
| UC05-S2-P6 | No se modifico `current_step` ni `approved_steps` en esta operacion. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC05-S2-P7 | `TBD (EP-005)`: cada `DeliveryStep` de la transicion tiene su `Approval` y `Evidence` registradas y la verificacion de entrega quedo registrada como `Evidence` en una `JournalEntry` de cierre (I13, I14, I43). | `PhaseDriver.closeTransition`; `ApprovalRecord`, `JournalRecord` | Assigned |
| UC05-S2-P8 | `TBD (EP-005)`: se creo el `DeliveryRecord` de lo entregado, la `Transition` paso a `completed` y el registro de la iteracion en el `Ledger` cerro con fechas reales, fiabilidad y dias efectivos sin reabrirse (I7, I8, I43). | `PhaseDriver.closeTransition`; `JournalRecord` (`DeliveryRecord`), `LedgerDocument` | Assigned |
| UC05-S2-P9 | `TBD (EP-005)`: el resultado devolvio `deliveryRecorded(record)`; ningun `Artifact` cambio de estado en esta operacion. | `PhaseDriver.closeTransition`; `ArtifactRecord` unchanged | Assigned |
| UC13-S1-P1 | El `Adapter` del `cli` quedo registrado con sus `Command`, `Skill` y `Subagent` mapeados y el resultado devolvio `flowPorted(cli, adapter, contractStatus)` (I23, I24, I44). | `AdapterSurface.portFlow` / `mapSurfaceToAdapter`; result `flowPorted` | Assigned |
| UC13-S1-P2 | La `PortabilityCheck` quedo en verde: cada `Step` se ejecuta con el mismo `Contract` que en el adaptador de referencia (I23, I44). | `AdapterSurface.verifyAdapterContracts`; `ContractDocument`, `FlowManifest` | Assigned |
| UC13-S1-P3 | No se modifico ningun `Contract` de paso ni se creo o modifico ningun `Artifact`, `Approval` o `JournalEntry` (I22, I44). | `AdapterSurface.portFlow`; `ContractDocument`, `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged | Assigned |
| UC13-S2-P1 | La operacion se rechazo con `adapterSurfaceIncomplete(cli, findings)` (I24, I44). | `AdapterSurface.portFlow` -> `describeCliSurface`; result `adapterSurfaceIncomplete` | Assigned |
| UC13-S2-P2 | No se registro `Adapter` ni `Command`, `Skill` o `Subagent` para el `cli`; no se creo `PortabilityCheck` (I24, I44). | `AdapterSurface`; no adapter mapping persisted | Assigned |
| UC13-S2-P3 | No se modifico ningun `Contract`, `Artifact`, `Approval` ni `JournalEntry` (I22, I44). | `AdapterSurface`; `ContractDocument`, `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged | Assigned |
| UC13-S3-P1 | La `PortabilityCheck` reporto hallazgos y la operacion devolvio `contractDivergence(adapter, findings)` (I23, I44). | `AdapterSurface.verifyAdapterContracts`; result `contractDivergence` | Assigned |
| UC13-S3-P2 | No se registro el `Adapter` como portable ni se modificaron los `Contract` de paso para acomodar el CLI (I23, I44). | `AdapterSurface`; `ContractDocument` unchanged | Assigned |
| UC13-S3-P3 | No se creo ni modifico ningun `Artifact`, `Approval` ni `JournalEntry` (I22, I44). | `AdapterSurface`; `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged | Assigned |
| UC16-S1-P1 | La `Publication` del `tag` quedo registrada sobre la `MethodRevision` vigente y el resultado devolvio `versionPublished(tag, revision)` (I45, I46). | `PhaseDriver.publishVersion`; result `versionPublished(tag, revision)` | Assigned |
| UC16-S1-P2 | La `ParityCheck` exigida quedo verde y la `Iteration` referenciada esta cerrada en el `Ledger` con su historial (I8, I39, I45). | `ParityChecker.checkParity`; `LedgerDocument.recordFor(iteration)` | Assigned |
| UC16-S1-P3 | La etiqueta `tag` identifica una unica `MethodRevision` reproducible; ningun `Artifact` de dominio fue reescrito (I16, I40, I46). | `PhaseDriver.tagRevision`; `Installation`, `ArtifactRecord` unchanged | Assigned |
| UC16-S2-P1 | La operacion se rechazo con `publicationBlockedByParity(errors)` (I39, I45). | `PhaseDriver.publishVersion` -> `ParityChecker.checkParity`; result `publicationBlockedByParity` | Assigned |
| UC16-S2-P2 | No se creo `Publication` ni etiqueta de revision; no se movio ninguna etiqueta existente (I45, I46). | `PhaseDriver`; `Installation` tags unchanged | Assigned |
| UC16-S2-P3 | No se modifico ningun `Artifact`, `Iteration` ni `Ledger` (I8, I45). | `PhaseDriver`; `ArtifactRecord`, `LedgerDocument` unchanged | Assigned |
| UC16-S3-P1 | La operacion se rechazo con `publicationBlockedByIteration(iteration, findings)` (I8, I45). | `PhaseDriver.verifyIterationClosed`; `LedgerDocument.recordFor`; result `publicationBlockedByIteration` | Assigned |
| UC16-S3-P2 | No se creo `Publication` ni etiqueta de revision; no se declaro la revision como publicada (I45, I46). | `PhaseDriver`; `Installation` tags unchanged | Assigned |
| UC16-S3-P3 | No se modifico ningun `Artifact`, `Iteration` ni `Ledger` (I8, I45). | `PhaseDriver`; `ArtifactRecord`, `LedgerDocument` unchanged | Assigned |
| UC16-S4-P1 | La operacion se rechazo con `publicationTagExists(tag)` (I46). | `PhaseDriver.tagRevision`; result `publicationTagExists` | Assigned |
| UC16-S4-P2 | No se reescribio ni movio la etiqueta ni la `Publication` existente (I45, I46). | `PhaseDriver`; `Installation` tag unchanged | Assigned |
| UC16-S4-P3 | No se modifico ningun `Artifact`, `Iteration` ni `Ledger` (I8, I46). | `PhaseDriver`; `ArtifactRecord`, `LedgerDocument` unchanged | Assigned |

**TBD rationale:** none in the traceability matrix; all 33 postconditions are assigned (0 TBD). `TBD (EP-005)` text inside UC05 postconditions is the contract wording for the future transition manifest; the design assigns them to `PhaseDriver` and existing collaborators, with the v1 boundary covered by UC05 S1. UC05 is a slice and has no DSD/UCR; its operations are mapped in sections 2 and 7.

## 4. Pattern Candidate List

| Hotspot | Domain Evidence | Candidate Pattern | Intent Fit | Participant Mapping |
|---|---|---|---|---|
| Porting the flow to another CLI even if each CLI exposes different commands, skills and subagents | UC13 S1-S3, AD-021, I23, I44; CLI surface must map to a common contract without changing step contracts | Adapter | Converts the CLI-specific surface into the common adapter interface checked against reference contracts | Target: `AdapterSurface`; Adaptee: CLI surface (`commands`/`skills`/`subagents`); Adapter: `AdapterSurface` mappings; Client: Contribuidor; reference: `ContractDocument`, `FlowManifest` |
| Publication must pass parity, closed iteration and tag uniqueness before declaring a version | UC16 S1-S4, AD-022, I39, I45, I46; ordered checks and early rejection | Chain of Responsibility | Runs ordered gates (`checkParity`, `verifyIterationClosed`, `tagRevision`) and stops at the first rejection without side effects | Handler chain: `PhaseDriver.publishVersion`; Steps: `ParityChecker.checkParity`, `PhaseDriver.verifyIterationClosed`, `PhaseDriver.tagRevision`; Result tokens: parity/iteration/tag rejections |
| Transition without manifest must fail without offering a step or creating a record | UC05 S1, AD-020, I42, EP-005; explicit capability boundary | Special Case (transitionNotAvailable) | Returns a named rejection result instead of a null/placeholder transition execution | `PhaseDriver.startTransition` -> result `transitionNotAvailable(phase)`; no extra class |

## 5. Transformation Rationale

- **Transition boundary stays in `PhaseDriver` without new classes.** `startTransition`, `verifyDeliveryStep`, `closeTransition` and `checkTransitionManifest` (NEW in E5 operations) coordinate the boundary and delivery lifecycle over existing `StateDocument`, `JournalRecord` and `LedgerDocument`; `DeliveryStep`/`DeliveryRecord` map to existing contract/approval/journal/ledger records. Trade-off: no dedicated transition class until EP-005 defines manifests and delivery specifics; UC05 remains a slice with TBD text.
- **UC13 adds the first adapter class detail.** `AdapterSurface` (NEW in E5 class in existing `elvenforge.adapters`) owns `portFlow`, `describeCliSurface`, `mapSurfaceToAdapter` and `verifyAdapterContracts`; `Command`, `Subagent` and `PortabilityCheck` stay embedded in its mapping fields and result findings. The 6 package diagrams gain inward edges `adapters -> method` and `adapters -> method.contracts/method.flows` for contract conformance with no new package and no cycle.
- **UC16 publication is orchestrated by `PhaseDriver` over `ParityChecker` and `LedgerDocument`.** `publishVersion`, `verifyIterationClosed` and `tagRevision` (NEW in E5 operations) compose the existing parity check and closed-ledger evidence; `Publication` maps to the orchestrated result/tag over `Installation` and `MethodRevision` instead of a new class. Rejections leave `ArtifactRecord`, `LedgerDocument` and tags untouched (AD-022, I45, I46).
- **Reuse over new classes.** E5 adds exactly one class (`AdapterSurface`) and 11 NEW in E5 operations; existing `PhaseDriver`, `ParityChecker`, `LedgerDocument`, `ContractDocument`, `FlowManifest`, `FlowMap`, `Installation` and storage records cover the rest. This keeps the class count at 25 in 11 class diagrams after 9B and avoids inventing classes before EP-005/EP-010/EP-011.
- **Pattern candidates are tied to evidence.** Adapter (CLI surface), Chain of Responsibility (publication gate) and Special Case (`transitionNotAvailable`) are candidates; no class explosion is forced in 9B.

## 6. Operation Name Registry

| SSD Operation | Design Operation / Entry Point | Classifier / Owner |
|---|---|---|
| UC05 `startTransition(domain)` | `PhaseDriver.startTransition` + `checkTransitionManifest` | `PhaseDriver` (NEW in E5 operation) |
| UC05 `verifyDeliveryStep(step, evidence)` | `PhaseDriver.verifyDeliveryStep` | `PhaseDriver` (NEW in E5 operation) |
| UC05 `closeTransition(domain)` | `PhaseDriver.closeTransition` | `PhaseDriver` (NEW in E5 operation) |
| UC13 `portFlow(cli, surface)` | `AdapterSurface.portFlow` + `describeCliSurface` + `mapSurfaceToAdapter` + `verifyAdapterContracts` | `AdapterSurface` (NEW in E5 class) |
| UC16 `publishVersion(tag)` | `PhaseDriver.publishVersion` + `verifyIterationClosed` + `tagRevision` | `PhaseDriver` (NEW in E5 operation) |

`approveStep(token)` is reused from UC06 (`PhaseDriver`/`ApprovalRegistry`) and is not a new E5 operation.

## 7. Design Operations NEW in E5

| Design Operation | Class | Package | Scenario / Registry Use |
| :--- | :--- | :--- | :--- |
| `startTransition(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC05 S1/S2; registry |
| `verifyDeliveryStep(step, evidence)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC05 S2; registry |
| `closeTransition(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC05 S2; registry |
| `checkTransitionManifest(phase)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC05 S1/S2 (self) |
| `publishVersion(tag)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC16 S1-S4; registry |
| `verifyIterationClosed(iteration)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC16 S1/S3 (self) |
| `tagRevision(tag, revision)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC16 S1/S4 (self) |
| `portFlow(cli, surface)` | `AdapterSurface` (NEW in E5 class) | `elvenforge.adapters` | UC13 S1-S3; registry |
| `describeCliSurface(cli, surface)` | `AdapterSurface` | `elvenforge.adapters` | UC13 S1/S2 (self) |
| `mapSurfaceToAdapter(cli, surface)` | `AdapterSurface` | `elvenforge.adapters` | UC13 S1/S3 (self) |
| `verifyAdapterContracts(adapter)` | `AdapterSurface` | `elvenforge.adapters` | UC13 S1/S3 (self) |

## Validation Checklist

- [x] Every domain concept in scope mapped to a software class/interface
- [x] Every divergence from the domain model explicitly justified
- [x] Every software class has at least one responsibility assigned
- [x] Every Operation Contract postcondition covered in the traceability matrix (33 of 33)
- [x] Unassigned postconditions explicitly marked as TBD with rationale (0 TBD)
- [x] Every pattern candidate has problem evidence from the domain model
- [x] Pattern participants mapped to domain concepts
- [x] Transformation consistent with package boundaries from step 8
- [x] Traceability preserved from design elements back to domain concepts
- [x] Method signatures, algorithms, and implementation details are absent
- [x] New design operations in E5 are marked `NEW in E5` in class diagrams and recorded in section 7
