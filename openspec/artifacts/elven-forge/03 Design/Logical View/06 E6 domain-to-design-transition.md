# Domain-to-Design Transition - E6

- [Iteration Plan](../../08%20Project%20Management/05%20E6%20Plan.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Package diagram](./elvenforge.packageDiagram.plantuml)

## Scenario Queue

| # | Use Case | Scenario | SSD Ref | OC Ref |
|---|---|---|---|---|
| 1 | UC17 Consultar el estado del proceso | S1 CONSULTA DEL ESTADO DEL DOMINIO ACTIVO | SSD UC17 S1 | UC17-S1-P1..P3 |
| 2 | UC17 Consultar el estado del proceso | S2 VARIOS DOMINIOS ACTIVOS | SSD UC17 S2 | UC17-S2-P1..P3 |
| 3 | UC17 Consultar el estado del proceso | S3 DOMINIO ACTIVO AMBIGUO | SSD UC17 S3 | UC17-S3-P1..P3 |
| 4 | UC18 Consultar la evidencia de aprobaciones | S1 CONSULTA DE EVIDENCIA DE APROBACIONES | SSD UC18 S1 | UC18-S1-P1..P3 |
| 5 | UC18 Consultar la evidencia de aprobaciones | S2 SIN APROBACIONES REGISTRADAS | SSD UC18 S2 | UC18-S2-P1..P3 |
| 6 | UC18 Consultar la evidencia de aprobaciones | S3 INDICE DE JOURNAL AUSENTE | SSD UC18 S3 | UC18-S3-P1..P3 |
| 7 | UC10 Validar un artefacto | S1 VALIDACIÓN CONFORME | SSD UC10 S1 | UC10-S1-P1..P4 |
| 8 | UC10 Validar un artefacto | S2 VALIDACIÓN CON INCUMPLIMIENTOS | SSD UC10 S2 | UC10-S2-P1..P2 |
| 9 | UC03 Ejecutar una iteración de elaboración | S1 FLUJO PRINCIPAL DE LA ITERACIÓN | SSD UC03 S1 | UC03-S1-P1..P9 |
| 10 | UC01 Iniciar un proyecto UP | S1 INICIO DE PROYECTO | SSD UC01 S1 | UC01-S1-P1..P5 |
| 11 | UC01 Iniciar un proyecto UP | S2 DOMINIO YA REGISTRADO | SSD UC01 S2 | UC01-S2-P1..P3 |
| 12 | UC01 Iniciar un proyecto UP | S3 STACK NO DETECTADO | SSD UC01 S3 | UC01-S3-P1..P3 |
| 13 | UC04 Ejecutar una iteración de construcción | S1 FLUJO PLANIFICADO DE CONSTRUCCION (TBD) | SSD UC04 S1 | UC04-S1-P1..P9 |
| 14 | UC04 Ejecutar una iteración de construcción | S2 CONSTRUCCION NO DISPONIBLE EN V1 | SSD UC04 S2 | UC04-S2-P1..P3 |
| 15 | UC15 Instalar y actualizar el framework | S1 INSTALACION DEL METODO | SSD UC15 S1 | UC15-S1-P1..P3 |
| 16 | UC15 Instalar y actualizar el framework | S2 ACTUALIZACION DEL METODO | SSD UC15 S2 | UC15-S2-P1..P3 |
| 17 | UC15 Instalar y actualizar el framework | S3 INSTALACION CONSISTENTE | SSD UC15 S3 | UC15-S3-P1..P2 |
| 18 | UC15 Instalar y actualizar el framework | S4 DISCREPANCIA INSTALADO DECLARADO | SSD UC15 S4 | UC15-S4-P1..P2 |
| 19 | UC05 Ejecutar la transición | S1 TRANSICION NO DISPONIBLE EN V1 | SSD UC05 S1 | UC05-S1-P1..P3 |
| 20 | UC05 Ejecutar la transición | S2 FLUJO PLANIFICADO DE TRANSICION (TBD) | SSD UC05 S2 | UC05-S2-P1..P9 |

## 1. Domain-to-Software Transformation Map

E6 maps the new query concepts (UC17/UC18) and reuses the E1-E5 design mappings for the six
elevated slice use cases (UC10, UC03, UC01, UC04, UC15, UC05); no new package or class is
required, only new operations on `PhaseDriver`.

| Domain Concept | Software Class/Interface | Divergence | Rationale |
|---|---|---|---|
| ProcessStatus | `PhaseDriver` (`inspectProcessStatus`, `readProcessState`, `listOtherDomains`, `listActiveDomains`) + `StateDocument` + `ArtifactIndex` + `DomainPaths` | split/derived | Read-only status view derived from existing working memory, artifact records and domain list; no persisted copy (I47, AD-023). |
| ApprovalEvidence | `PhaseDriver` (`getApprovalEvidence`, `readApprovals`, `readJournalDecisions`, `rebuildJournalIndex`) + `StateDocument` (`approvals`) + `JournalIndex` | split/derived | Consultable audit record built from stored ApprovalRecord entries and journal entries on read; missing index rebuilt/read (I48, AD-024). |
| Domain | `DomainPaths` + `DomainConfig` + `StateDocument` | split | Active domain resolution and foreign-domain isolation; `listDomains` enumerates registered domains without reading their memory (I25, I47). |
| Router and SessionBinding | `DomainPaths` (`resolveActiveDomain`, `listDomains`) | none | Existing domain selection precedence is reused by status/evidence queries; ambiguous selection returns `activeDomainRequired`. |
| Approval | `StateDocument.approvals` + `ApprovalRegistry` (`recordApproval`) | split | ApprovalRecord exposes phase, step, canonical token and date for evidence; no duplicate storage (I5, I48). |
| JournalEntry and JournalIndex | `JournalRecord` + `JournalIndex` (`entries`, `rebuild`) | split | Journal decisions are read through the derived index or rebuilt from the journal directory if missing (I13, I14, I35, I48). |
| Step and Iteration | `StateDocument` (`currentStep`, `pendingSteps`, `approvedSteps`) + `FlowManifest` | split | Status reports active/pending steps and iteration phase from working memory without duplicating state (I30, I47). |
| Artifact | `ArtifactRecord` + `ArtifactIndex` | split | Pending artifacts are derived from artifact records; query is read-only (I47). |
| Transition, DeliveryStep, DeliveryRecord | `PhaseDriver` (`startTransition`, `verifyDeliveryStep`, `closeTransition`, `checkTransitionManifest`) + `StateDocument` + `JournalRecord` | split | Existing E5 mapping reused; UC05 upgrade keeps TBD EP-005 and adds DSD/UCR (AD-020, AD-025). |
| Command, Subagent, PortabilityCheck, Adapter | `AdapterSurface` | embedded/renamed | Existing E5 mapping reused; UC13 remains full and UC10/UC03/UC01/UC04/UC15/UC05 upgrades add no adapter change. |
| Publication, MethodRevision, Installation | `PhaseDriver` (`publishVersion`, `verifyIterationClosed`, `tagRevision`) + `Installation` + `SchemaCatalog` + `LedgerDocument` | split/embedded | Existing E4/E5 mapping reused. |
| FlowMap and FlowManifest, Contract, Schema | `FlowMap` + `FlowManifest` + `ContractDocument` + `SchemaCatalog` | split | Existing E1-E5 mappings reused for validation, porting and publication. |
| SeedMirror and ParityCheck | `DomainPaths.seedMirrorPath` + `ParityChecker` | split/embedded | Existing E4 mapping reused; `checkParity` is called by publication gate. |

## 2. Responsibility Assignment Matrix

| Software Class | Knowing Responsibilities | Doing Responsibilities | Driven By |
|---|---|---|---|
| `PhaseDriver` | Active domain cursor, working state, publication/transition/extension coordination, query results | `startIteration`/`closeIteration` wrappers for UC03; `inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains` for UC17; `getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex` for UC18; existing E2-E5 operations for slice scenarios | UC17 S1-S3; UC18 S1-S3; UC03 S1; UC01 S1-S3; UC04 S1-S2; UC05 S1-S2; I5, I13, I14, I25, I30, I35, I47, I48; AD-023, AD-024, AD-025 |
| `CheckEngine` | Declarative checks bound to steps/artifacts | `validateArtifact`, `locateArtifact`, `applyChecks` for UC10 validation scenarios | UC10 S1-S2; I18, I19 |
| `DomainPaths` | Router, domain config, active-domain precedence, artifact paths, seed mirror path | `listDomains`, `checkDomainEntry`, `registerRouterEntry`, `resolveActiveDomain`, `resolveDomainPaths` for UC01/UC17 and existing slice operations | UC01 S1-S2; UC17 S2-S3; I9, I25, I26, I27 |
| `SchemaCatalog` | Active schema, artifact definitions, templates, seed files | `schemaPath`, `templateFor`, `pathTemplate` for bootstrap/validation/publication | UC01 S1; UC04 S1; UC15 S1-S2; I15, I22 |
| `StateDocument` | Working memory (`current_step`, `pending_steps`, `approved_steps`, approvals, artifacts) | `currentStep`, `pendingSteps`, `approvedSteps`, `approvals`, `startIteration`, `completeIteration` for status/evidence/iteration flows | UC03 S1; UC17 S1-S2; UC18 S1-S3; I13, I30, I47, I48 |
| `ArtifactIndex` | Derived inventory of artifacts and batch verification | `buildIndex`, `verifyBatch` where artifact state is materialized; optional derived index | UC17 S1; UC03 S1; I35, I47 |
| `ApprovalRegistry` | Gate grammar, approval order and approval records | `isValidToken`, `checkOrder`, `recordApproval` for approval and evidence flows | UC03 S1; UC18 S1-S3; I1-I5 |
| `JournalIndex` | Derived list of journal entries for an iteration | `entries`, `rebuild` for approval-evidence query and its missing-index fallback | UC18 S1, S3; I14, I35, I48 |
| `ApprovalRecord` | Phase, step, canonical token, token, hashes and date | Expose approval fields included in `ApprovalEvidence` results | UC18 S1-S2; I5, I48 |
| `JournalRecord` | Note type, step, date, chars, raw evidence, file | Supply journal decision content included in `ApprovalEvidence` and transition/iteration closure evidence | UC05 S2; UC03 S1; UC18 S1-S2; I13, I14, I48 |
| `LedgerDocument` | Iteration records, dates, reliability and effective days | `recordFor`, `closeIteration` for iteration closure and publication evidence | UC03 S1; UC04 S1; UC05 S2; UC15 S1; I8, I45 |
| `Installation` | Installed/declared revision and installation status | `installFramework`, `updateFramework`, `verifyInstallation` for UC15 scenarios | UC15 S1-S4; I40, I41 |
| `FlowManifest` | Phase routes, steps, gates, checks and budgets | `stepRoute`, `checkSpec`, `compareMapAndManifest` support slice validation/construction/transition status | UC04 S1-S2; UC05 S1-S2; UC10 S1-S2; UC17 S1; I6, I30, I36 |
| `FlowMap` | Readable phase map (`phase`, `stepIds`) | Keep readable map aligned with FlowManifest in slice/design traces | UC04 S1-S2; UC05 S1-S2; UC10 S1-S2; I36 |
| `ContractDocument` | Cross-cutting and step contract rules | Supply contract content verified in slice upgrade and full design scenarios | UC01 S1-S3; UC03 S1; UC10 S1-S2; I22, I44 |
| `ParityChecker` | Schema mirror and flow copies, parity findings | `checkParity` remains read-only for method/publication scenarios | UC16 (reused); I21, I38, I39 |
| `AdapterSurface` | CLI surface and portability mappings | `portFlow`, `verifyAdapterContracts` remain from E5 for full UC13 | E5 reused; I23, I24, I44 |
| `ArtifactRecord` | Artifact id, path, status and lifecycle fields | Remain unchanged by read-only status/evidence queries and slice DSD flows | UC10; UC17; UC18; I12, I47 |

## 3. Postcondition Traceability Matrix

| OC Ref | Postcondition | Satisfied By | Status |
|---|---|---|---|
| UC17-S1-P1 | La consulta devolvio `processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)` con el dominio activo resuelto (I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC17-S1-P2 | El estado incluye `phase`, `iteration`, `activeStep`, los `pendingSteps` y los artefactos pendientes del dominio activo, derivados de `StateDocument`/`Artifact` sin persistir una copia nueva (I30, I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC17-S1-P3 | No se modifico estado, aprobaciones, artefactos ni journal; no se creo ninguna `JournalEntry` (I33, I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC17-S2-P1 | La consulta devolvio `processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)` y distinguio el dominio activo de los demas dominios registrados (I25, I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC17-S2-P2 | Los demas dominios se listan sin leer ni modificar su estado, journal ni artefactos; la seleccion activa no cambia (I32, I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC17-S2-P3 | No se modifico estado, aprobaciones, artefactos ni journal (I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC17-S3-P1 | La operacion se rechazo con `activeDomainRequired(registeredDomains)` sin elegir un dominio por su cuenta (I25, I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC17-S3-P2 | No se leyo estado, journal ni artefactos de ningun dominio y no se cambio la seleccion activa (I25, I32, I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC17-S3-P3 | No se creo ni modifico estado, aprobaciones, artefactos ni journal (I47). | `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `StateDocument`; `DomainPaths.listDomains`; `ArtifactIndex` | Assigned |
| UC18-S1-P1 | La operacion devolvio `approvalEvidence(approvals, journalEntries)` como registro consultable del dominio activo (I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC18-S1-P2 | Cada `Approval` incluido expone phase, step, canonical token y fecha, y cada decision relacionada del journal se incluye desde `JournalIndex` sin reconstruir memoria (I5, I13, I14, I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC18-S1-P3 | La consulta fue read-only: no se modifico estado, aprobaciones, journal ni artefactos; no se creo ni edito ninguna `JournalEntry` (I14, I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC18-S2-P1 | La operacion devolvio `approvalEvidence(approvals=[], journalEntries=decisions)` con aprobaciones vacias y las decisiones de journal disponibles (I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC18-S2-P2 | La ausencia de aprobaciones no produce error ni inventa entradas que no existan en los registros consultables (I5, I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC18-S2-P3 | La consulta fue read-only: no se modifico estado, aprobaciones, journal ni artefactos (I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC18-S3-P1 | Si el indice derivado del journal faltaba, se reconstruyo a partir del directorio antes de devolver `approvalEvidence(approvals, journalEntries)` (I35, I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC18-S3-P2 | La evidencia devuelta conserva phase, step, canonical token, fecha y decisiones del journal sin modificar aprobaciones, journal ni estado; el indice derivado del journal puede reconstruirse o leerse del directorio (I5, I14, I35, I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC18-S3-P3 | No se modifico estado, aprobaciones, artefactos ni ninguna `JournalEntry` (I48). | `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild` | Assigned |
| UC10-S1-P1 | El `Artifact` se localizo desde el estado con la ruta del `Schema` activo, sin rutas hardcodeadas (I11, I17). | `CheckEngine.validateArtifact`/`locateArtifact`/`applyChecks`; result `validationResult` | Assigned |
| UC10-S1-P2 | Se evaluaron todos los `Check` declarados para el `Step` y los vinculados al `ArtifactDefinition`; ninguno se salto en silencio (I19). | `CheckEngine.validateArtifact`/`locateArtifact`/`applyChecks`; result `validationResult` | Assigned |
| UC10-S1-P3 | El resultado devuelto fue `validationResult(noErrors, warnings)`: `errors` vacio y avisos separados; el artefacto puede pedir gate (I18). | `CheckEngine.validateArtifact`/`locateArtifact`/`applyChecks`; result `validationResult` | Assigned |
| UC10-S1-P4 | Ningun atributo del `Artifact`, del `Step` ni de la `Iteration` cambio de valor. | `CheckEngine.validateArtifact`/`locateArtifact`/`applyChecks`; result `validationResult` | Assigned |
| UC10-S2-P1 | Cada `Check` declarado incumplido produjo una entrada en `errors` del `validationResult(errors, warnings)`; ninguno de ellos se reporto como aviso (I18). | `CheckEngine.validateArtifact`/`locateArtifact`/`applyChecks`; result `validationResult` | Assigned |
| UC10-S2-P2 | La repeticion con el `correctedArtifact` re-evaluo los mismos `Check` y devolvio `noErrors`; la operacion no modifico ningun atributo del `Artifact`, del `Step` ni de la `Iteration` (I19). | `CheckEngine.validateArtifact`/`locateArtifact`/`applyChecks`; result `validationResult` | Assigned |
| UC03-S1-P1 | Se creo una nueva `Iteration` con identificador `E<n>` asociada a la `Phase` elaboration y al `Domain`; su `status` paso a `in_progress` (I7). | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC03-S1-P2 | La `Iteration` quedo registrada en el `Ledger` con estado `in_progress`, fiabilidad `open` y sin inclusion en la media (I8). | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC03-S1-P3 | `resolveCurrentStep` dejo como paso actual el primer `Step` pendiente del alcance; el resultado devolvio `currentStep(step, contract)` (I6). | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC03-S1-P4 | No se creo ni modifico ningun `Artifact`. | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC03-S1-P5 | `recordHistoryAndAudit` creo las nuevas `JournalEntry` de cierre asociadas a la `Iteration` (I13, I14). | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC03-S1-P6 | El registro de la `Iteration` en el `Ledger` se actualizo: `status` paso a closed, con fechas reales, fiabilidad y dias efectivos; queda fuera de reapertura (I8). | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC03-S1-P7 | La `Iteration` paso de `in_progress` a `completed` y no se reabre (I7, I8). | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC03-S1-P8 | El resultado devolvio `iterationSummary(approvedSteps, evidence)`. | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC03-S1-P9 | Ningun `Artifact` cambio de estado en esta operacion. | `PhaseDriver.startIteration`/`closeIteration`/`resolveCurrentStep`/`approveStep`/`persistStep`; `CheckEngine.validateArtifact`; `ApprovalRegistry.recordApproval`; `LedgerDocument.closeIteration`; `StateDocument.completeIteration` | Assigned |
| UC01-S1-P1 | Se registro un nuevo `Domain` en el `Router` con su `configPath` y su `Schema` activo, como unica entrada para ese dominio (I9, I15, I26, I27). | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S1-P2 | El `Domain` quedo con `phase: inception`, `iteration: I1`, `status: in_progress` y el primer `Step` pendiente de la `Phase` inception (I7, I29). | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S1-P3 | El `Schema` activo del `Domain` quedo copiado desde el seed del metodo en la version correspondiente al stack detectado; el stack detectado quedo registrado en la `Evidence` del arranque (I21, I29). | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S1-P4 | `resolveFirstStep` dejo el primer `Step` pendiente como paso actual; el resultado devolvio `projectInitialized(domain, stack, currentStep)` (I6, I29). | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S1-P5 | No se creo ningun `Artifact` de dominio antes de que el proyecto quedara inicializado. | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S2-P1 | La operacion se rechazo con `domainAlreadyRegistered(domain)` (I26). | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S2-P2 | No se creo ni modifico ninguna entrada del `Router`, ni el `Schema` ni el `Domain`; el seed y el estado existentes permanecieron intactos. | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S2-P3 | No se ofrecio ningun `Step` como actual ni se creo ningun `Artifact`. | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S3-P1 | La operacion devolvio `stackUndetected(repository)` sin copiar el seed del metodo ni registrar el `Domain` (I27, I29). | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S3-P2 | No se creo ninguna entrada en el `Router` y no se inicializo un estado inicial para el proyecto. | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC01-S3-P3 | No se creo ningun `Artifact` ni se ofrecio un `Step` como actual. | `PhaseDriver.startProject`; `DomainPaths`/`SchemaCatalog`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep` | Assigned |
| UC04-S1-P1 | `TBD (EP-005)`: la `Iteration` de construccion quedo asociada a la `Phase` construction y al `Domain`, con estado `in_progress`, y quedo registrada en el `Ledger` como abierta (I7, I8). | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S1-P2 | `TBD (EP-005)`: `resolveCurrentStep` dejo como paso activo el primer `Step` declarado por el manifiesto de construccion y el resultado devolvio `currentStep(step, contract)` (I6, I30). | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S1-P3 | No se creo ni modifico ningun `Artifact` en esta operacion. | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S1-P4 | `TBD (EP-005)`: la `Evidence` aportada por el Agente quedo asociada al `Step` y registrada en una `JournalEntry` de la `Iteration`. | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S1-P5 | `TBD (EP-005)`: el resultado devolvio `verificationResult(errors, warnings)`; si habia errores, el `Step` permanecio pendiente y no se creo ninguna `Approval` (I3, I18). | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S1-P6 | No se modifico `current_step` ni `approved_steps` en esta operacion. | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S1-P7 | `TBD (EP-005)`: la verificacion de la `Iteration` quedo registrada como `Evidence` en una `JournalEntry` de cierre (I13, I14). | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S1-P8 | `TBD (EP-005)`: el registro de la `Iteration` en el `Ledger` paso a `closed` con fechas reales, fiabilidad y dias efectivos; la `Iteration` paso de `in_progress` a `completed` y no se reabre (I7, I8). | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S1-P9 | `TBD (EP-005)`: el resultado devolvio `iterationClosed(summary)`; ningun `Artifact` cambio de estado en esta operacion. | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S2-P1 | La operacion se rechazo con `constructionNotAvailable(phase)` (I31, EP-005). | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S2-P2 | No se creo ni modifico `Iteration`, `Step`, `Gate`, `Approval` ni `Artifact`; no se ofrecio ningun `Step` como actual ni se cargo ningun contrato (I6, I30, I31). | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC04-S2-P3 | No se creo ninguna `JournalEntry` ni se registro evidencia de inicio de construccion. | `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep` | Assigned |
| UC15-S1-P1 | Se creo una `Installation` del proyecto consumidor fijada a la `MethodRevision` indicada; `Installation.installedRevision` coincide con `MethodRevision.id` (I40, I41). | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S1-P2 | La `Installation` incluye metodo y ejecucion de la misma revision; el `SeedMirror` y el esquema activo quedan disponibles sin reescribir los `Artifact` de dominio existentes (I21, I40). | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S1-P3 | La operacion devolvio `frameworkInstalled(revision, method, execution)`; no se creo ni modifico ningun `Artifact`, `Approval` ni `JournalEntry` del dominio. | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S2-P1 | La `Installation` existente paso a fijar la nueva `MethodRevision`; `installedRevision` se actualizo a `revision` (I40). | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S2-P2 | El metodo y la ejecucion se actualizaron en la misma revision; los `Artifact` de dominio existentes conservaron su contenido y estado sin reescritura (I40). | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S2-P3 | La operacion devolvio `frameworkUpdated(revision)`; no se modifico `Approval`, `JournalEntry` ni `Ledger` del dominio. | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S3-P1 | `compareInstalledAndDeclaredRevision()` comparo la revision instalada con la declarada y encontro coincidencia (I41). | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S3-P2 | La operacion devolvio `installationConsistent(revision)`; ningun `Artifact`, `Approval`, `Schema` ni `Installation` fue modificado. | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S4-P1 | La operacion devolvio `installationMismatch(installedRevision, declaredRevision)` con ambas revisiones (I41). | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC15-S4-P2 | No se modifico `Installation`, `MethodRevision`, `Artifact`, `Approval` ni `Schema`; la discrepancia no se resolvio en silencio a otra revision (I41). | `Installation.installFramework`/`updateFramework`/`verifyInstallation`; `DomainPaths`; `SchemaCatalog` | Assigned |
| UC05-S1-P1 | La operacion se rechazo con `transitionNotAvailable(phase)` (I42, EP-005). | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S1-P2 | No se creo ni modifico `Transition`, `DeliveryStep`, `DeliveryRecord`, `Gate`, `Approval` ni `Artifact`; no se ofrecio ningun `DeliveryStep` como actual ni se cargo ningun contrato (I6, I30, I42). | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S1-P3 | No se creo ninguna `JournalEntry` ni se registro evidencia de inicio de transicion. | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P1 | `TBD (EP-005)`: la `Transition` del `Domain` quedo iniciada en estado `in_progress` y asociada a la `Phase` de transicion y al `Domain` (I7, I8, I42). | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P2 | `TBD (EP-005)`: quedo como activo el primer `DeliveryStep` declarado por el manifiesto de transicion y el resultado devolvio `currentDeliveryStep(step, contract)` (I6, I30, I42). | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P3 | No se creo ni modifico ningun `Artifact` en esta operacion. | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P4 | `TBD (EP-005)`: la `Evidence` aportada por el Agente quedo asociada al `DeliveryStep` y registrada en una `JournalEntry` de la iteracion (I13, I14, I43). | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P5 | `TBD (EP-005)`: el resultado devolvio `verificationResult(errors, warnings)`; si habia errores el `DeliveryStep` permanecio pendiente y no se creo ninguna `Approval` (I3, I18, I43). | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P6 | No se modifico `current_step` ni `approved_steps` en esta operacion. | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P7 | `TBD (EP-005)`: cada `DeliveryStep` de la transicion tiene su `Approval` y `Evidence` registradas y la verificacion de entrega quedo registrada como `Evidence` en una `JournalEntry` de cierre (I13, I14, I43). | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P8 | `TBD (EP-005)`: se creo el `DeliveryRecord` de lo entregado, la `Transition` paso a `completed` y el registro de la iteracion en el `Ledger` cerro con fechas reales, fiabilidad y dias efectivos sin reabrirse (I7, I8, I43). | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |
| UC05-S2-P9 | `TBD (EP-005)`: el resultado devolvio `deliveryRecorded(record)`; ningun `Artifact` cambio de estado en esta operacion. | `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument` | Assigned |

**TBD rationale:** none in the traceability matrix; all 78 postconditions across the 8 E6 UCs are assigned (0 TBD). Upgraded slices retain their original postcondition references from E1-E5 contracts; UC04 and UC05 preserve their `TBD (EP-005)` wording in the contracts while the design maps them to existing classes and the E3/E5 frontier scenarios.

## 4. Pattern Candidate List

| Hotspot | Domain Evidence | Candidate Pattern | Intent Fit | Participant Mapping |
|---|---|---|---|---|
| Multiple read-only queries (status and approval evidence) over state, approvals and journal | UC17 S1-S3, UC18 S1-S3, I47, I48; queries should not duplicate state or expose internals | Facade | Provides a simple read-only query surface over existing memory collaborators without duplicating state | Facade: `PhaseDriver`; Subsystem: `StateDocument`, `ArtifactIndex`, `ApprovalRegistry`, `JournalIndex`, `DomainPaths` |
| Derived ProcessStatus and ApprovalEvidence result payloads | UC17/UC18; read models are computed on read and not persisted | Query Object / Projection | Encapsulates the query result data as a derived view rather than a stored record | Query: `PhaseDriver.inspectProcessStatus`/`getApprovalEvidence`; Projections: `ProcessStatus`, `ApprovalEvidence`; Source: state/approvals/journal |
| Ambiguous active domain when several domains are registered | UC17 S3, I25; explicit failure instead of choosing a domain | Special Case (activeDomainRequired) | Returns a named rejection result without auto-selecting or reading another domain | `PhaseDriver.listActiveDomains` -> result `activeDomainRequired(registeredDomains)` |

## 5. Transformation Rationale

- **Read-only query facade stays in `PhaseDriver`.** UC17 and UC18 add `inspectProcessStatus`, `readProcessState`, `listOtherDomains`, `listActiveDomains`, `getApprovalEvidence`, `readApprovals`, `readJournalDecisions` and `rebuildJournalIndex` (NEW in E6 operations) over existing `StateDocument`, `ArtifactIndex`, `ApprovalRegistry`, `JournalIndex` and `DomainPaths`. No new class or package is required; query results stay derived on read (AD-023, AD-024, I47, I48).
- **ProcessStatus and ApprovalEvidence are embedded result payloads.** They expose phase, iteration, active/pending steps, pending artifacts, approvals with token/date and journal decisions without persisting duplicate state or caching audit data; missing journal index uses the existing `JournalIndex.rebuild`/directory fallback (I35, I48).
- **Slice-to-full upgrades reuse existing design mappings.** UC10 (`CheckEngine`), UC03 (`PhaseDriver` + collaborators), UC01 (`PhaseDriver`/`DomainPaths`/`SchemaCatalog`), UC04 (`PhaseDriver` construction boundary), UC15 (`Installation`) and UC05 (`PhaseDriver` transition boundary) map their existing E1-E5 Operation Contracts and postconditions to existing classes; only two `PhaseDriver` wrapper operations (`startIteration(domain)`, `closeIteration(domain)`) are added for UC03, and UC04/UC05 keep their EP-005 TBDs (AD-025).
- **No new package or classifier in E6.** The 6 package diagrams keep 21 packages and 48 edges; the 11 class diagrams stay at 25 classifiers with `PhaseDriver` gaining 10 NEW in E6 operations; DSDs grow by 20 (14 slice-upgrade scenarios + 3 UC17 + 3 UC18) to 58 total after 9B.
- **Pattern candidates are tied to evidence.** Facade (read-only query surface), Query Object/Projection (derived result payloads) and Special Case (`activeDomainRequired`) are candidates; no class explosion is forced in 9B.

## 6. Operation Name Registry

| SSD Operation | Design Operation / Entry Point | Classifier / Owner |
|---|---|---|
| UC17 `inspectProcessStatus()` | `PhaseDriver.inspectProcessStatus` + `readProcessState` + `listOtherDomains` + `listActiveDomains` | `PhaseDriver` (NEW in E6 operation) |
| UC18 `getApprovalEvidence()` | `PhaseDriver.getApprovalEvidence` + `readApprovals` + `readJournalDecisions` + `rebuildJournalIndex` | `PhaseDriver` (NEW in E6 operation) |
| UC10 `validateArtifact(step, artifact)` | `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks` | `CheckEngine` (existing) |
| UC03 `startIteration(domain)` / `closeIteration(domain)` | `PhaseDriver.startIteration` / `closeIteration` (+ `resolveCurrentStep`, `approveStep`, `persistStep`) | `PhaseDriver` (NEW in E6 wrappers) |
| UC01 `startProject(idea, context)` | `PhaseDriver.startProject` + `DomainPaths` + `SchemaCatalog` + `StateDocument` | `PhaseDriver` (existing) |
| UC04 `startConstructionIteration(domain)` / `verifyConstructionStep` / `closeConstructionIteration` | `PhaseDriver` E3 operations | `PhaseDriver` (existing, TBD EP-005) |
| UC15 `installFramework(revision)` / `updateFramework(revision)` / `verifyInstallation()` | `Installation` E4 operations | `Installation` (existing) |
| UC05 `startTransition(domain)` / `verifyDeliveryStep(step, evidence)` / `closeTransition(domain)` | `PhaseDriver` E5 operations | `PhaseDriver` (existing, TBD EP-005) |

`validateArtifact`, `approveStep` and `persistStep` reuse the existing UC10/UC06/UC11 operations in the UC03/UC04 flows.

## 7. Design Operations NEW in E6

| Design Operation | Class | Package | Scenario / Registry Use |
| :--- | :--- | :--- | :--- |
| `startIteration(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC03 S1; registry wrapper |
| `closeIteration(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC03 S1; registry wrapper |
| `inspectProcessStatus()` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC17 S1-S3; registry |
| `readProcessState(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC17 S1-S2 (self) |
| `listOtherDomains(activeDomain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC17 S2 (self) |
| `listActiveDomains()` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC17 S2-S3 (self) |
| `getApprovalEvidence()` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC18 S1-S3; registry |
| `readApprovals()` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC18 S1-S3 (self) |
| `readJournalDecisions()` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC18 S1-S3 (self) |
| `rebuildJournalIndex()` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC18 S3 (self) |

## Validation Checklist

- [x] Every domain concept in scope mapped to a software class/interface
- [x] Every divergence from the domain model explicitly justified
- [x] Every software class has at least one responsibility assigned
- [x] Every Operation Contract postcondition covered in the traceability matrix (78 of 78)
- [x] Unassigned postconditions explicitly marked as TBD with rationale (0 TBD)
- [x] Every pattern candidate has problem evidence from the domain model
- [x] Pattern participants mapped to domain concepts
- [x] Transformation consistent with package boundaries from step 8
- [x] Traceability preserved from design elements back to domain concepts
- [x] Method signatures, algorithms, and implementation details are absent
- [x] New design operations in E6 are marked `NEW in E6` in class diagrams and recorded in section 7
