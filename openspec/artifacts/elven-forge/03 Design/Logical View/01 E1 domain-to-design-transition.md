# Domain-to-Design Transition — E1

- [Iteration Plan](../../08%20Project%20Management/01%20E1%20Plan.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Package diagram](./elvenforge.packageDiagram.plantuml)

## Scenario Queue

| # | Use Case | Scenario | SSD Ref | OC Ref |
|---|---|---|---|---|
| 1 | UC11 Persistir los artefactos aprobados | S1 PERSISTENCIA COMPLETA | SSD UC11 S1 | UC11-S1-P1..P6 |
| 2 | UC11 Persistir los artefactos aprobados | S2 DOMINIO NO RESUELTO | SSD UC11 S2 | UC11-S2-P1..P3 |
| 3 | UC11 Persistir los artefactos aprobados | S3 RUTA NO RESOLUBLE | SSD UC11 S3 | UC11-S3-P1..P5 |
| 4 | UC11 Persistir los artefactos aprobados | S4 LOTE INCOMPLETO | SSD UC11 S4 | UC11-S4-P1..P4 |
| 5 | UC06 Aprobar un paso del flujo | S1 APROBACION VALIDA | SSD UC06 S1 | UC06-S1-P1..P6 |
| 6 | UC06 Aprobar un paso del flujo | S2 TOKEN INVALIDO | SSD UC06 S2 | UC06-S2-P1..P2 |
| 7 | UC06 Aprobar un paso del flujo | S3 TOKEN FUERA DE ORDEN | SSD UC06 S3 | UC06-S3-P1..P2 |
| 8 | UC06 Aprobar un paso del flujo | S4 PASO YA APROBADO | SSD UC06 S4 | UC06-S4-P1..P3 |
| 9 | UC10 Validar un artefacto | S1 VALIDACION CONFORME | SSD UC10 S1 | UC10-S1-P1..P4 |
| 10 | UC10 Validar un artefacto | S2 VALIDACION CON INCUMPLIMIENTOS | SSD UC10 S2 | UC10-S2-P1..P2 |
| 11 | UC03 Ejecutar una iteración de elaboración | S1 FLUJO PRINCIPAL | SSD UC03 S1 | UC03-S1A-P1..P4; UC03-S1B-P1..P5 |

## 1. Domain-to-Software Transformation Map

| Domain Concept | Software Class/Interface | Divergence | Rationale |
|---|---|---|---|
| Phase | `FlowManifest` (`PhaseManifest`) | data record | A phase is routing configuration (steps, gates); it has no behavior beyond the manifest. |
| Iteration | `StateDocument` (current iteration) + `LedgerDocument` | split | Live cursor of the iteration vs historical record in the ledger. |
| Step | `FlowManifest` (`StepRoute`) + `StepContractDocument` | split | Routing metadata (produces, gates) vs the step contract text loaded on demand. |
| Gate | `FlowManifest` (`GateToken`) + `ApprovalRegistry` | split | Token grammar and aliases are declared in the manifest; normalization lives in the registry. |
| Approval | `ApprovalRecord` (inside `StateDocument`, managed by `ApprovalRegistry`) | renamed | Record carries canonical, token, hashes and date; the registry owns order and idempotency. |
| Budget | `FlowManifest` (`BudgetSpec`) | data record | Procedural allowance read from the budgets manifest; nothing to compute. |
| Domain | `DomainPaths` + `DomainConfig` | split | Location resolution (router, session pin, root) is separated from configuration values. |
| Schema | `SchemaCatalog` | renamed | Catalog of artifact specs, disciplines, templates and instructions. |
| Discipline | `SchemaCatalog` (grouping field of the artifact spec) | attribute-to-field | A discipline is a grouping label without behavior. |
| ArtifactDefinition | `SchemaCatalog` (`ArtifactSpec`) | renamed | Schema-level spec: id, pathTemplate, template, instruction, requires. |
| Artifact | `ArtifactRecord` + `DomainPaths` (path resolution) | split | Lifecycle and status live in the state record; path resolution is delegated to the resolver (Information Expert). |
| JournalEntry | `JournalRecord` + `JournalIndex` | split | Note file vs derived index of notes for an iteration. |
| Ledger | `LedgerDocument` | renamed | Cross-iteration record with scope, dates, reliability and calibration. |
| Evidence | embedded attribute (`JournalRecord.raw`, document references) | attribute-to-field | Evidence has no behavior yet; a class would be anemic. |
| Check | `FlowManifest` (`CheckSpec`) + `CheckEngine` | split | Declarative check spec vs evaluation engine. |
| Rubric | `RubricDocument` | none | Advisory criteria document, read by the reviewer. |
| Contract | `ContractDocument` | none | Transversal agreement document (roles, evidence, staging, handoff, mutation, quality). |
| Skill | `SkillManifest` | renamed | Identity and description from the SKILL.md front matter plus its procedure text. |
| Adapter | `AdapterSurface` | renamed | CLI mapping surface documented and configured in the adapter package. |
| `Approval.draftHash`, `Approval.persistedHash` | `ApprovalRecord.draft_hash`, `persisted_hash` | attribute-to-field (naming) | Field names follow the persisted YAML keys (snake_case). |
| `Domain.artifactsRoot` | `DomainConfig.artifacts_root` | attribute-to-field | Config key as persisted; empty means the domain directory (I10). |
| `Artifact.status` | `ArtifactRecord.status` | none | Lifecycle value: not_started, in_progress, approved, persisted, refined. |
| `Check.spec` | `FlowManifest.CheckSpec` parameters (`kind` + spec keys) | attribute-to-field | Declarative parameters of the check (headings, pattern, plantuml, links, trace, table_columns...). |
| `Step.contractPath` | `FlowManifest.StepRoute.contract` | attribute-to-field | Route points at `steps/<phase>/<contract>.md` (I6). |
| `JournalEntry -> Iteration` (association) | folder `journal/{iteration}/notes` and `artifacts` + `JournalIndex` | association-to-folder | The iteration is the journal directory key; no object reference. |

## 2. Responsibility Assignment Matrix

| Software Class | Knowing Responsibilities | Doing Responsibilities | Driven By |
|---|---|---|---|
| `AdapterSurface` | CLI surface: commands, subagents, adapter contract | Maps invocations onto orchestration rules and `PhaseDriver` | AD-007, I23 |
| `PhaseDriver` | Current phase, iteration, step; routing rules; storage convention; closure rules | Resolves current step; applies step advances; writes/updates artifact files; records journal notes; closes iteration and returns summaries | UC03-S1A-P1..P4, UC03-S1B-P1..P5, UC06-S1-P3, UC06-S1-P4, UC11-S1-P2..P4, UC11-S1-P6, UC11-S3-P4, UC11-S3-P5, UC11-S4-P1, UC11-S4-P2, UC11-S4-P4 |
| `DomainPaths` | Router entries, `config_path` rule, `artifacts_root` rule, schema candidates, precedence chain | Resolves domain directory, artifacts_root, schema path; rejects unknown domain or unresolvable path | UC10-S1-P1, UC11-S1-P1, UC11-S2-P1..P3, UC11-S3-P1..P3; I9, I10, I11 |
| `SessionPin` | Session id, pin file path under `.atl/` | Reads, writes and clears the session domain pin | AD-009; I9 |
| `ApprovalRegistry` | Gate manifest (tokens, aliases, subgates), order rule, approvals block of the state | Normalizes token; checks order; records or updates the Approval idempotently; returns approval result | UC06-S1-P1, P2, P5, P6, UC06-S2-P1, P2, UC06-S3-P1, P2, UC06-S4-P1..P3; I1-I5 |
| `CheckEngine` | Step-check and shared-check manifests; artifact path entry from the state | Locates the artifact from the state; evaluates every declared Check; separates errors and warnings | UC10-S1-P1..P4, UC10-S2-P1, P2; I18, I19 |
| `ArtifactIndex` | State artifact entries and filesystem files; journal refs | Builds the derived artifact index; checks batch completeness (verifyBatch) | UC11-S1-P5, UC11-S4-P3 |
| `StepContractDocument` | Contract sections of one Step (inputs, output contract, preconditions, rubric, evidence, anti-patterns) | Defines the working contract and rubric references of a Step | I6, I13 |
| `FlowManifest` | Phase routing, step routes, gate tokens and aliases, check specs, budgets | Supplies declarative routing, gate, check and budget data to engines and drivers | UC03-S1A-P3, UC06-S1-P1, UC10-S1-P2; I1, I2, I22 |
| `RubricDocument` | Criteria, weights and evidence expectations of a rubric | Provides advisory grading criteria to the reviewer | I20 |
| `ContractDocument` | Roles, evidence, staging, handoff, mutation and quality rules | Governs how the driver writes and persists work | UC11-S1-P2; I13, I14 |
| `SkillManifest` | Skill identity (name, description, version) and procedure | Declares a portable capability loaded on demand | I24 |
| `SchemaCatalog` | Artifact specs, disciplines, path patterns, templates, instructions | Maps artifact ids to path patterns, templates and disciplines; resolves schema path | UC10-S1-P1, UC11-S1-P1; I15, I17 |
| `DomainConfig` | Domain id, schema, artifacts_root, context, rules, tdd | Supplies domain configuration to the resolver and the driver | UC11-S2-P1; I9, I10 |
| `StateDocument` | Phase, iteration, status, current step, approved and pending steps, approvals, artifact records, journal pointer | Serializes and parses the domain state; enforces that state holds no history | UC03-S1A-P1, UC03-S1A-P4, UC03-S1B-P3, UC03-S1B-P5, UC06-S1-P3, UC06-S1-P4, UC06-S1-P6, UC06-S2-P2, UC06-S3-P2, UC06-S4-P3, UC10-S1-P4, UC11-S1-P6, UC11-S2-P2; I13 |
| `ApprovalRecord` | Phase, step, canonical token, token, `draft_hash`, `persisted_hash`, `at` | Holds one approval entry of the state | UC06-S1-P2; I4, I5 |
| `ArtifactRecord` | Id, path, status, `created_at_step`, `refined_at_steps`, depends_on | Holds the lifecycle of one artifact instance | UC11-S1-P1, UC11-S1-P4, UC11-S3-P2, UC11-S3-P3, UC11-S3-P5, UC11-S4-P1; I12, I15 |
| `JournalRecord` | Type, step, date, chars, raw evidence, file | Holds one append-only step or artifact note of an iteration | UC03-S1B-P1, UC11-S1-P3, UC11-S3-P4, UC11-S4-P2; I14 |
| `JournalIndex` | Iteration, entries (chars, date, file, step, type) | Lists the notes of the iteration as derived data | UC03-S1B-P1, UC11-S1-P3; I14 |
| `LedgerDocument` | Iteration records: status, dates, scope, reliability, calibration, effective days | Holds the cross-iteration ledger read and updated by the driver | UC03-S1A-P2, UC03-S1B-P2, UC03-S1B-P3; I8 |

## 3. Postcondition Traceability Matrix

| OC Ref | Postcondition | Satisfied By | Status |
|---|---|---|---|
| UC03-S1A-P1 | Se creo una nueva `Iteration` con identificador `E<n>` asociada a la `Phase` elaboration y al `Domain`; su `status` paso a `in_progress` (I7). | `PhaseDriver` -> `StateDocument` (iteration fields) | Assigned |
| UC03-S1A-P2 | La `Iteration` quedo registrada en el `Ledger` con estado `in_progress`, fiabilidad `open` y sin inclusion en la media (I8). | `PhaseDriver` -> `LedgerDocument` | Assigned |
| UC03-S1A-P3 | `resolveCurrentStep` dejo como paso actual el primer `Step` pendiente del alcance; el resultado devolvio `currentStep(step, contract)` (I6). | `PhaseDriver` (resolves over `StateDocument` and `FlowManifest.StepRoute`) | Assigned |
| UC03-S1A-P4 | No se creo ni modifico ningun `Artifact`. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC03-S1B-P1 | `recordHistoryAndAudit` creo las nuevas `JournalEntry` de cierre asociadas a la `Iteration` (I13, I14). | `PhaseDriver` -> `JournalRecord`, `JournalIndex` | Assigned |
| UC03-S1B-P2 | El registro de la `Iteration` en el `Ledger` se actualizo: `status` paso a closed, con fechas reales, fiabilidad y dias efectivos; queda fuera de reapertura (I8). | `LedgerDocument` | Assigned |
| UC03-S1B-P3 | La `Iteration` paso de `in_progress` a `completed` y no se reabre (I7, I8). | `StateDocument`, `LedgerDocument` | Assigned |
| UC03-S1B-P4 | El resultado devolvio `iterationSummary(approvedSteps, evidence)`. | `PhaseDriver` | Assigned |
| UC03-S1B-P5 | Ningun `Artifact` cambio de estado en esta operacion. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC06-S1-P1 | El `token` quedo normalizado a su forma canonica `OK <STEP>[.<SUBGATE>]` sin renombrar lo escrito por el usuario (I2). | `ApprovalRegistry` | Assigned |
| UC06-S1-P2 | Se creo una nueva `Approval` asociada al `Phase`, al `Step` actual y a su `Gate`, con `canonical`, `token`, `at` y los hashes `draft_hash` y `persisted_hash` cuando existen (I5). | `ApprovalRegistry` -> `ApprovalRecord` (in `StateDocument`) | Assigned |
| UC06-S1-P3 | El `Step` actual quedo en `approved_steps` y `last_approved_step` cambio al id de ese `Step` (I3). | `PhaseDriver` -> `StateDocument` | Assigned |
| UC06-S1-P4 | El siguiente `Step` pendiente paso a ser el paso actual; `current_step` cambio al id de ese siguiente `Step` (I3). | `PhaseDriver` -> `StateDocument` | Assigned |
| UC06-S1-P5 | El resultado devuelto fue `approvalResult(estado, nextStep)` (I5). | `ApprovalRegistry` | Assigned |
| UC06-S1-P6 | Ningun `Artifact` cambio de `status`: aprobar no persiste. | `ApprovalRegistry`; `ArtifactRecord` unchanged | Assigned |
| UC06-S2-P1 | La operacion se rechazo con `invalidToken(expectedToken)` (I1, I2). | `ApprovalRegistry` | Assigned |
| UC06-S2-P2 | No se creo ninguna `Approval`; `approved_steps`, `last_approved_step` y `current_step` conservaron su valor. | `ApprovalRegistry`; `StateDocument` unchanged | Assigned |
| UC06-S3-P1 | La operacion se rechazo con `outOfOrder(expectedStep)` (I3). | `ApprovalRegistry` | Assigned |
| UC06-S3-P2 | No se creo ninguna `Approval`; los atributos de avance del estado conservaron su valor. | `ApprovalRegistry`; `StateDocument` unchanged | Assigned |
| UC06-S4-P1 | La operacion devolvio `alreadyApproved(step)` (I4). | `ApprovalRegistry` | Assigned |
| UC06-S4-P2 | No se creo una segunda `Approval` para el mismo `Phase` y `Step` (I4). | `ApprovalRegistry` (idempotent update) | Assigned |
| UC06-S4-P3 | El estado de pasos y aprobaciones quedo sin cambios. | `ApprovalRegistry`; `StateDocument` unchanged | Assigned |
| UC10-S1-P1 | El `Artifact` se localizo desde el estado con la ruta del `Schema` activo, sin rutas hardcodeadas (I11, I17). | `CheckEngine` with `DomainPaths` and `SchemaCatalog` | Assigned |
| UC10-S1-P2 | Se evaluaron todos los `Check` declarados para el `Step` y los vinculados al `ArtifactDefinition`; ninguno se salto en silencio (I19). | `CheckEngine` (`FlowManifest.CheckSpec`) | Assigned |
| UC10-S1-P3 | El resultado devuelto fue `validationResult(noErrors, warnings)`: `errors` vacio y avisos separados; el artefacto puede pedir gate (I18). | `CheckEngine` | Assigned |
| UC10-S1-P4 | Ningun atributo del `Artifact`, del `Step` ni de la `Iteration` cambio de valor. | `CheckEngine`; `StateDocument` unchanged | Assigned |
| UC10-S2-P1 | Cada `Check` declarado incumplido produjo una entrada en `errors` del `validationResult(errors, warnings)`; ninguno de ellos se reporto como aviso (I18). | `CheckEngine` | Assigned |
| UC10-S2-P2 | La repeticion con el `correctedArtifact` re-evaluo los mismos `Check` y devolvio `noErrors`; la operacion no modifico ningun atributo del `Artifact`, del `Step` ni de la `Iteration` (I19). | `CheckEngine` | Assigned |
| UC11-S1-P1 | Cada `Artifact` de `artifacts` quedo asociado a la ruta resuelta `{artifacts_root}/{path}` del `Schema` activo con los placeholders sustituidos (I10, I11, I17). | `DomainPaths` -> `ArtifactRecord` (path) | Assigned |
| UC11-S1-P2 | Cada `Artifact` de `artifacts` tiene su fichero en la ruta resuelta; si el fichero existia, se actualizo su contenido en lugar de reemplazarlo a ciegas (I12). | `PhaseDriver` with `DomainPaths` and `ContractDocument` | Assigned |
| UC11-S1-P3 | Se creo una nueva `JournalEntry` de tipo `step-note` asociada a la `Iteration` y al `Step`, con la evidencia y las rutas escritas (I13, I14). | `PhaseDriver` -> `JournalRecord`, `JournalIndex` | Assigned |
| UC11-S1-P4 | El atributo `status` de cada `Artifact` de `artifacts` cambio de `approved` a `persisted` (I12). | `PhaseDriver` -> `ArtifactRecord.status` | Assigned |
| UC11-S1-P5 | `verifyBatch` confirmo que todo `Artifact` aprobado del `Step` esta en estado `persisted`; el resultado devuelto tiene `batchComplete = true` (I12). | `ArtifactIndex` (verifyBatch) | Assigned |
| UC11-S1-P6 | No cambio el estado de ningun `Artifact` ajeno a `artifacts`. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC11-S2-P1 | La operacion se rechazo con `domainRejected(domainUnresolved)` (I9). | `DomainPaths` | Assigned |
| UC11-S2-P2 | No se creo ni modifico ningun `Artifact`, `JournalEntry` ni atributo del `Domain`. | `DomainPaths`; `StateDocument` unchanged | Assigned |
| UC11-S2-P3 | No se escribio ningun fichero. | `DomainPaths` | Assigned |
| UC11-S3-P1 | La operacion se rechazo con `unresolvableArtifact(artifact, missingPlaceholder)`; no se invento ninguna ruta (I11). | `DomainPaths` | Assigned |
| UC11-S3-P2 | Ningun `Artifact` cambio de estado y no se creo ninguna `JournalEntry`. | `DomainPaths`; `ArtifactRecord` unchanged | Assigned |
| UC11-S3-P3 | El `Artifact` no resoluble quedo asociado a la ruta de `explicitFile`; el resto de `Artifact` se resolvio como en Scenario 1 (I11, I12). | `DomainPaths` -> `ArtifactRecord` (explicitFile path) | Assigned |
| UC11-S3-P4 | Se creo una nueva `JournalEntry` asociada a la `Iteration` con la evidencia del paso y las rutas escritas (I13, I14). | `PhaseDriver` -> `JournalRecord`, `JournalIndex` | Assigned |
| UC11-S3-P5 | El atributo `status` de cada `Artifact` de `artifacts` cambio de `approved` a `persisted` (I12). | `PhaseDriver` -> `ArtifactRecord.status` | Assigned |
| UC11-S4-P1 | El `Artifact` afectado (`failedArtifact`) permanecio en estado `approved`; los demas `Artifact` escritos correctamente pasaron a `persisted` (I12). | `PhaseDriver` -> `ArtifactRecord` | Assigned |
| UC11-S4-P2 | Se creo una nueva `JournalEntry` asociada a la `Iteration` cuyo resultado es `incompleteBatch` (I13, I14). | `PhaseDriver` -> `JournalRecord` | Assigned |
| UC11-S4-P3 | `verifyBatch` devolvio los `Artifact` pendientes (`pendingArtifacts`) y el resultado tiene `batchComplete = false`. | `ArtifactIndex` (verifyBatch) | Assigned |
| UC11-S4-P4 | Un reintento de `persistStep` sobre los `pendingArtifacts` solo escribe los que faltan. | `PhaseDriver` (retry over pending artifacts) | Assigned |

## 4. Pattern Candidate List

| Hotspot | Domain Evidence | Candidate Pattern | Intent Fit | Participant Mapping |
|---|---|---|---|---|
| Gate token normalization across legacy aliases and subgates | `Gate` declares canonical token and subgates (VP-004); `Approval` records both canonical and the token written by the user (I2) | Adapter | Converts the legacy alias input into the canonical token interface without renaming what the user wrote | Target: `FlowManifest.GateToken`; Adapter: `ApprovalRegistry`; Adaptee: alias table in `FlowManifest`; Client: `PhaseDriver` |
| Domain resolution precedence (flag, env, session pin, unique active domain) | `Domain` is located through the router; several active domains allowed with a session pin (AD-009, I9) | Chain of Responsibility | Each source tries to resolve the domain and passes unresolved cases down the chain; an unknown pin fails loudly | Handler: `DomainPaths`; ConcreteHandlers: flag, `UP_DOMAIN`, `SessionPin`, active-state lookup; Client: `PhaseDriver` |
| Schema location fallback (host, submodule, seed) | Schema candidates in sequence; seed mirror parity (AD-006, I21) | Strategy | Interchangeable lookup candidates behind one catalog interface | Context: `SchemaCatalog`; Strategies: host, submodule, seed; Client: `DomainPaths` |
| Artifact lifecycle (not_started, in_progress, approved, persisted, refined) | `Artifact` status lifecycle; transitions driven by approve and persist (I12, I16) | State | Explicit lifecycle values; each transition is triggered by a driver rule | Context: `ArtifactRecord`; States: the five status values; Client: `PhaseDriver` |

## 5. Transformation Rationale

- **Declarative method records plus engines.** `Phase`, `Step`, `Gate`, `Check`, `Budget`, `Rubric`, `Contract` and `Skill` map to documents or manifest records while `ApprovalRegistry` and `CheckEngine` hold the behavior. This follows the Open-Closed principle (add a step or a check by data, not code) and Low Coupling: engines read one manifest contract. Trade-off: manifest and schema alignment must be guarded by parity checks (AD-006, AD-008, I22).
- **`Domain` split into `DomainPaths` and `DomainConfig`, with `SessionPin` extracted.** Resolving where a domain lives (router default, `artifacts_root`, schema fallbacks, precedence chain) is an algorithm with several sources; configuration is data. Separating both follows Single Responsibility and Information Expert, and keeps the session pin testable and replaceable. Trade-off: one extra class and one binding file per session outside the repository.
- **Approval vs step advance split.** `ApprovalRegistry` knows tokens, order and the approval entry (`UC06-S1-P1`, `P2`, `P5`); `PhaseDriver` applies the step movement (`P3`, `P4`). This division is observable in the implementation: the gate script records the approval entry, while the phase driver updates `approved_steps`, `last_approved_step` and `current_step` per the state contract. Trade-off accepted: calling the registry alone does not advance the state; documented so no caller assumes otherwise.
- **Persistence writes belong to `PhaseDriver` with `DomainPaths` and `ContractDocument`.** No dedicated writer class exists in the implementation: the driver writes or updates each artifact file at the path resolved by `DomainPaths`, following the storage convention (UC11-S1-P2). Keeping the write in the driver avoids a premature class; if writing grows rules (atomicity, containment EP-001), extracting it is a pattern candidate for a later iteration.
- **`Evidence` stays an embedded attribute; `Discipline` a grouping field.** Neither has behavior in scope; Information Expert puts the data where it lives (`JournalRecord.raw`, `SchemaCatalog` artifact spec) and avoids anemic classes. Trade-off: evidence is not structurally queryable.
- **Attributes follow the persisted names.** `ApprovalRecord`, `ArtifactRecord`, `DomainConfig` keep the YAML keys (`draft_hash`, `persisted_hash`, `artifacts_root`, `created_at_step`). This is an intentional naming divergence so the design and the persisted state are read with the same vocabulary.
- **Package boundary note (flagged, not a rule violation).** The `execution` classes read and write `StateDocument`, `JournalRecord` and `LedgerDocument`, owned by `storage.conventions`. The layer rule R1 allows `execution` -> `storage`; the detailed `elvenforge.execution.packageDiagram` only drew the dependency to `storage.schema`. The missing edge `execution.* ..> storage.conventions` is flagged for consolidation in the SW Architecture Document and the next logical-view revision.
- **Pattern candidates are tied to evidence.** Adapter, Chain of Responsibility, Strategy and State are proposed only where the domain model and decisions show a hotspot (see section 4); they are candidates, not commitments, and no sequence or class detail is designed here.

## Validation Checklist

- [x] Every domain concept in scope mapped to a software class/interface
- [x] Every divergence from the domain model explicitly justified
- [x] Every software class has at least one responsibility assigned
- [x] Every Operation Contract postcondition covered in the traceability matrix (46 of 46)
- [x] Unassigned postconditions explicitly marked as TBD with rationale (none unassigned)
- [x] Every pattern candidate has problem evidence from the domain model
- [x] Pattern participants mapped to domain concepts
- [x] Transformation consistent with package boundaries from step 8 (one missing edge flagged in section 5)
- [x] Traceability preserved from design elements back to domain concepts
- [x] Method signatures, algorithms, and implementation details are absent
