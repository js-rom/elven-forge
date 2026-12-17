# Domain-to-Design Transition - E2

- [Iteration Plan](../../08%20Project%20Management/02%20E2%20Plan.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Package diagram](./elvenforge.packageDiagram.plantuml)

## Scenario Queue

| # | Use Case | Scenario | SSD Ref | OC Ref |
|---|---|---|---|---|
| 1 | UC08 Gestionar los dominios del repositorio | S1 ALTA Y CONSULTA DE DOMINIO | SSD UC08 S1 | UC08-S1-P1..P6 |
| 2 | UC08 Gestionar los dominios del repositorio | S2 CAMBIO DE DOMINIO ACTIVO | SSD UC08 S2 | UC08-S2-P1..P3 |
| 3 | UC08 Gestionar los dominios del repositorio | S3 CONFIGURACION DE DOMINIO INVALIDA | SSD UC08 S3 | UC08-S3-P1..P3 |
| 4 | UC08 Gestionar los dominios del repositorio | S4 DOMINIO ACTIVO AMBIGUO | SSD UC08 S4 | UC08-S4-P1..P2 |
| 5 | UC08 Gestionar los dominios del repositorio | S5 PIN DE SESION DESCONOCIDO | SSD UC08 S5 | UC08-S5-P1..P2 |
| 6 | UC02 Ejecutar la fase de inception | S1 FLUJO PRINCIPAL DE INCEPTION | SSD UC02 S1 | UC02-S1-P1..P13 |
| 7 | UC02 Ejecutar la fase de inception | S2 GATE RECHAZADO | SSD UC02 S2 | reuses UC06 approveStep rejection |
| 8 | UC02 Ejecutar la fase de inception | S3 CHECK INCUMPLIDO | SSD UC02 S3 | reuses UC10 validateArtifact |
| 9 | UC02 Ejecutar la fase de inception | S4 LOTE DE PERSISTENCIA INCOMPLETO | SSD UC02 S4 | UC02-S4-P1..P4 |
| 10 | UC01 Iniciar un proyecto UP | S1 INICIO DE PROYECTO | SSD UC01 S1 | UC01-S1-P1..P5 |
| 11 | UC01 Iniciar un proyecto UP | S2 DOMINIO YA REGISTRADO | SSD UC01 S2 | UC01-S2-P1..P3 |
| 12 | UC01 Iniciar un proyecto UP | S3 STACK NO DETECTADO | SSD UC01 S3 | UC01-S3-P1..P3 |

## 1. Domain-to-Software Transformation Map

| Domain Concept | Software Class/Interface | Divergence | Rationale |
|---|---|---|---|
| Domain | `DomainPaths` + `DomainConfig` | split | Resolution algorithm is separated from configuration values; router entry holds configPath and resolution derives state/journal/artifacts (I9, AD-001, AD-011). |
| Router | `DomainPaths` (router file as data) | split / renamed | The router is configuration data consumed by DomainPaths; resolution precedence and validation live in the class (I25, I26, AD-011). |
| SessionBinding | `SessionPin` | renamed | A session pin is a binding file under .atl/sessions; SessionPin owns its lifecycle without changing domain state (I25, AD-009). |
| Schema | `SchemaCatalog` | renamed | Catalog of artifact specs, disciplines, templates and instructions; resolves active schema and seed metadata (I27, AD-006). |
| Discipline | `SchemaCatalog` (grouping field) | attribute-to-field | A discipline is a grouping label without behavior. |
| ArtifactDefinition | `SchemaCatalog` (`ArtifactSpec`) | renamed | Schema-level spec: id, pathTemplate, template, instruction, requires. |
| Artifact | `ArtifactRecord` + `DomainPaths` | split | Lifecycle and status live in the state record; path resolution is delegated to DomainPaths (Information Expert). |
| Phase | `FlowManifest` (`PhaseManifest`) | data record | A phase is routing configuration (steps, gates); no behavior beyond the manifest. |
| Iteration | `StateDocument` + `LedgerDocument` | split | Live cursor of the iteration vs historical record in the ledger. |
| Step | `FlowManifest` (`StepRoute`) + `StepContractDocument` | split | Routing metadata (produces, gates) vs the step contract loaded on demand (I27). |
| Gate | `FlowManifest` (`GateToken`) + `ApprovalRegistry` | split | Token grammar and aliases are declared in the manifest; normalization lives in the registry. |
| Approval | `ApprovalRecord` (managed by `ApprovalRegistry`) | renamed | Record carries canonical, token, hashes and date; the registry owns order and idempotency (I4, I5). |
| Budget | `FlowManifest` (`BudgetSpec`) | data record | Procedural allowance read from the budgets manifest. |
| JournalEntry | `JournalRecord` + `JournalIndex` | split | Note file vs derived index of notes for an iteration (I13, I14). |
| Ledger | `LedgerDocument` | renamed | Cross-iteration record with scope, dates, reliability and calibration (I8). |
| Evidence | embedded attribute (`JournalRecord.raw`, document references) | attribute-to-field | Evidence has no behavior yet; a class would be anemic. |
| Check | `FlowManifest` (`CheckSpec`) + `CheckEngine` | split | Declarative check spec vs evaluation engine (I18, I19). |
| Rubric | `RubricDocument` | none | Advisory criteria document, read by the reviewer (I20). |
| Contract | `ContractDocument` | none | Cross-cutting agreement document (roles, evidence, staging, handoff). |
| Skill | `SkillManifest` | renamed | Identity and description from front matter plus procedure text (I24). |
| Adapter | `AdapterSurface` | renamed | CLI mapping surface documented in the adapter package (I23). |
| Domain.configPath | `DomainConfig.config_path` | attribute-to-field | Config key as persisted in the router domain config. |
| Domain.artifactsRoot | `DomainConfig.artifacts_root` | attribute-to-field | Config key as persisted; empty means the domain directory (I10). |
| Artifact.status | `ArtifactRecord.status` | none | Lifecycle value: not_started, in_progress, approved, persisted, refined (I12). |
| JournalEntry -> Iteration | journal/{iteration}/notes + `JournalIndex` | association-to-folder | Iteration is the journal directory key; no object reference. |
| SessionBinding.domain | `SessionPin` -> `DomainPaths` resolution | association-to-reference | The pin names the domain; DomainPaths resolves the domain entry and rejects unknown pins (I25). |

## 2. Responsibility Assignment Matrix

| Software Class | Knowing Responsibilities | Doing Responsibilities | Driven By |
|---|---|---|---|
| `DomainPaths` | Router entries, config_path rule, artifacts_root rule, schema candidates, precedence chain | Resolve domain directory, artifacts_root and artifact paths; validate domain config and schema; return registered domains/active domain errors; reject unknown pin or ambiguity | UC08-S1-P1..P6, UC08-S2-P1..P3, UC08-S3-P1..P3, UC08-S4-P1..P2, UC08-S5-P1..P2, UC01-S1-P1, UC01-S2-P1, UC01-S3-P1; I9, I25, I26, I27 |
| `SessionPin` | Session id, binding file path under .atl/sessions | Read, write and clear the session domain pin; reject unknown session binding | UC08-S2-P1, UC08-S5-P1..P2; I25 |
| `DomainConfig` | Domain id, schema, artifacts_root, config_path, context, rules, tdd | Hold configuration values used by DomainPaths and PhaseDriver | UC08-S1-P2, UC01-S1-P1..P2; I9, I10 |
| `SchemaCatalog` | Artifact specs, disciplines, templates, instructions, seed metadata | Resolve active schema path; validate schema existence; supply seed for project start | UC08-S1-P2, UC08-S3-P1, UC02-S1-P5..P6, UC01-S1-P3; I15, I17, I21, I27 |
| `FlowManifest` | Phase routing, step routes, gate tokens and aliases, check specs, budgets | Supply declarative routing, gate, check and budget data to engines and drivers | UC02-S1-P3, UC02-S1-P4; I1, I6, I22 |
| `PhaseDriver` | Current phase, iteration, step; routing rules; storage convention; closure rules | Coordinate startProject/startInception/persistBatch/closeInception; apply step advances; write files; record journal notes; verify batch before closure | UC02-S1-P1..P13, UC02-S4-P1..P4, UC01-S1-P1..P5, UC01-S2-P1..P3, UC01-S3-P1..P3; I6, I7, I8, I12, I13, I28, I29 |
| `StateDocument` | Phase, iteration, status, current step, approvals, artifact records | Serialize and parse domain state; apply current step, approvals and artifact status updates; keep no history | UC02-S1-P1, UC02-S1-P4, UC02-S1-P12, UC01-S1-P2, UC01-S1-P5; I7, I13 |
| `LedgerDocument` | Iteration records: status, dates, scope, reliability, calibration, effective days | Record open/closed iterations; verify inception closure evidence | UC02-S1-P2, UC02-S1-P11..P12, UC08-S3-P3; I8, I28 |
| `ApprovalRegistry` | Gate manifest (tokens, aliases, subgates), order rule, approvals block | Normalize token, check order, record approval idempotently; reject invalid token | UC02-S2 (reuses UC06); I1-I5 |
| `ApprovalRecord` | Phase, step, canonical token, token, draft_hash, persisted_hash, at | Hold one approval entry in StateDocument | UC02-S1-P4, UC02-S2 (reuses UC06); I4, I5 |
| `JournalRecord` | Type, step, date, chars, raw evidence, file | Hold one append-only step or artifact note of an iteration | UC02-S1-P6, UC02-S1-P10, UC02-S4-P2, UC01-S1-P3; I13, I14 |
| `JournalIndex` | Iteration entries (chars, date, file, step, type) | List notes of the iteration as derived data | UC02-S1-P6; I14 |
| `ArtifactRecord` | Id, path, status, created_at_step, refined_at_steps, depends_on | Hold lifecycle of one artifact instance; preserve approved status on failure | UC02-S1-P7, UC02-S1-P9, UC02-S4-P1, UC01-S1-P5; I12, I15 |
| `ArtifactIndex` | State artifact entries and filesystem files; journal refs | Build derived artifact index; verifyBatch checks batch completeness and reports pendingArtifacts | UC02-S1-P8, UC02-S4-P3..P4; I12, I28 |
| `CheckEngine` | Step-check and shared-check manifests; artifact path entry from state | Locate artifact from state and evaluate declared checks; separate errors and warnings | UC02-S3 (reuses UC10); I18, I19 |
| `StepContractDocument` | Contract sections of one step | Surface the working contract and rubric references of a step | UC02-S1-P3; I6 |
| `RubricDocument` | Criteria, weights and evidence expectations | Provide advisory grading criteria to the reviewer | UC02-S3 (reuses UC10); I20 |
| `ContractDocument` | Roles, evidence, staging, handoff and quality rules | Govern the inception handoff and persistence conventions | UC02-S1-P10; I13, I28 |
| `SkillManifest` | Skill identity (name, description, version) and procedure | Declare a portable capability loaded on demand | UC01-S1-P3; I24 |
| `AdapterSurface` | CLI surface: commands, subagents, adapter contract | Map CLI invocations and session pin commands onto orchestration and DomainPaths | UC08-S1..S5, UC01-S1..S3; AD-007, I23 |

## 3. Postcondition Traceability Matrix

| OC Ref | Postcondition | Satisfied By | Status |
|---|---|---|---|
| UC01-S1-P1 | Se registro un nuevo `Domain` en el `Router` con su `configPath` y su `Schema` activo, como unica entrada para ese dominio (I9, I15, I26, I27). | `DomainPaths` -> `DomainConfig` | Assigned |
| UC01-S1-P2 | El `Domain` quedo con `phase: inception`, `iteration: I1`, `status: in_progress` y el primer `Step` pendiente de la `Phase` inception (I7, I29). | `PhaseDriver` -> `StateDocument` | Assigned |
| UC01-S1-P3 | El `Schema` activo del `Domain` quedo copiado desde el seed del metodo en la version correspondiente al stack detectado; el stack detectado quedo registrado en la `Evidence` del arranque (I21, I29). | `SchemaCatalog`; `PhaseDriver` -> `JournalRecord` | Assigned |
| UC01-S1-P4 | `resolveFirstStep` dejo el primer `Step` pendiente como paso actual; el resultado devolvio `projectInitialized(domain, stack, currentStep)` (I6, I29). | `PhaseDriver.resolveFirstStep` | Assigned |
| UC01-S1-P5 | No se creo ningun `Artifact` de dominio antes de que el proyecto quedara inicializado. | `PhaseDriver`; `ArtifactRecord` unchanged | Assigned |
| UC01-S2-P1 | La operacion se rechazo con `domainAlreadyRegistered(domain)` (I26). | `DomainPaths` (`checkDomainEntry`) | Assigned |
| UC01-S2-P2 | No se creo ni modifico ninguna entrada del `Router`, ni el `Schema` ni el `Domain`; el seed y el estado existentes permanecieron intactos. | `DomainPaths`; `StateDocument` unchanged | Assigned |
| UC01-S2-P3 | No se ofrecio ningun `Step` como actual ni se creo ningun `Artifact`. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC01-S3-P1 | La operacion devolvio `stackUndetected(repository)` sin copiar el seed del metodo ni registrar el `Domain` (I27, I29). | `DomainPaths` (bootstrap validation) | Assigned |
| UC01-S3-P2 | No se creo ninguna entrada en el `Router` y no se inicializo un estado inicial para el proyecto. | `DomainPaths`; `StateDocument` unchanged | Assigned |
| UC01-S3-P3 | No se creo ningun `Artifact` ni se ofrecio un `Step` como actual. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC02-S1-P1 | Se creo una nueva `Iteration` con identificador `I<n>` asociada a la `Phase` inception y al `Domain`; su `status` paso a `in_progress` (I7). | `PhaseDriver` -> `StateDocument` | Assigned |
| UC02-S1-P2 | La `Iteration` quedo registrada en el `Ledger` con estado `in_progress`, fiabilidad `open` y sin inclusion en la media (I8). | `PhaseDriver` -> `LedgerDocument` | Assigned |
| UC02-S1-P3 | `resolveCurrentStep` dejo como paso actual el primer `Step` pendiente del alcance de inception; el resultado devolvio `currentStep(step, contract)` (I6, I29). | `PhaseDriver` (`StateDocument`, `FlowManifest`) | Assigned |
| UC02-S1-P4 | No se creo ni modifico ningun `Artifact`. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC02-S1-P5 | Cada `Artifact` de `artifacts` quedo asociado a su ruta resuelta `{artifacts_root}/{path}` del `Schema` activo con los placeholders sustituidos; su fichero existe en esa ruta (I10, I11, I17). | `PhaseDriver` with `DomainPaths` and `SchemaCatalog` | Assigned |
| UC02-S1-P6 | Se creo una nueva `JournalEntry` de tipo `step-note` asociada a la `Iteration` con la evidencia y las rutas escritas (I13, I14). | `PhaseDriver` -> `JournalRecord`, `JournalIndex` | Assigned |
| UC02-S1-P7 | El atributo `status` de cada `Artifact` de `artifacts` cambio de `approved` a `persisted` (I12). | `PhaseDriver` -> `ArtifactRecord` | Assigned |
| UC02-S1-P8 | `verifyBatch(approvedArtifacts, persistedArtifacts)` confirmo que todo artefacto aprobado quedo persistido; el resultado devolvio `batchPersisted(writtenPaths, batchComplete=true)` (I12). | `ArtifactIndex.verifyBatch` | Assigned |
| UC02-S1-P9 | No cambio el estado de ningun `Artifact` ajeno a `artifacts`. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC02-S1-P10 | Se creo la `JournalEntry` del relevo y quedo registrada la `Evidence` del handoff hacia la `Phase` elaboration (I13, I14, I28). | `PhaseDriver` -> `JournalRecord`, `ContractDocument` | Assigned |
| UC02-S1-P11 | El registro de la `Iteration` en el `Ledger` se actualizo a `status: closed` con fechas reales, fiabilidad y dias efectivos; queda fuera de reapertura (I8). | `LedgerDocument` | Assigned |
| UC02-S1-P12 | La `Iteration` paso de `in_progress` a `completed` y no se reabre (I7, I8). | `StateDocument`, `LedgerDocument` | Assigned |
| UC02-S1-P13 | El resultado devolvio `inceptionClosed(handoffContract)`; ningun `Artifact` cambio de estado en esta operacion (I28). | `PhaseDriver`; `ArtifactRecord` unchanged | Assigned |
| UC02-S4-P1 | El `Artifact` afectado (`failedArtifact`) permanecio en estado `approved`; los demas `Artifact` escritos correctamente pasaron a `persisted` (I12). | `PhaseDriver` -> `ArtifactRecord` | Assigned |
| UC02-S4-P2 | Se creo una nueva `JournalEntry` asociada a la `Iteration` cuyo resultado es `incompleteBatch` (I13, I14). | `PhaseDriver` -> `JournalRecord` | Assigned |
| UC02-S4-P3 | `verifyBatch(approvedArtifacts, persistedArtifacts)` devolvio `incompleteBatch(pendingArtifacts)` con `batchComplete=false`, bloqueando `closeInception` mientras queden pendientes (I12, I28). | `ArtifactIndex.verifyBatch` | Assigned |
| UC02-S4-P4 | Un reintento de `persistBatch(artifacts)` sobre `pendingArtifacts` solo escribe los que faltan. | `PhaseDriver` -> `ArtifactIndex`, `DomainPaths` | Assigned |
| UC08-S1-P1 | Se creo un nuevo `Domain` con `name=domain` y `configPath` y quedo asociado al `Router` como su unica entrada (I26). | `DomainConfig` + `DomainPaths` (`registerDomain`) | Assigned |
| UC08-S1-P2 | El `Domain` quedo asociado al `Schema` activo declarado en su configuracion; su directorio, estado, journal y raiz de artefactos se resolvieron desde el router (I9, I27). | `DomainPaths` -> `SchemaCatalog` (`resolveDomainPaths`) | Assigned |
| UC08-S1-P3 | El resultado devolvio `domainRegistered(domain, statePath, journalDir, artifactsRoot)`. | `DomainPaths.registerDomain` result | Assigned |
| UC08-S1-P4 | No se creo ni modifico ningun `Artifact` ni `Iteration`. | `DomainPaths`; `StateDocument` unchanged | Assigned |
| UC08-S1-P5 | El resultado devolvio `registeredDomains(domains, activeDomain)` con un elemento por cada `Domain` registrado y el dominio activo cuando es unico (I26, I25). | `DomainPaths.listDomains` result | Assigned |
| UC08-S1-P6 | La operacion no creo ni modifico `Domain`, `Schema`, `Artifact`, `Iteration` ni `JournalEntry`. | `DomainPaths`; `StateDocument` unchanged | Assigned |
| UC08-S2-P1 | El `Domain` indicado quedo como dominio activo de la sesion o del repositorio; su `Schema` y `artifactsRoot` permanecieron sin cambios. | `SessionPin` + `DomainConfig` (activeDomain) | Assigned |
| UC08-S2-P2 | El resultado devolvio `activeDomainChanged(domain, statePath, journalDir, artifactsRoot)` resolviendo estado, journal y raiz de artefactos desde el router (I9). | `DomainPaths` + `SessionPin` | Assigned |
| UC08-S2-P3 | No se movieron ni modificaron `Artifact`, `Iteration`, `JournalEntry` ni `Ledger`. | `DomainPaths`; `StateDocument` unchanged | Assigned |
| UC08-S3-P1 | La operacion se rechazo con `invalidDomainConfig(configPath)` porque la configuracion no es legible o no declara un `Schema` activo existente (I27). | `DomainPaths` (`validateDomainConfig`) | Assigned |
| UC08-S3-P2 | No se creo ningun `Domain` ni entrada en el `Router`; si existia una entrada previa valida, permanecio sin cambios (I26). | `DomainPaths`; `StateDocument` unchanged | Assigned |
| UC08-S3-P3 | No se creo ni modifico `Artifact`, `Iteration`, `JournalEntry` ni `Ledger`. | `DomainPaths`; `LedgerDocument` unchanged | Assigned |
| UC08-S4-P1 | La operacion devolvio `activeDomainRequired(registeredDomains)` con la lista de dominios registrados (I25). | `DomainPaths` (resolution chain) | Assigned |
| UC08-S4-P2 | No se eligio ningun dominio activo por defecto; el estado, journal y artefactos de cada dominio permanecieron sin cambios. | `DomainPaths`; `StateDocument` unchanged | Assigned |
| UC08-S5-P1 | La operacion se rechazo con `unknownSessionBinding(sessionId)` sin fallback a otro dominio (I25). | `SessionPin` + `DomainPaths` | Assigned |
| UC08-S5-P2 | No se modifico el `SessionBinding`, el `Router` ni ningun `Domain`; no se resolvio estado ni journal alternativo. | `SessionPin`; `DomainPaths` unchanged | Assigned |

## 4. Pattern Candidate List

| Hotspot | Domain Evidence | Candidate Pattern | Intent Fit | Participant Mapping |
|---|---|---|---|---|
| Domain resolution precedence across several active domains | `Router` + `SessionBinding` and precedence chain; ambiguous resolution returns activeDomainRequired, unknown pin fails without fallback (I25, I26; AD-009, AD-011; UC08 S1-S5) | Chain of Responsibility | Each source in flag -> UP_DOMAIN -> session pin -> unique active domain tries resolution and passes unresolved cases down the chain; failure is explicit | Handler: `DomainPaths`; ConcreteHandlers: CLI flag, `UP_DOMAIN`, `SessionPin`, unique active domain; Client: `PhaseDriver` |
| Inception iteration lifecycle and guarded closure | `Iteration` moves in_progress -> completed only after batchComplete and approvals (I7, I8, I12, I28; AD-012; UC02 S1/S4) | State | Guarded lifecycle transitions replace scattered conditional closure rules; invalid transitions are rejected | Context: `StateDocument`; States: not_started, in_progress, completed; Client: `PhaseDriver` |
| Schema location and seed lookup fallback | `SchemaCatalog` searches host, submodule and seed in sequence; missing active schema blocks registration and bootstrap (I21, I27; AD-006, AD-013; UC08 S3, UC01 S1/S3) | Strategy | Interchangeable lookup candidates behind one catalog interface; seed parity keeps candidates aligned | Context: `SchemaCatalog`; Strategies: host, submodule, seed; Client: `DomainPaths` |

## 5. Transformation Rationale

- **Router and SessionBinding map to DomainPaths and SessionPin.** Domain resolution is an algorithm over a precedence chain with explicit validation; the router file is configuration data consumed by DomainPaths and DomainConfig holds config values. This follows Information Expert and High Cohesion (AD-011, I25-I27). Trade-off: one extra class and one session binding file outside the repository.
- **Inception batch closure and project bootstrap stay in PhaseDriver with ArtifactIndex/SchemaCatalog/StateDocument.** There is no dedicated transaction or bootstrap class in v1; verifyBatch belongs to ArtifactIndex and seed/catalog data to SchemaCatalog. This follows Information Expert and keeps package boundaries unchanged (AD-012, AD-013); trade-off: PhaseDriver grows and may justify extraction if rules grow.
- **Declarative manifests and records remain the structural backbone.** Phase, Iteration, Step, Gate, Approval, Check, Rubric, Contract and Skill keep the E1 split into manifest records plus engines (`PhaseDriver`, `ApprovalRegistry`, `CheckEngine`); E2 adds no new package and only the `execution.* -> storage.conventions` edges in the package diagram. Trade-off: schema/template alignment and parity checks must guard changes.
- **Evidence stays embedded and SessionBinding is a binding reference, not a domain aggregate.** Evidence has no behavior in E2; SessionBinding names one domain and DomainPaths resolves it. This avoids anemic classes and follows Low Coupling; trade-off: session pin cleanup and router structural validation remain evolution points EP-007.
- **Pattern candidates are tied to evidence.** Chain of Responsibility, State and Strategy are proposed only where the domain model and approved decisions show a hotspot; they are candidates, not commitments, and no sequence or class details are designed here.

## 6. Operation Name Registry

| SSD Operation | Design Operation / Entry Point | Classifier / Owner |
|---|---|---|
| UC08 `registerDomain(domain, configPath)` | `DomainPaths.registerDomain` | `DomainPaths` (new E2) |
| UC08 `listDomains()` | `DomainPaths.listDomains` | `DomainPaths` (new E2) |
| UC08 `selectActiveDomain(domain)` | `DomainPaths.selectActiveDomain` + `SessionPin` | `DomainPaths` / `SessionPin` (new E2) |
| UC08 `resolveActiveDomain()` | `DomainPaths.resolveActiveDomain` | `DomainPaths` (new E2) |
| UC08 `resolveActiveDomain(sessionId)` | `DomainPaths.resolveActiveDomain` + `SessionPin` | `DomainPaths` / `SessionPin` (new E2) |
| UC02 `startInception(domain)` | `PhaseDriver.startInception` | `PhaseDriver` (new E2) |
| UC02 `persistBatch(artifacts)` | `PhaseDriver.persistBatch` + `ArtifactIndex.verifyBatch` | `PhaseDriver` / `ArtifactIndex` (new E2) |
| UC02 `closeInception(domain)` | `PhaseDriver.closeInception` | `PhaseDriver` (new E2) |
| UC02 `approveStep(token)` (include UC06) | `ApprovalRegistry.approveStep` | `ApprovalRegistry` / `PhaseDriver` (reused UC06) |
| UC02 `validateArtifact(step, artifact)` (include UC10) | `CheckEngine.validateArtifact` | `CheckEngine` (reused UC10) |
| UC01 `startProject(idea, context)` | `PhaseDriver.startProject` | `PhaseDriver` (new E2) |

## 7. Design Operations NEW in E2

| Design Operation | Class | Package | Scenario / Registry Use |
| :--- | :--- | :--- | :--- |
| `registerDomain(domain, configPath)` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S1/S3 |
| `listDomains()` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S1 |
| `selectActiveDomain(domain)` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S2 |
| `resolveActiveDomain()` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S4 |
| `resolveActiveDomain(sessionId)` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S5 |
| `validateDomainConfig(domain, configPath)` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S1/S3 (self) |
| `resolveDomainPaths(domain)` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S1/S2 (self) |
| `resolveDomainFromRouter(domain)` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S2 (self) |
| `registerRouterEntry(domain, configPath)` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S1 (self) |
| `checkDomainEntry(router, domain)` | `DomainPaths` | `elvenforge.execution.paths` | UC08 S4 (self) |
| `startProject(idea, context)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC01 S1-S3 (9A registry) |
| `startInception(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC02 S1 |
| `persistBatch(artifacts)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC02 S1/S4 |
| `closeInception(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC02 S1 |
| `resolveCurrentStep(state)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC02 S1 (self) |
| `startIteration(phase)` | `StateDocument` | `elvenforge.storage.conventions` | UC02 S1 |
| `completeIteration()` | `StateDocument` | `elvenforge.storage.conventions` | UC02 S1 |
| `registerIteration(iteration)` | `LedgerDocument` | `elvenforge.storage.conventions` | UC02 S1 |
| `validateArtifact(step, artifact)` | `CheckEngine` (NEW in E2 class) | `elvenforge.execution.validation` | UC02 S3 |
| `locateArtifact(step, artifact)` | `CheckEngine` | `elvenforge.execution.validation` | UC02 S3 (self) |
| `applyChecks(artifact, checks)` | `CheckEngine` | `elvenforge.execution.validation` | UC02 S3 (self) |

## Validation Checklist

- [x] Every domain concept in scope mapped to a software class/interface
- [x] Every divergence from the domain model explicitly justified
- [x] Every software class has at least one responsibility assigned
- [x] Every Operation Contract postcondition covered in the traceability matrix (44 of 44)
- [x] Unassigned postconditions explicitly marked as TBD with rationale (none unassigned)
- [x] Every pattern candidate has problem evidence from the domain model
- [x] Pattern participants mapped to domain concepts
- [x] Transformation consistent with package boundaries from step 8
- [x] Traceability preserved from design elements back to domain concepts
- [x] Method signatures, algorithms, and implementation details are absent
- [x] New design operations in E2 are marked `NEW in E2` in class diagrams and recorded in section 7

