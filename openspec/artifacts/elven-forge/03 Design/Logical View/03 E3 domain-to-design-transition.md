# Domain-to-Design Transition - E3

- [Iteration Plan](../../08%20Project%20Management/03%20E3%20Plan.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Package diagram](./elvenforge.packageDiagram.plantuml)

## Scenario Queue

| # | Use Case | Scenario | SSD Ref | OC Ref |
|---|---|---|---|---|
| 1 | UC04 Ejecutar una iteración de construcción | S1 FLUJO PLANIFICADO DE CONSTRUCCION (TBD) | SSD UC04 S1 | UC04-S1-P1..P9 |
| 2 | UC04 Ejecutar una iteración de construcción | S2 CONSTRUCCION NO DISPONIBLE EN V1 | SSD UC04 S2 | UC04-S2-P1..P3 |
| 3 | UC07 Recuperar el contexto de trabajo | S1 RECUPERACION DEL CONTEXTO | SSD UC07 S1 | UC07-S1-P1..P4 |
| 4 | UC07 Recuperar el contexto de trabajo | S2 RECUPERACION CON DOMINIO AMBIGUO | SSD UC07 S2 | UC07-S2-P1..P3 |
| 5 | UC07 Recuperar el contexto de trabajo | S3 RECUPERACION CON PIN DESCONOCIDO | SSD UC07 S3 | UC07-S3-P1..P3 |
| 6 | UC07 Recuperar el contexto de trabajo | S4 RECUPERACION CON INDICE DE JOURNAL AUSENTE | SSD UC07 S4 | UC07-S4-P1..P3 |
| 7 | UC09 Resolver el paso actual | S1 PASO ACTUAL PENDIENTE | SSD UC09 S1 | UC09-S1-P1..P3 |
| 8 | UC09 Resolver el paso actual | S2 PRIMER PASO PENDIENTE | SSD UC09 S2 | UC09-S2-P1..P3 |
| 9 | UC09 Resolver el paso actual | S3 SIN PASOS PENDIENTES | SSD UC09 S3 | UC09-S3-P1..P2 |

## 1. Domain-to-Software Transformation Map

| Domain Concept | Software Class/Interface | Divergence | Rationale |
|---|---|---|---|
| Domain | `DomainPaths` + `DomainConfig` + `StateDocument` | split | Location resolution, configuration values and working memory are distinct responsibilities; `StateDocument` now carries the working position used by recovery and step resolution (I9, I13, AD-014, AD-015). |
| Router | `DomainPaths` (router file as data) | split / renamed | Router entries remain configuration consumed by `DomainPaths`; recovery resolves the active domain before reading any memory (I25, I26, I32, AD-011). |
| SessionBinding | `SessionPin` + `DomainPaths` resolution | renamed | The pin names one domain; resolution rejects unknown bindings without fallback (I25, I32). |
| Schema | `SchemaCatalog` | renamed | Catalog of artifact specs, disciplines, templates and instructions; unchanged by E3 (I15, I27). |
| Discipline | `SchemaCatalog` (grouping field) | attribute-to-field | A discipline is a grouping label without behavior; not changed by E3. |
| ArtifactDefinition | `SchemaCatalog` (`ArtifactSpec`) | renamed | Schema-level artifact definition; construction artifacts remain TBD with EP-005. |
| Artifact | `ArtifactRecord` + `DomainPaths` | split | Lifecycle and status live in the state record; path resolution is delegated to `DomainPaths` (I10, I11, I12). |
| Phase | `FlowManifest` (`PhaseManifest`) | data record | A phase is routing configuration; construction has no manifest in v1 and is guarded by `PhaseDriver` (I31, EP-005). |
| Iteration | `StateDocument` + `LedgerDocument` | split | Live cursor of the iteration vs historical record in the ledger; construction closure remains TBD (I7, I8). |
| Step | `FlowManifest` (`StepRoute`) + `StepContractDocument` + `StateDocument` | split | Routing metadata, the contract loaded only for the active step, and active/pending/approved step lists in working memory (I6, I30, AD-014). |
| Gate | `FlowManifest` (`GateToken`) + `ApprovalRegistry` | split | Token grammar and aliases are manifest data; normalization lives in the registry. |
| Approval | `ApprovalRecord` (managed by `ApprovalRegistry`) | renamed | Record carries canonical, token, hashes and date; the registry owns order and idempotency (I3, I4, I5). |
| Budget | `FlowManifest` (`BudgetSpec`) | data record | Procedural allowance read from the budgets manifest; construction budgets remain TBD. |
| Contract | `ContractDocument` + `StepContractDocument` | split | Cross-cutting agreement vs the step contract loaded for the active step (I6, AD-014). |
| Evidence | embedded attribute (`JournalRecord.raw`, document references) | attribute-to-field | Evidence remains an embedded value in journal and documents; construction evidence is TBD (I13, I14). |
| JournalEntry | `JournalRecord` + `JournalIndex` | split | Note record vs derived index of notes for an iteration; recovery rebuilds the index if absent (I13, I14, I35). |
| JournalIndex | `JournalIndex` | none | Domain concept is the derived index; `rebuild()` and `entries()` provide fallback and latest-entry reads (AD-015, VP-006, I35). |
| ArtifactIndex | `ArtifactIndex` | none | Domain concept is the derived inventory; `buildIndex(state)` is optional and regenerated only when a step needs it (AD-015, I35). |
| Ledger | `LedgerDocument` | renamed | Cross-iteration record with scope, dates, reliability and calibration (I8). |
| Check | `FlowManifest` (`CheckSpec`) + `CheckEngine` | split | Declarative check spec vs evaluation engine; construction checks remain TBD (I18, I19, EP-005). |
| Recovery (behavior) | `PhaseDriver.recoverContext` + `DomainPaths`, `StateDocument`, `JournalIndex`, `ArtifactIndex` | behavior-to-method | Recovery has no persistent identity; it is a read-only operation over existing memory concepts, so no anemic `Recovery` class is created (AD-015, I32-I35). |
| Domain.currentStep | `StateDocument.currentStep` | attribute-to-method | Working-memory attribute exposed by the state document; resolution preserves it unchanged (I30, AD-014). |
| Domain.lastApprovedStep | `StateDocument.lastApprovedStep` | attribute-to-field | New working-memory attribute tracked by the state document; updated only by approval operations, not by resolution/recovery. |
| Domain.approvedSteps | `StateDocument.approvedSteps` | attribute-to-field | New list attribute exposed by `approvedSteps()` for recovery context. |
| Domain.pendingSteps | `StateDocument.pendingSteps` | attribute-to-field | New list attribute exposed by `pendingSteps()`; feeds active-step resolution and recovery (I30, I34). |
| Domain.summary | `StateDocument.summary` | attribute-to-field | New short working-memory summary attribute; never holds history (I13). |
| Iteration -> JournalIndex | `JournalIndex` keyed by iteration folder | association-to-key | The iteration id is the journal directory key; no object reference is stored (I14). |
| Domain -> ArtifactIndex | `ArtifactIndex.buildIndex(state)` | association-to-derived | The artifact index is derived from state and files, optional and regenerated on demand (I35, VP-006). |
| Domain -> Step (active/pending/approved) | `StateDocument` lists + `PhaseDriver.resolveCurrentStep` | association-to-state | Step membership is resolved from working-memory lists by the phase driver; no separate active-step entity is stored (I30, AD-014). |

## 2. Responsibility Assignment Matrix

| Software Class | Knowing Responsibilities | Doing Responsibilities | Driven By |
|---|---|---|---|
| `PhaseDriver` | Current phase, iteration, step; routing and recovery rules; storage convention; collaborator references | Resolve current step; recover working context; start/verify/close construction (TBD); apply step advances; record journal notes; reject ambiguous or unknown recovery without reading memory | UC04-S1-P1..P9, UC04-S2-P1..P3, UC07-S1-P1..P4, UC07-S2-P1..P3, UC07-S3-P1..P3, UC07-S4-P1..P3, UC09-S1-P1..P3, UC09-S2-P1..P3, UC09-S3-P1..P2; I6, I30-I35; AD-014..AD-016 |
| `DomainPaths` | Router entries, config_path rule, artifacts_root, schema candidates, session pin, resolution precedence | Resolve active domain for explicit domain or session; return activeDomainRequired or unknownSessionBinding without fallback; resolve artifact paths | UC07-S1-P1, UC07-S2-P1, UC07-S3-P1, UC07-S4-P1; I9, I25, I26, I27, I32 |
| `SessionPin` | Session id, pin file path under `.atl/sessions`, current pinned domain | Read and reject an unknown session binding without changing state | UC07-S3-P1, UC07-S3-P3; I25, I32 |
| `DomainConfig` | Domain id, schema, artifacts_root, config_path, context, rules, tdd | Provide configuration values unchanged to resolution and recovery | UC07-S3-P3; I9, I27 |
| `SchemaCatalog` | Artifact specs, disciplines, templates, instructions, seed metadata | Resolve active schema path for domain resolution; unchanged by recovery | UC07-S1-P1; I15, I27 |
| `StateDocument` | Phase, iteration, status, currentStep, pendingSteps, lastApprovedStep, approvedSteps, summary, approvals, artifacts, journal | Expose active/pending/approved step data and approvals for resolution/recovery; save/complete iteration only when a write operation requires it; unchanged by read-only operations | UC04-S1-P1, UC04-S1-P2, UC04-S1-P6, UC04-S1-P8, UC04-S2-P2, UC07-S1-P2, UC07-S1-P3, UC07-S2-P2, UC07-S2-P3, UC07-S3-P2, UC07-S3-P3, UC07-S4-P2, UC07-S4-P3, UC09-S1-P1, UC09-S1-P2, UC09-S1-P3, UC09-S2-P1, UC09-S2-P2, UC09-S2-P3, UC09-S3-P1, UC09-S3-P2; I7, I13, I30, I33, I34 |
| `LedgerDocument` | Iteration records: status, dates, scope, reliability, calibration, effective days | Record open/closed iterations; close construction iteration when implemented (TBD); unchanged by recovery and resolution | UC04-S1-P1, UC04-S1-P8, UC04-S2-P3, UC07-S1-P3, UC07-S2-P3, UC07-S4-P3, UC09-S1-P3, UC09-S2-P3, UC09-S3-P2; I8 |
| `FlowManifest` | Phase routing, step routes, gate tokens, check specs, budgets | Supply stepRoute and manifest capability check; construction manifest is absent in v1 | UC04-S1-P2, UC04-S2-P1, UC04-S2-P2, UC07-S4-P2, UC09-S1-P1, UC09-S2-P1, UC09-S3-P1; I1, I6, I22, I31 |
| `StepContractDocument` | Sections of one step contract (inputs, output, preconditions, rubric, evidence, anti-patterns) | Provide the contract of the resolved active step only | UC09-S1-P1, UC09-S2-P1; I6, I30 |
| `ContractDocument` | Transversal contract kind, path and rules | Provide transversal rules when a step or handoff needs them | UC04-S1-P1; I13, I22 |
| `ApprovalRegistry` | Gate manifest, order rule, approvals block | Normalize token, check order and record approval idempotently when `approveStep` is reused from UC06 | UC04-S1-P3, UC04-S1-P6; I3, I4, I5 |
| `ApprovalRecord` | Phase, step, canonical token, token, hashes and date | Hold an approval entry; unchanged by recovery and step resolution | UC04-S1-P5, UC04-S1-P6; I4, I5 |
| `JournalRecord` | Note type, step, date, chars, raw evidence, file | Hold append-only journal notes; create a new evidence note when construction verification or closure is implemented (TBD) | UC04-S1-P4, UC04-S1-P7, UC04-S2-P3, UC07-S1-P2, UC07-S1-P3, UC07-S2-P2, UC07-S3-P2, UC07-S4-P1, UC07-S4-P2, UC07-S4-P3, UC09-S1-P3, UC09-S2-P3, UC09-S3-P2; I13, I14 |
| `JournalIndex` | Iteration and its list of journal records | Rebuild the index from the journal directory and return entries; absence does not block recovery | UC07-S1-P2, UC07-S4-P1, UC07-S4-P2; I14, I35 |
| `ArtifactIndex` | State artifact entries, filesystem files and journal references | Build the derived inventory only when needed; never required for recovery read model | UC07-S1-P4, UC07-S2-P2, UC07-S3-P2, UC07-S4-P1..P3; I33, I35 |
| `ArtifactRecord` | Artifact id, path, status, created_at_step, refined_at_steps, depends_on | Hold artifact lifecycle; unchanged by construction rejection, recovery and resolution | UC04-S1-P3, UC04-S1-P9, UC04-S2-P2, UC07-S1-P3, UC07-S2-P3, UC07-S3-P2, UC07-S4-P3, UC09-S1-P3, UC09-S2-P3, UC09-S3-P2; I12, I15 |
| `CheckEngine` | Step-check and shared-check manifests; artifact path from state | Verify construction steps when EP-005 declares checks (TBD); unchanged by read-only E3 operations | UC04-S1-P5; I18, I19 |

## 3. Postcondition Traceability Matrix

| OC Ref | Postcondition | Satisfied By | Status |
|---|---|---|---|
| UC04-S1-P1 | `TBD (EP-005)`: la `Iteration` de construccion quedo asociada a la `Phase` construction y al `Domain`, con estado `in_progress`, y quedo registrada en el `Ledger` como abierta (I7, I8). | `PhaseDriver.startConstructionIteration` -> `StateDocument`, `LedgerDocument` (TBD EP-005) | TBD |
| UC04-S1-P2 | `TBD (EP-005)`: `resolveCurrentStep` dejo como paso activo el primer `Step` declarado por el manifiesto de construccion y el resultado devolvio `currentStep(step, contract)` (I6, I30). | `PhaseDriver.resolveCurrentStep` / `FlowManifest.stepRoute` (TBD EP-005) | TBD |
| UC04-S1-P3 | No se creo ni modifico ningun `Artifact` en esta operacion. | `PhaseDriver`; `ArtifactRecord` unchanged | Assigned |
| UC04-S1-P4 | `TBD (EP-005)`: la `Evidence` aportada por el Agente quedo asociada al `Step` y registrada en una `JournalEntry` de la `Iteration`. | `PhaseDriver.verifyConstructionStep` -> `JournalRecord.create` (TBD EP-005) | TBD |
| UC04-S1-P5 | `TBD (EP-005)`: el resultado devolvio `verificationResult(errors, warnings)`; si habia errores, el `Step` permanecio pendiente y no se creo ninguna `Approval` (I3, I18). | `PhaseDriver.verifyConstructionStep` / `CheckEngine` (TBD EP-005) | TBD |
| UC04-S1-P6 | No se modifico `current_step` ni `approved_steps` en esta operacion. | `PhaseDriver`; `StateDocument` unchanged | Assigned |
| UC04-S1-P7 | `TBD (EP-005)`: la verificacion de la `Iteration` quedo registrada como `Evidence` en una `JournalEntry` de cierre (I13, I14). | `PhaseDriver.closeConstructionIteration` -> `JournalRecord.create` (TBD EP-005) | TBD |
| UC04-S1-P8 | `TBD (EP-005)`: el registro de la `Iteration` en el `Ledger` paso a `closed` con fechas reales, fiabilidad y dias efectivos; la `Iteration` paso de `in_progress` a `completed` y no se reabre (I7, I8). | `PhaseDriver.closeConstructionIteration` -> `LedgerDocument.closeIteration`, `StateDocument.completeIteration` (TBD EP-005) | TBD |
| UC04-S1-P9 | `TBD (EP-005)`: el resultado devolvio `iterationClosed(summary)`; ningun `Artifact` cambio de estado en esta operacion. | `PhaseDriver.closeConstructionIteration`; `ArtifactRecord` unchanged (TBD EP-005) | TBD |
| UC04-S2-P1 | La operacion se rechazo con `constructionNotAvailable(phase)` (I31, EP-005). | `PhaseDriver.startConstructionIteration` / `checkConstructionManifest` -> `FlowManifest` | Assigned |
| UC04-S2-P2 | No se creo ni modifico `Iteration`, `Step`, `Gate`, `Approval` ni `Artifact`; no se ofrecio ningun `Step` como actual ni se cargo ningun contrato (I6, I30, I31). | `PhaseDriver.startConstructionIteration`; `StateDocument`, `FlowManifest` unchanged | Assigned |
| UC04-S2-P3 | No se creo ninguna `JournalEntry` ni se registro evidencia de inicio de construccion. | `PhaseDriver`; `JournalRecord` unchanged | Assigned |
| UC07-S1-P1 | `resolveActiveDomain(domain)` resolvio el directorio del `Domain` desde el `Router` y el `SessionBinding` sin leer ningun otro dominio (I9, I25, I32). | `PhaseDriver.recoverContext` -> `DomainPaths.resolveActiveDomain(domain)` | Assigned |
| UC07-S1-P2 | La operacion devolvio `workContext(domain, phase, iteration, activeStep, pendingSteps, approvedSteps, lastApprovals, lastEntries)` con el `Step` activo resuelto segun I30 y las ultimas dos `JournalEntry` de la `Iteration` (o todas si hay menos de dos) (I30, I34). | `PhaseDriver.recoverContext`; `StateDocument.pendingSteps/approvedSteps/approvals`, `JournalIndex.entries` | Assigned |
| UC07-S1-P3 | No se modifico el `Domain`, su estado, `Approval`, `Artifact`, `JournalEntry` ni `Ledger`; la recuperacion fue de solo lectura (I33). | `PhaseDriver.recoverContext` (read-only); `StateDocument`, `LedgerDocument` unchanged | Assigned |
| UC07-S1-P4 | El `ArtifactIndex` no fue requisito para devolver el contexto y no se modifico (I35). | `PhaseDriver.recoverContext`; `ArtifactIndex` unchanged | Assigned |
| UC07-S2-P1 | La operacion devolvio `activeDomainRequired(registeredDomains)` con la lista de dominios registrados (I25). | `PhaseDriver.recoverContext` -> `DomainPaths.resolveActiveDomain` | Assigned |
| UC07-S2-P2 | No se eligio ningun `Domain` activo por defecto ni se leyo el estado, `JournalEntry` o `ArtifactIndex` de ningun dominio (I25, I32, I33). | `PhaseDriver.recoverContext`; `DomainPaths`; `StateDocument`, `JournalRecord`, `ArtifactIndex` unchanged | Assigned |
| UC07-S2-P3 | No se modifico ningun `Domain`, `Approval`, `Artifact`, `JournalEntry` ni `Ledger`. | `PhaseDriver`; `StateDocument`, `LedgerDocument` unchanged | Assigned |
| UC07-S3-P1 | La operacion se rechazo con `unknownSessionBinding(sessionId)` sin fallback a otro dominio (I25). | `PhaseDriver.recoverContext(sessionId)` -> `DomainPaths.resolveActiveDomain(sessionId)`, `SessionPin.current` | Assigned |
| UC07-S3-P2 | No se leyo el estado, `JournalEntry` ni `ArtifactIndex` de ningun dominio, ni se resolvio un `Domain` alternativo (I32, I33). | `DomainPaths.resolveActiveDomain(sessionId)`; `StateDocument`, `JournalRecord`, `ArtifactIndex` unchanged | Assigned |
| UC07-S3-P3 | No se modifico `Router`, `SessionBinding`, `Domain` ni ninguna otra memoria del dominio. | `DomainPaths`, `SessionPin`; `DomainConfig`, `StateDocument` unchanged | Assigned |
| UC07-S4-P1 | `rebuildJournalIndex(iteration)` reconstruyo el `JournalIndex` desde el directorio del journal, o se leyo directamente el directorio, sin modificar las `JournalEntry` existentes (I14, I35). | `PhaseDriver.recoverContext` -> `JournalIndex.rebuild` / `entries` | Assigned |
| UC07-S4-P2 | La recuperacion devolvio `workContext(domain, phase, iteration, activeStep, pendingSteps, approvedSteps, lastApprovals, lastEntries)` con las ultimas dos `JournalEntry` (o todas si hay menos) y el `Step` activo resuelto (I30, I34, I35). | `PhaseDriver.recoverContext`; `StateDocument`, `JournalIndex`, `FlowManifest.stepRoute` | Assigned |
| UC07-S4-P3 | No se modifico el estado, `Approval`, `Artifact`, `JournalEntry` ni `Ledger`; el `ArtifactIndex` ausente no bloqueo la recuperacion y solo se regenera si un paso lo necesita (I33, I35). | `PhaseDriver.recoverContext`; `StateDocument`, `LedgerDocument`, `JournalRecord`, `ArtifactIndex` unchanged | Assigned |
| UC09-S1-P1 | La operacion devolvio `currentStep(step, contract)` con el `Step` de `current_step` como paso activo y solo el contrato de ese `Step` cargado (I6, I30). | `PhaseDriver.resolveCurrentStep`; `StateDocument.currentStep`; `StepContractDocument` | Assigned |
| UC09-S1-P2 | `current_step` permanecio sin cambios; no se movio ningun `Step` a `approved_steps` ni se creo ninguna `Approval` (I3, I30). | `PhaseDriver.resolveCurrentStep`; `StateDocument` unchanged | Assigned |
| UC09-S1-P3 | No se creo ni modifico `Artifact`, `Iteration`, `JournalEntry` ni `Ledger`. | `PhaseDriver`; `ArtifactRecord`, `JournalRecord`, `LedgerDocument` unchanged | Assigned |
| UC09-S2-P1 | La operacion devolvio `currentStep(step, contract)` con el primer `Step` de `pending_steps` como paso activo y solo el contrato de ese `Step` cargado (I6, I30). | `PhaseDriver.resolveCurrentStep`; `StateDocument.pendingSteps`; `StepContractDocument` | Assigned |
| UC09-S2-P2 | `current_step` y `approved_steps` permanecieron sin cambios; no se creo ninguna `Approval` (I3, I30). | `PhaseDriver.resolveCurrentStep`; `StateDocument` unchanged | Assigned |
| UC09-S2-P3 | No se creo ni modifico `Artifact`, `Iteration`, `JournalEntry` ni `Ledger`. | `PhaseDriver`; `ArtifactRecord`, `JournalRecord`, `LedgerDocument` unchanged | Assigned |
| UC09-S3-P1 | La operacion devolvio `noPendingStep(phase)` sin `Step` activo y sin cargar ningun contrato (I6, I30). | `PhaseDriver.resolveCurrentStep`; `StateDocument.pendingSteps` | Assigned |
| UC09-S3-P2 | No se modifico `current_step`, `approved_steps`, `Artifact`, `JournalEntry` ni `Ledger`; no se creo ninguna `Approval`. | `PhaseDriver`; `StateDocument`, `ArtifactRecord`, `JournalRecord`, `LedgerDocument` unchanged | Assigned |

**TBD rationale (7 postconditions):** all TBD rows belong to UC04 S1 (planned construction flow). They depend on the construction manifest, step contracts and iteration verification that are not defined in v1 (EP-005, AD-016, I31). The target classes are recorded so the future construction design can attach to them, but the postconditions are not testable until EP-005 resolves the manifest and contracts.

## 4. Pattern Candidate List

| Hotspot | Domain Evidence | Candidate Pattern | Intent Fit | Participant Mapping |
|---|---|---|---|---|
| Read-only recovery assembles one context from three memory levels | UC07 S1/S4, I32-I35, AD-015; recovery reports working state and journal entries without changing them | Facade | One stable read-only entry point hides router resolution, state reading, journal reading and optional index rebuilding from the adapter; reduces coupling between UI/CLI invocation and storage conventions | Facade: `PhaseDriver.recoverContext`; Subsystems: `DomainPaths`, `StateDocument`, `JournalIndex`, `ArtifactIndex`; Client: adapter surface |
| Derived indexes may be absent or regenerated on demand | UC07 S4, I35, VP-006; `JournalIndex` rebuilds from directory, `ArtifactIndex` is optional | Virtual Proxy | Defers creation/rebuilding of derived data until a step actually needs it, while keeping the same access surface | Proxy: `JournalIndex` / `ArtifactIndex`; Subject: journal directory / artifact state and files; Client: `PhaseDriver.recoverContext` |
| Active-step resolution has a no-pending-step outcome | UC09 S3, I30, AD-014; pending_steps can be empty and resolution returns `noPendingStep(phase)` | Null Object (Special Case) | Makes the empty pending list an explicit, named result instead of a null step that callers must special-case; candidate only while the rule is small | Special case: `noPendingStep(phase)` result; Context: `PhaseDriver.resolveCurrentStep`; Client: `Agente` |

## 5. Transformation Rationale

- **`StateDocument` owns working-memory fields and exposes them for read-only decisions.** `Domain.currentStep`, `pendingSteps`, `lastApprovedStep`, `approvedSteps` and `summary` become `StateDocument` attributes and read operations. This follows Information Expert: the state document already owns phase, iteration, approvals and artifact records, and it keeps `state.yaml` as the single position source (AD-014, AD-015, I13, I30). Trade-off: `StateDocument` gains getters for lists; `StateDocument` remains history-free.
- **Recovery is an operation on `PhaseDriver`, not a new `Recovery` class.** Recovery coordinates existing experts (`DomainPaths` for domain resolution, `StateDocument` for position, `JournalIndex` for episodes, optional `ArtifactIndex`) and returns a read-only result. Creating a `Recovery` aggregate would duplicate state and add a class with no independent identity; High Cohesion and Low Coupling favor keeping orchestration in `PhaseDriver` (AD-015). Trade-off: `PhaseDriver` grows; EP-009 tracks extraction of an executable recovery helper if this becomes a runtime concern.
- **Derived indexes remain disposable collaborators.** `JournalIndex` maps directly from the domain concept and adds no new class; its `rebuild()` and `entries()` operations implement the fallback of I35. `ArtifactIndex.buildIndex(state)` stays optional and is never a precondition of recovery. This follows the E1 three-level memory decision (AD-005) and VP-006. Trade-off: recovery may read the journal directory directly when the index is absent.
- **Step resolution stays a read-only rule over state plus the loaded step contract.** `PhaseDriver.resolveCurrentStep` uses `StateDocument` current/pending step data and `FlowManifest.stepRoute` / `StepContractDocument` to return `currentStep(step, contract)` or `noPendingStep(phase)`. No separate active-step entity is stored; I30 remains the single rule (AD-014). Trade-off: callers must handle the named no-pending result.
- **Construction capability boundary is an explicit guard, not a new phase class.** Construction is represented by the existing `Phase`/`FlowManifest`/`StepRoute`/`Gate` concepts, but v1 has no construction manifest or step contracts. `PhaseDriver.startConstructionIteration` checks the manifest capability and returns `constructionNotAvailable(phase)` without touching storage; UC04 S1 standard operation postconditions remain TBD until EP-005 (AD-016, I31). This preserves Low Coupling and avoids inventing an unsupported subsystem.
- **Domain resolution for recovery adds one explicit overload.** `DomainPaths.resolveActiveDomain(domain)` resolves the explicitly requested active domain while keeping the E2 precedence chain and failure semantics (`activeDomainRequired`, `unknownSessionBinding`) unchanged. No new package or adapter surface is introduced; the only package edge added in step 8 is `orchestration.phases -> execution.indexing` for optional `ArtifactIndex`, pointing inward and acyclic.
- **Pattern candidates are evidence-bound.** Facade, Virtual Proxy and Null Object/Special Case are proposed only where E3 evidence shows read-only aggregation, optional derived indexes or an explicit empty-step result. They are candidates, not commitments; 9B will decide whether a concrete class or collaborator method is justified.

## 6. Operation Name Registry

| SSD Operation | Design Operation / Entry Point | Classifier / Owner |
|---|---|---|
| UC04 `startConstructionIteration(domain)` | `PhaseDriver.startConstructionIteration` | `PhaseDriver` (NEW in E3; TBD EP-005) |
| UC04 `verifyConstructionStep(step, evidence)` | `PhaseDriver.verifyConstructionStep` | `PhaseDriver` (NEW in E3; TBD EP-005) |
| UC04 `approveStep(token)` (include UC06) | `ApprovalRegistry.approveStep` / `PhaseDriver.approveStep` | `ApprovalRegistry` / `PhaseDriver` (reused UC06) |
| UC04 `closeConstructionIteration(domain)` | `PhaseDriver.closeConstructionIteration` | `PhaseDriver` (NEW in E3; TBD EP-005) |
| UC07 `recoverContext(domain)` | `PhaseDriver.recoverContext` + `DomainPaths.resolveActiveDomain(domain)` | `PhaseDriver` (NEW in E3) / `DomainPaths` (NEW overload in E3) |
| UC07 `recoverContext()` | `PhaseDriver.recoverContext` + `DomainPaths.resolveActiveDomain()` | `PhaseDriver` (NEW in E3) / `DomainPaths` (reused E2) |
| UC07 `recoverContext(sessionId)` | `PhaseDriver.recoverContext` + `DomainPaths.resolveActiveDomain(sessionId)` + `SessionPin.current` | `PhaseDriver` (NEW in E3) / `DomainPaths` + `SessionPin` (reused E2) |
| UC09 `resolveCurrentStep(state)` | `PhaseDriver.resolveCurrentStep` | `PhaseDriver` (reused E2) |

## 7. Design Operations NEW in E3

| Design Operation | Class | Package | Scenario / Registry Use |
| :--- | :--- | :--- | :--- |
| `startConstructionIteration(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC04 S1/S2 (TBD EP-005) |
| `verifyConstructionStep(step, evidence)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC04 S1 (TBD EP-005) |
| `closeConstructionIteration(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC04 S1 (TBD EP-005) |
| `proposeConstructionStep(iteration)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC04 S1 self (TBD EP-005) |
| `checkConstructionManifest(phase)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC04 S2 self |
| `verifyIteration(iteration)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC04 S1 self (TBD EP-005) |
| `recoverContext(domain)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC07 S1/S4 |
| `recoverContext()` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC07 S2 |
| `recoverContext(sessionId)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC07 S3 |
| `loadStepContract(step)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC09 S1/S2 self (discovered in 9B) |
| `resolveActiveDomain(domain)` | `DomainPaths` | `elvenforge.execution.paths` | UC07 S1/S4 (NEW overload) |
| `pendingSteps()` | `StateDocument` | `elvenforge.storage.conventions` | UC07 S1/S4, UC09 S1-S3 |
| `approvedSteps()` | `StateDocument` | `elvenforge.storage.conventions` | UC07 S1/S4 |
| `approvals()` | `StateDocument` | `elvenforge.storage.conventions` | UC07 S1/S4 |

## Validation Checklist

- [x] Every domain concept in scope mapped to a software class/interface
- [x] Every divergence from the domain model explicitly justified
- [x] Every software class has at least one responsibility assigned
- [x] Every Operation Contract postcondition covered in the traceability matrix (33 of 33)
- [x] Unassigned postconditions explicitly marked as TBD with rationale (7 TBD in UC04 S1, EP-005)
- [x] Every pattern candidate has problem evidence from the domain model
- [x] Pattern participants mapped to domain concepts
- [x] Transformation consistent with package boundaries from step 8
- [x] Traceability preserved from design elements back to domain concepts
- [x] Method signatures, algorithms, and implementation details are absent
- [x] New design operations in E3 are marked `NEW in E3` in class diagrams and recorded in section 7
