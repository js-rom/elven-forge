# SW Architecture Document - Elaboration E7

> Documentacion 4+1 del estado actual de Elven-Forge. Las decisiones viven en `Design Decisions.md`, los flujos en `Process Views/` y la evidencia por iteracion en `Deltas/`. Este documento nunca acumula secciones por iteracion.

- [Design Decisions](Architecture/Design%20Decisions.md)
- [Process Views](Architecture/Process%20Views)
- [Architecture Deltas](Architecture/Deltas)
- [E1 Architecture Delta](Architecture/Deltas/E1%20Architecture%20Delta.md)
- [E2 Architecture Delta](Architecture/Deltas/E2%20Architecture%20Delta.md)
- [E3 Architecture Delta](Architecture/Deltas/E3%20Architecture%20Delta.md)
- [E4 Architecture Delta](Architecture/Deltas/E4%20Architecture%20Delta.md)
- [E5 Architecture Delta](Architecture/Deltas/E5%20Architecture%20Delta.md)
- [E6 Architecture Delta](Architecture/Deltas/E6%20Architecture%20Delta.md)
- [E7 Architecture Delta](Architecture/Deltas/E7%20Architecture%20Delta.md)
- [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)
- [Architectural Decisions](../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md)

## Sources

| Source | What it provides | Iteration |
| :--- | :--- | :--- |
| [Vision and Business Case](../02%20Requirements/vision.md) | Alcance del producto, stakeholders y criterios de exito | I1 |
| [Use Case Model](../02%20Requirements/Use%20Case%20Model.md) | 18 casos de uso y seleccion del ranking; E7 anade soporte S1-S4 sin UCs nuevos | I1, E1, E2, E3, E4, E5, E6, E7 |
| [Supplementary Specification](../02%20Requirements/supplementary-specification.md) | Factores FURPS+, escenarios de calidad y open issues | I1, refinado E1, E2, E3, E4, E5, E6 y E7 |
| [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md) | Drivers Drv-01..Drv-27, prioridades, riesgos over/under-engineering | E1, E2, E3, E4, E5, E6, E7 |
| [Architectural Decisions](../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md) | AD-001..AD-028, VP-001..VP-010, EP-001..EP-013 | E1, E2, E3, E4, E5, E6, E7 |
| [Architectural Analysis History](../02%20Requirements/Architectural%20Analysis/History) | Bloques FURPS+ por iteracion (E1, E2, E3, E4, E5, E6, E7) | E1, E2, E3, E4, E5, E6, E7 |
| [Technical memos](../02%20Requirements/Technical%20memos) | 3 memos heredados + 3 E1 + 3 E2 + 3 E3 + 3 E4 + 3 E5 + 3 E6 + 3 E7 (early feedback loop, strict quality policy and allowlist, local Sonar MCP bridge and final gate) | I1, E1, E2, E3, E4, E5, E6, E7 |
| [Domain Model](../01%20Business%20Modeling/Domain%20Model.md), [Domain Semantics](../01%20Business%20Modeling/Domain%20Semantics.md), [Domain Invariants](../01%20Business%20Modeling/Domain%20Invariants.md) | Lenguaje comun e invariantes I1-I51 | E1, E2, E3, E4, E5, E6, E7 |
| [SSDs](../02%20Requirements/SSDs) y [Operation Contracts](../02%20Requirements/Operation%20Contracts) | 18 SSD UC + 4 SSD soporte E7; 18 contratos UC + 4 contratos soporte E7 (227 postcondiciones: 206 UCs + 21 E7; 14 con TBD EP-005 en UC04/UC05) | E1, E2, E3, E4, E5, E6, E7 |
| [Logical View package diagram](Logical%20View/elvenforge.packageDiagram.plantuml), diagramas de capa, 11 class diagrams (26 clasificadores) y 65 DSD; mapas de transicion [E1](Logical%20View/01%20E1%20domain-to-design-transition.md), [E2](Logical%20View/02%20E2%20domain-to-design-transition.md), [E3](Logical%20View/03%20E3%20domain-to-design-transition.md), [E4](Logical%20View/04%20E4%20domain-to-design-transition.md), [E5](Logical%20View/05%20E5%20domain-to-design-transition.md), [E6](Logical%20View/06%20E6%20domain-to-design-transition.md) y [E7](Logical%20View/07%20E7%20domain-to-design-transition.md) | Paquetes, clases, escenarios y asignacion de postcondiciones | E1, E2, E3, E4, E5, E6, E7 |
| [Use Case Realizations](Use%20Case%20Realization) | 18 UCR UC + 4 UCR soporte E7; 227/227 postcondiciones verificadas en diseno (206 UC + 21 E7) | E1, E2, E3, E4, E5, E6, E7 |
| [E1 Plan](../08%20Project%20Management/01%20E1%20Plan.md), [E2 Plan](../08%20Project%20Management/02%20E2%20Plan.md), [E3 Plan](../08%20Project%20Management/03%20E3%20Plan.md), [E4 Plan](../08%20Project%20Management/04%20E4%20Plan.md), [E5 Plan](../08%20Project%20Management/04%20E5%20Plan.md), [E6 Plan](../08%20Project%20Management/05%20E6%20Plan.md) y [E7 Plan](../08%20Project%20Management/07%20E7%20Plan.md) | Alcance, tailoring y criterios de salida | E1, E2, E3, E4, E5, E6, E7 |

## 1. Scope and Architecture Drivers

### Current scope (E7)

- S1 Flujo de feedback temprano de calidad en 14A-14D: contrato, loop local read-only y politica estricta.
- S2 Puente SonarQube MCP Server oficial + SonarQube for IDE Connected Mode: `analyze_file_list` en stdio con toolsets `ide,rules`, token local y sin secretos en git.
- S3 Politica estricta de calidad: `quality_report.py` y `test_gates.py` bloquean todo hallazgo nuevo no allowlistado de `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` y `CODE_SMELL` con independencia de severidad; allowlist exacta.
- S4 Configuracion local del host (`.vscode`, `opencode.json`, `.env.sonar` ignorados) y `registro-horario/pom.xml` (SonarScanner/JaCoCo); gate final de servidor en 14B/14D.
- Baseline E1-E6 vigente: 18/18 UCs full, sin UCs diferidos; E7 es soporte/tooling y no modifica cobertura. Tailoring ejecutado: pasos 5-6, 11, 12, 14A-14D, 15-16 fuera del alcance de ejecucion del dominio.

### Key drivers

- **Drv-01 integridad del estado (R-01):** gate y aprobacion dejan una sola entrada y rechazan tokens fuera de orden sin escribir.
- **Drv-02 resolucion determinista de rutas (Sec-01):** toda ruta sale del esquema activo; un placeholder sin valor falla explicitamente y nunca se inventa una ruta.
- **Drv-03 persistencia sin perdida (R-02):** un fallo deja el artefacto en `approved`, reporta lote incompleto y el reintento solo escribe pendientes.
- **Drv-04 evidencia y auditabilidad (F-01):** cada aprobacion registra fase, paso, token canonico y fecha; cada paso persistido deja JournalEntry.
- **Drv-05 paridad seed-host (S-01):** semilla y host identicos salvo EOL/BOM; cualquier diferencia de contenido falla la paridad.
- **Drv-06 portabilidad sin dependencias (S-03/S-04):** runtime solo stdlib Python 3; un CLI nuevo se soporta con adaptador.
- **Drv-07 economia de contexto (P-01/P-02):** solo se carga el contrato del paso actual; validacion bajo 2 s en 44 artefactos.
- **Drv-08 sesiones aisladas (R-04/U-03):** dos sesiones con dominios activos distintos resuelven su dominio sin `--domain`; un pin desconocido falla ruidosamente.
- **Drv-09 extensibilidad (S-02):** anadir paso, skill o rubrica toca solo contratos y manifiestos; la paridad confirma alineacion.
- **Drv-10 registro explicito de dominios y seleccion inequivoca (U-04):** el router admite una entrada por dominio con config/schema validos; ambiguedad o pin desconocido fallan sin fallback.
- **Drv-11 integridad del cierre del lote de inception (R-05):** inception cierra solo si todo artefacto aprobado del lote esta persistido y `batchComplete=true`.
- **Drv-12 bootstrap determinista de proyecto (F-05/R-06):** `startProject` registra dominio, copia seed e inicializa estado antes del primer paso; duplicado o stack desconocido rechazan sin efectos.
- **Drv-13 resolucion determinista del paso activo (F-06):** `current_step` se conserva mientras siga pendiente; si no, se toma el primero de `pending_steps`; si esta vacio, `noPendingStep(phase)`; solo se carga el contrato del paso activo.
- **Drv-14 recuperacion read-only del contexto (R-03):** tras compactacion o nueva sesion se resuelve el dominio activo, se leen estado y ultimos dos registros del journal y se devuelve el contexto sin modificar memoria; un indice ausente se reconstruye o se lee el directorio.
- **Drv-15 flujo de construccion ejecutable con gate de desplegabilidad (F-07):** la fase construction declara manifiesto, contratos de paso, gates y skills propios; cada iteracion `C#` diseña y verifica un caso de uso fully dressed (`S1`) como delta sobre la arquitectura base y ejecuta una tarea de despliegue/entorno (`D1`) desde el `Deployment Backlog`; la verificacion exige Deployability `DONE` o `DEFERRED` aprobado (AD-029, I56). Sin manifiesto declarado, `startConstructionIteration` sigue devolviendo `constructionNotAvailable(phase)` sin efectos.
- **Drv-16 extension declarativa del flujo alineada con mapa y manifiesto (S-08):** anadir Step, Skill o Rubric actualiza su contrato, `FlowMap` y `FlowManifest`/gates; la paridad comprueba ids de paso/gate, secciones del contrato y artifact ids producidos contra el Schema activo, rechazando desalineaciones sin estado parcial.
- **Drv-17 paridad del metodo con errores de contenido y avisos de formato separados (R-08):** la paridad compara schema host con la semilla espejo y valida `FlowMap`, `FlowManifest` y contratos; ausencia o diferencia de contenido falla con hallazgos por ruta, mientras que solo EOL/BOM avisan y no bloquean.
- **Drv-18 instalacion y actualizacion fijadas a revision sin reescribir artefactos (F-08):** install fija una `MethodRevision` y pone metodo y ejecucion en la misma revision; update mueve la revision preservando los artefactos de dominio; `verifyInstallation` reporta coincidencia o mismatch explicito.
- **Drv-19 frontera explicita de capacidad de transicion con aprobacion y evidencia por paso (F-09):** sin manifiesto ni contratos de transicion, `startTransition(domain)` devuelve `transitionNotAvailable(phase)` sin ofrecer `DeliveryStep` ni crear aprobaciones, `DeliveryRecord` o journal; cada `DeliveryStep` exige aprobacion y evidencia; UC05 S2 queda en TBD hasta EP-005.
- **Drv-20 portabilidad CLI verificada contra contratos del adaptador de referencia (S-05):** `portFlow(cli, surface)` mapea comandos, skills y subagentes a `AdapterSurface` y `verifyAdapterContracts` confirma que cada `Step` ejecuta el mismo contrato que el adaptador de referencia; superficie incompleta o divergencia rechazan sin cambiar contratos de paso ni registrar el adaptador (I23, I24, I44; EP-011).
- **Drv-21 publicacion condicionada a paridad verde, iteracion cerrada y tag inmutable (R-06):** `publishVersion(tag)` registra `Publication` sobre `MethodRevision` solo con paridad verde y cierre en el `Ledger` con historial; errores de paridad, iteracion abierta o tag existente rechazan sin crear ni reescribir tag (I8, I39, I45, I46; VP-008, EP-010).
- **Drv-22 consulta read-only del estado del proceso con distincion de dominio activo (F-10):** `inspectProcessStatus()` devuelve el dominio activo, fase, iteracion, paso activo, pasos pendientes y artefactos pendientes derivados de estado/artefactos sin mutar memoria; con varios dominios distingue el activo y un dominio ambiguo devuelve `activeDomainRequired(registeredDomains)` sin auto-seleccion.
- **Drv-23 evidencia de aprobaciones consultable sin reconstruccion de memoria (R-07):** `getApprovalEvidence()` devuelve un registro con pasos aprobados (fase, paso, token canonico, fecha) y decisiones del journal desde `ApprovalRecord`/`JournalIndex`; si falta el indice derivado se reconstruye o lee del directorio; no muta estado, aprobaciones ni journal.
- **Drv-24 upgrade slice -> full preservando contratos y TBD (S-06):** elevar un slice existente a full anade DSD/UCR y trazabilidad de diseno preservando su SSD, identificadores y postcondiciones del Operation Contract y manteniendo TBD de EP-005; los 18 UCs alcanzan nivel full.

- **Drv-25 feedback temprano de calidad sobre lineas cambiadas de test y produccion (F-11):** `runEarlyQualityCheck(changedPaths)` devuelve hallazgos para lineas cambiadas mediante el puente MCP/IDE read-only; un hallazgo bloqueante repite el microciclo hasta corregirlo o allowlistarlo exactamente; un puente no disponible devuelve `bridgeUnavailable`/skip y nunca PASS (AD-026, I49, I51).
- **Drv-26 politica estricta de new code con allowlist exacta (R-08):** bajo blocking, todo `QualityFinding` nuevo no allowlistado de BUG, VULNERABILITY, SECURITY_HOTSPOT o CODE_SMELL bloquea con independencia de severidad; el legacy en lineas no tocadas es deuda; la allowlist exige rule#component:line, razon, aprobador y fecha (AD-027, I50).
- **Drv-27 puente local oficial que preserva el gate de servidor y la configuracion segura (S-07):** SonarQube MCP Server en stdio con `ide,rules`, read-only y user token analiza ficheros mediante SonarQube for IDE Connected Mode; el gate de servidor con scanner + `quality_report.py` se ejecuta en 14B/14D; `.env.sonar`, `.vscode` y `opencode.json` quedan fuera de git (AD-028, I51, VP-010, EP-013).

## 2. Significant Decisions and Rationale

Las decisiones `D##` viven en [Design Decisions](Architecture/Design%20Decisions.md) con iteracion, estado, supersesion y mapeo a `AD-##`. Este documento no las repite.

| View | Decisions vigentes |
| :--- | :--- |
| Use Case / Process | D02, D04, D05, D07, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D27, D29, D30, D31 |
| Logical / Development | D01, D03, D06, D08, D10, D11, D12, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D27, D29, D30, D31 |
| Presentation | D06, D10 |
| Physical / Data | D07, D08, D09, D17, D21, D24, D25, D26, D27, D29, D30, D31 |

## 3. Architecture Overview

### Processing elements

- `elvenforge.orchestration`: `PhaseDriver` coordina el cursor de iteracion, el avance de paso, la escritura de artefactos, el cierre, `resolveCurrentStep` (E3), `recoverContext`, `loadStepContract`, las operaciones de construccion TBD, `extendFlow`/`validateStepContract`/`validateSkillOrRubric` (E4), `startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`publishVersion`/`verifyIterationClosed`/`tagRevision` (E5) y en E6 anade `startIteration`/`closeIteration` wrappers y las consultas `inspectProcessStatus`, `readProcessState`, `listOtherDomains`, `listActiveDomains`, `getApprovalEvidence`, `readApprovals`, `readJournalDecisions`, `rebuildJournalIndex` (NEW in E6); `elvenforge.orchestration.agent` aporta las reglas globales.
- `elvenforge.execution`: `DomainPaths` resuelve dominio, router, `artifacts_root`, rutas, registro/consulta/seleccion/resolucion de dominios, `resolveActiveDomain(domain)` (E3), `seedMirrorPath(schema)` (E4) y `listDomains`/`schemaPath`/`checkDomainEntry`/`registerRouterEntry` para las consultas/bootstrap; `SessionPin` conserva el pin de sesion; `ApprovalRegistry` normaliza tokens, comprueba orden y registra aprobaciones; `CheckEngine` evalua checks declarados (`validateArtifact`/`locateArtifact`/`applyChecks`) y en E6 apoia el diseno full de UC10; `ArtifactIndex` construye el indice derivado opcional y ejecuta `verifyBatch` (usado por la consulta de estado); en `execution.parity`, `ParityChecker` aporta `checkParity`/`checkFlowParity`/`compareSchemaMirror`/`compareFlowParity`; en `execution.paths`, `Installation` aporta `installFramework`, `updateFramework` y `verifyInstallation`; paridad y docs completan la capa. Runtime stdlib Python 3.
- `elvenforge.method`: manifiestos `FlowManifest` (pasos, gates, checks, presupuestos) con `validateExtension` y `compareMapAndManifest` (E4); `FlowMap` (E4) mantiene el mapa legible alineado con el manifiesto; contratos de paso (`StepContractDocument`), rubricDocs, contratos, skills; en E5/E6 `FlowManifest` y `FlowMap` aportan rutas/contratos de referencia para portabilidad y diseno full de slices; construccion tiene manifiesto, contratos y gates propios (C1, AD-029) y transicion sigue sin manifiesto ni contratos (EP-005).
- `elvenforge.storage`: `SchemaCatalog` con esquema activo y semilla espejo, consultado para `templateFor`/artifact ids y seed de instalacion; registros de convenciones (`StateDocument`, `ApprovalRecord`, `ArtifactRecord`, `JournalRecord`, `JournalIndex`, `ArtifactIndex` derivado en execution, `LedgerDocument`); `StateDocument` amplia en E3 la memoria de trabajo y sus lecturas, y en E6 alimenta las consultas read-only `ProcessStatus` y `ApprovalEvidence` junto con `ApprovalRecord`/`JournalIndex`/`ArtifactIndex`; `LedgerDocument` aporta cierre de iteracion/publicacion (I8, I45, I47, I48).
- `elvenforge.adapters`: `AdapterSurface` del adaptador (referencia OpenCode); en E5 `AdapterSurface` (NEW in E5 class) aporta `portFlow`, `describeCliSurface`, `mapSurfaceToAdapter` y `verifyAdapterContracts` y depende hacia dentro de `method.contracts`/`method.flows`; en E6 las consultas de estado/evidencia no anaden clases ni dependencias al adaptador; el pin de dominio por sesion se apoya en `SessionPin` (`execution.paths`).
- **E7 quality tooling:** `QualityGateEngine` en `execution.validation` anade 16 operaciones NEW in E7 para early check, bridge local MCP/IDE, politica estricta y verificacion del host; reutiliza `CheckEngine`, `ContractDocument`, `FlowManifest`, `StateDocument` y `DomainPaths`; `PhaseDriver` orquesta 14B/14C/14D; no anade paquetes ni clases fuera de `QualityGateEngine`.

### Data elements

- `state.yaml` por dominio: fase, iteracion, estado, cursor de pasos, `current_step`, `pending_steps`, `lastApprovedStep`, `approved_steps`, `summary`, aprobaciones y registros de artefactos; sin historia. `pendingSteps`/`lastApprovedStep`/`summary` son la memoria de trabajo E3 (I30, I34); en E6 no se anaden claves.
- Router (`openspec/config.yaml`) y configuracion por dominio (`config.yaml`, con `schema` y `artifacts_root`); un pin por sesion en `.atl/sessions/<session-id>.domain`.
- `journal/{iteration}/notes`: notas append-only de paso/artefacto; `index.json` derivado de las notas, reconstruible si falta (I14, I35).
- Ledger de iteraciones por dominio (`LedgerDocument`): estado, fechas, fiabilidad y calibracion; en E6 los upgrades slice->full se marcan `counts_for_average: false` para no duplicar UCs en la media acumulada.
- Esquema activo (`schema.yaml`, plantillas, instrucciones, state template) y su semilla espejo, byte-identicos salvo EOL/BOM (I21); la paridad amplia el alcance a `FlowMap`, `FlowManifest`, contratos y gates (VP-007, I36-I39).
- `Installation` por proyecto consumidor: fija una `MethodRevision` fuera de los artefactos del dominio; install/update no reescriben artefactos y verify reporta coincidencia o mismatch (I40, I41).
- `ProcessStatus` es una vista read-only derivada en lectura de `StateDocument` (`currentStep`, `pendingSteps`, `approvedSteps`), `ArtifactIndex` y `DomainPaths.listDomains`; reporta dominio activo, fase, iteracion, paso activo, pasos y artefactos pendientes sin persistir copia ni cambiar seleccion (I47, AD-023).
- `ApprovalEvidence` es un registro consultable derivado en lectura de `ApprovalRecord`/`StateDocument.approvals` y `JournalIndex.entries`; expone fase, paso, token canonico, fecha y decisiones del journal y tolera indice ausente reconstruyendolo/leyendolo del directorio (I35, I48, AD-024).
- `Transition`/`DeliveryRecord` (E5) y `Publication`/tag (E5) conservan su modelo; en E6 UC04/UC05 mantienen TBD EP-005 en contratos/DSD/UCR y los upgrades no alteran SSD/contratos de slices cerrados.
- Artefactos persistidos master-only bajo `{artifacts_root}/{path}`, un unico path por iteracion (I16); `ArtifactIndex` derivado y opcional (VP-006, I35).
- `QualityFinding` (rule, kind, severity, component, line, source), `QualityPolicy` (scope, blockingTypes, mode), `QualityGate` (gate, verdict, scope) y `QualityAllowlistEntry` (rule, component, line, reason, approvedBy, date) son conceptos de calidad E7; baseline/allowlist siguen en convenciones del dominio y no se anaden claves a `state.yaml` (I49-I51).

### Connectors

- CLI -> adaptador -> `PhaseDriver`/`DomainPaths`; `gate.py` registra aprobaciones en el estado; `validate_step.py` evalua manifiestos de checks; el sistema de ficheros recibe estado, journal y artefactos; git submodule distribuye el metodo. Sin red ni base de datos.
- E3 anade adaptador -> `PhaseDriver.recoverContext`/`resolveCurrentStep` sobre `DomainPaths`, `StateDocument` y `JournalIndex`; `ArtifactIndex` es opcional y no bloquea la recuperacion.
- E4 anade adaptador -> `PhaseDriver.extendFlow` (sobre `FlowManifest`, `SchemaCatalog` y `ParityChecker`), `ParityChecker.checkParity` (read-only sobre `DomainPaths`, `FlowManifest`, `FlowMap` y `SchemaCatalog`) e `Installation.installFramework`/`updateFramework`/`verifyInstallation` (sobre `DomainPaths` y `SchemaCatalog`).
- E5 anade `AdapterSurface.portFlow` (sobre `ContractDocument`, `FlowManifest` y `FlowMap`), `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition` (frontera `transitionNotAvailable` en v1; TBD EP-005) y `PhaseDriver.publishVersion` (sobre `ParityChecker`, `LedgerDocument` e `Installation`; tag inmutable).
- E6 anade CLI/adaptador -> `PhaseDriver.inspectProcessStatus`/`getApprovalEvidence` (read-only sobre `DomainPaths`, `StateDocument`, `ArtifactIndex`, `ApprovalRegistry` y `JournalIndex`) y reutiliza los conectores existentes (`CheckEngine`, `ApprovalRegistry`, `Installation`, `LedgerDocument`) para los DSD de upgrades slice->full.
- E7 anade `QualityGateEngine` como fachada read-only de calidad: `runEarlyQualityCheck`/`requestLocalAnalysis` consultan el SonarQube MCP Server oficial en stdio y SonarQube for IDE Connected Mode (`analyze_file_list`), `evaluateQualityPolicy` aplica la politica estricta y allowlist exacta, `verifyQualityIntegration` comprueba binding/MCP/scanner sin mutar el host; el gate final de servidor con scanner Maven + `quality_report.py` sigue siendo autoritativo en 14B/14D.
- Diagramas autoritativos: [package diagram raiz](Logical%20View/elvenforge.packageDiagram.plantuml) y sus diagramas de capa; los flujos viven en Process Views. Este documento no incrusta diagramas.

## 4. 4+1 Views

### 4.1 Use Case View

**Intent:** describir los escenarios que ejercitan la arquitectura y su trazabilidad a diseno. **Scope:** E1 S1-S4 (UC11, UC06, UC10, UC03) + E2 S1-S3 (UC08, UC02, UC01) + E3 S1-S3 (UC04, UC07, UC09) + E4 S1-S3 (UC12, UC14, UC15) + E5 S1-S3 (UC05, UC13, UC16) + E6 S1-S8 (UC17, UC18 full y upgrades) + E7 S1-S4 (soporte de feedback temprano de calidad, puente MCP/IDE, politica estricta y verificacion del host).

**Main diagram(s):** SSDs de los 18 UCs + 4 SSDs de soporte E7 en `02 Requirements/SSDs/`; 18 UCR de UC + 4 UCR de soporte E7 en [Use Case Realization](Use%20Case%20Realization); mapas de transicion [E1](Logical%20View/01%20E1%20domain-to-design-transition.md) a [E7](Logical%20View/07%20E7%20domain-to-design-transition.md).

**Key constraints:** invariantes I1-I51; 206 postcondiciones de contrato UC + 21 postcondiciones de soporte E7 (227 totales; 14 TBD EP-005 en UC04/UC05); mapa E7 21/21 asignadas (0 TBD); 18/18 UCR UC y 4/4 UCR soporte E7 con postcondiciones verificadas; cobertura 18/18 UCs full; la validacion no muta estado, el feedback local es read-only y el gate de servidor 14B/14D es autoritativo.

**Decisions and rationale:** D02, D04, D05, D07, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D27, D29, D30, D31.

### 4.2 Logical View

**Main diagram(s):** [elvenforge.packageDiagram](Logical%20View/elvenforge.packageDiagram.plantuml); capas [adapters](Logical%20View/elvenforge.adapters.packageDiagram.plantuml), [orchestration](Logical%20View/elvenforge.orchestration.packageDiagram.plantuml), [execution](Logical%20View/elvenforge.execution.packageDiagram.plantuml), [method](Logical%20View/elvenforge.method.packageDiagram.plantuml), [storage](Logical%20View/elvenforge.storage.packageDiagram.plantuml). Clases (11 diagramas, 26 clasificadores): [adapters](Logical%20View/elvenforge.adapters.classDiagram.plantuml), [orchestration.phases](Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml), [execution.paths](Logical%20View/elvenforge.execution.paths.classDiagram.plantuml), [execution.gates](Logical%20View/elvenforge.execution.gates.classDiagram.plantuml), [execution.indexing](Logical%20View/elvenforge.execution.indexing.classDiagram.plantuml), [execution.validation](Logical%20View/elvenforge.execution.validation.classDiagram.plantuml), [execution.parity](Logical%20View/elvenforge.execution.parity.classDiagram.plantuml), [storage.conventions](Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml), [storage.schema](Logical%20View/elvenforge.storage.schema.classDiagram.plantuml), [method.flows](Logical%20View/elvenforge.method.flows.classDiagram.plantuml), [method.contracts](Logical%20View/elvenforge.method.contracts.classDiagram.plantuml). Estructura de artefactos (E8): [common](Logical%20View/elvenforge.artefactos.common.classDiagram.plantuml) y 40 diagramas de clases individuales, uno por artefacto (`elvenforge.artefactos.<subdominio>.<artefacto>.classDiagram.plantuml`); ver la tabla de estructura de artefactos al final de esta sección. DSD (65: 58 E1-E6 + 7 E7) y mapas de transicion [E1](Logical%20View/01%20E1%20domain-to-design-transition.md) a [E7](Logical%20View/07%20E7%20domain-to-design-transition.md).

**Key constraints:** dependencias solo hacia dentro y sin ciclos; 21 paquetes y 48 aristas (6 package diagrams revisados a E7, sin paquetes/aristas nuevas); `QualityGateEngine` es la unica clase nueva en `execution.validation` con 16 operaciones NEW in E7; 26 clasificadores en 11 class diagrams y 65 DSD; DSD E7: E7-S1 S1-S2, E7-S2 S1-S2, E7-S3 S1-S2, E7-S4 S1; `design-consistency.ps1` errors=0 warnings=0 dcds=26 dsds=65; SVGs exportados 82/82.

**Decisions and rationale:** D01, D03, D06, D08, D10, D11, D12, D13, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D27, D29, D30, D31.

**Estructura de artefactos (E8):**

| Subdominio | Diagramas de clases individuales |
| :--- | :--- |
| Negocio | [`ArchitecturalAnalysis`](Logical%20View/elvenforge.artefactos.negocio.architecturalAnalysis.classDiagram.plantuml), [`ArchitecturalDecisions`](Logical%20View/elvenforge.artefactos.negocio.architecturalDecisions.classDiagram.plantuml), [`DomainInvariants`](Logical%20View/elvenforge.artefactos.negocio.domainInvariants.classDiagram.plantuml), [`DomainModel`](Logical%20View/elvenforge.artefactos.negocio.domainModel.classDiagram.plantuml), [`DomainRules`](Logical%20View/elvenforge.artefactos.negocio.domainRules.classDiagram.plantuml), [`DomainSemantics`](Logical%20View/elvenforge.artefactos.negocio.domainSemantics.classDiagram.plantuml), [`Glossary`](Logical%20View/elvenforge.artefactos.negocio.glossary.classDiagram.plantuml), [`IterationPlan`](Logical%20View/elvenforge.artefactos.negocio.iterationPlan.classDiagram.plantuml), [`OperationContract`](Logical%20View/elvenforge.artefactos.negocio.operationContract.classDiagram.plantuml), [`RequirementsRanking`](Logical%20View/elvenforge.artefactos.negocio.requirementsRanking.classDiagram.plantuml), [`SSD`](Logical%20View/elvenforge.artefactos.negocio.ssd.classDiagram.plantuml), [`SupplementarySpecification`](Logical%20View/elvenforge.artefactos.negocio.supplementarySpecification.classDiagram.plantuml), [`TechnicalMemo`](Logical%20View/elvenforge.artefactos.negocio.technicalMemo.classDiagram.plantuml), [`UseCase`](Logical%20View/elvenforge.artefactos.negocio.useCase.classDiagram.plantuml), [`UseCaseModel`](Logical%20View/elvenforge.artefactos.negocio.useCaseModel.classDiagram.plantuml), [`Vision`](Logical%20View/elvenforge.artefactos.negocio.vision.classDiagram.plantuml) |
| Diseño | [`ArchitectureDelta`](Logical%20View/elvenforge.artefactos.diseno.architectureDelta.classDiagram.plantuml), [`ClassDiagram`](Logical%20View/elvenforge.artefactos.diseno.classDiagram.classDiagram.plantuml), [`DataModel`](Logical%20View/elvenforge.artefactos.diseno.dataModel.classDiagram.plantuml), [`DesignDecisions`](Logical%20View/elvenforge.artefactos.diseno.designDecisions.classDiagram.plantuml), [`DesignSequenceDiagram`](Logical%20View/elvenforge.artefactos.diseno.designSequenceDiagram.classDiagram.plantuml), [`DomainToDesignTransition`](Logical%20View/elvenforge.artefactos.diseno.domainToDesignTransition.classDiagram.plantuml), [`JPAMapping`](Logical%20View/elvenforge.artefactos.diseno.jpaMapping.classDiagram.plantuml), [`LogicalPackages`](Logical%20View/elvenforge.artefactos.diseno.logicalPackages.classDiagram.plantuml), [`PackageDiagram`](Logical%20View/elvenforge.artefactos.diseno.packageDiagram.classDiagram.plantuml), [`ProcessView`](Logical%20View/elvenforge.artefactos.diseno.processView.classDiagram.plantuml), [`SWArchitectureDocument`](Logical%20View/elvenforge.artefactos.diseno.swArchitectureDocument.classDiagram.plantuml), [`UseCaseRealization`](Logical%20View/elvenforge.artefactos.diseno.useCaseRealization.classDiagram.plantuml) |
| UI | [`DesignSystem`](Logical%20View/elvenforge.artefactos.ui.designSystem.classDiagram.plantuml), [`InteractionSpec`](Logical%20View/elvenforge.artefactos.ui.interactionSpec.classDiagram.plantuml), [`UITechnologyMapping`](Logical%20View/elvenforge.artefactos.ui.uiTechnologyMapping.classDiagram.plantuml), [`VisualSpec`](Logical%20View/elvenforge.artefactos.ui.visualSpec.classDiagram.plantuml) |
| Pruebas | [`AcceptancePlan`](Logical%20View/elvenforge.artefactos.pruebas.acceptancePlan.classDiagram.plantuml), [`AcceptanceTest`](Logical%20View/elvenforge.artefactos.pruebas.acceptanceTest.classDiagram.plantuml), [`ImplementationCode`](Logical%20View/elvenforge.artefactos.pruebas.implementationCode.classDiagram.plantuml), [`IntegrationTest`](Logical%20View/elvenforge.artefactos.pruebas.integrationTest.classDiagram.plantuml), [`IterationVerification`](Logical%20View/elvenforge.artefactos.pruebas.iterationVerification.classDiagram.plantuml), [`TestEvidence`](Logical%20View/elvenforge.artefactos.pruebas.testEvidence.classDiagram.plantuml), [`TestPlan`](Logical%20View/elvenforge.artefactos.pruebas.testPlan.classDiagram.plantuml), [`UnitTest`](Logical%20View/elvenforge.artefactos.pruebas.unitTest.classDiagram.plantuml) |

### 4.3 Development View

**Main diagram(s):** diagramas de capa de la seccion 4.2; sin diagrama de build. Scripts en `scripts/` y skills en `.agents/skills/`.

**Key constraints:** runtime solo stdlib (D10); manifiestos y checks declarativos (D06, D11); paridad seed-host y de flujo con `check_parity.py` (D12, D20); E7 actualiza `contracts/quality.md`, pasos 14A-14D/01, rubrica de calidad, `quality_report.py` y `test_gates.py`, y configura el host local (`registro-horario/pom.xml` + ficheros ignorados); el gate final usa `quality_report.py --policy blocking` con bloqueo estricto de los cuatro tipos; `bridgeUnavailable` es skip/warning, nunca PASS; verificacion con `test_gates.py`, `check_parity.py`, `validate_step`, PlantUML export 82/82 y design consistency.

**Decisions and rationale:** D06, D10, D11, D12, D19, D20, D22, D23, D25, D26, D27, D29, D30, D31.

### 4.4 Process View

**Main diagram(s):**

| Scenario | Flow | Iteration |
| :--- | :--- | :--- |
| UC11 Persistir los artefactos aprobados | [Artifact Persistence Process View](Architecture/Process%20Views/Artifact%20Persistence.md) | E1 |
| UC06 Aprobar un paso del flujo | [Gate Approval Process View](Architecture/Process%20Views/Gate%20Approval.md) | E1 |
| UC10 Validar un artefacto | [Artifact Validation Process View](Architecture/Process%20Views/Artifact%20Validation.md) | E1 |
| UC03 Ejecutar una iteracion de elaboracion | [Iteration Execution Process View](Architecture/Process%20Views/Iteration%20Execution.md) | E1 |
| UC08 Gestionar los dominios del repositorio | [Domain Management Process View](Architecture/Process%20Views/Domain%20Management.md) | E2 |
| UC02 Ejecutar la fase de inception | [Inception Execution Process View](Architecture/Process%20Views/Inception%20Execution.md) | E2 |
| UC01 Iniciar un proyecto UP | [Project Bootstrap Process View](Architecture/Process%20Views/Project%20Bootstrap.md) | E2 |
| UC04 Ejecutar una iteracion de construccion (slice) | [Construction Iteration Process View](Architecture/Process%20Views/Construction%20Iteration.md) | E3 |
| UC07 Recuperar el contexto de trabajo | [Context Recovery Process View](Architecture/Process%20Views/Context%20Recovery.md) | E3 |
| UC09 Resolver el paso actual | [Active Step Resolution Process View](Architecture/Process%20Views/Active%20Step%20Resolution.md) | E3 |
| UC12 Extender el flujo | [Flow Extension Process View](Architecture/Process%20Views/Flow%20Extension.md) | E4 |
| UC14 Verificar la paridad del metodo | [Method Parity Process View](Architecture/Process%20Views/Method%20Parity.md) | E4 |
| UC15 Instalar y actualizar el framework | [Installation and Update Process View](Architecture/Process%20Views/Installation%20and%20Update.md) | E4 |
| UC05 Ejecutar la transicion (slice) | [Transition Execution Process View](Architecture/Process%20Views/Transition%20Execution.md) | E5 |
| UC13 Portar el flujo a otro CLI | [CLI Porting Process View](Architecture/Process%20Views/CLI%20Porting.md) | E5 |
| UC16 Publicar una version del framework | [Version Publication Process View](Architecture/Process%20Views/Version%20Publication.md) | E5 |
| UC17 Consultar el estado del proceso | [Process Status Query Process View](Architecture/Process%20Views/Process%20Status%20Query.md) | E6 |
| UC18 Consultar la evidencia de aprobaciones | [Approval Evidence Query Process View](Architecture/Process%20Views/Approval%20Evidence%20Query.md) | E6 |
| E7-S1..S4 Early quality feedback, strict policy and host verification | [Early Quality Feedback Process View](Architecture/Process%20Views/Early%20Quality%20Feedback.md) | E7 |

**Key constraints / rules:** un gate invalido o fuera de orden no escribe y la aprobacion repetida es idempotente (I1-I5); validar separa errores de avisos y no muta estado (I18-I20); persistir exige ruta resoluble, deja el fallido en `approved` y reporta lote incompleto (I11, I12); un dominio no registrado o sin schema activo no se resuelve (I26, I27); seleccion ambigua o pin de sesion desconocido fallan sin fallback (I25); inception cierra solo con lote persistido y verificado (I28); bootstrap registra dominio, seed y estado inicial antes del primer paso (I29); resolucion del paso activo solo carga el contrato activo y es read-only (I6, I30); recovery es read-only, tolera indices derivados ausentes y falla sin leer memoria ajena si el dominio es ambiguo o el pin desconocido (I13, I14, I32-I35); construccion ejecuta su propio manifiesto y contratos con diseno delta por iteracion y gate de desplegabilidad (I56, AD-029); sin manifiesto responde `constructionNotAvailable` sin efectos; transicion sigue pendiente (I42, EP-005). En E4-E6 se mantienen las reglas de extension declarativa, paridad, instalacion, transicion, portabilidad CLI, publicacion, consultas read-only y upgrades slice->full. En E7, `runEarlyQualityCheck` y `requestLocalAnalysis` consultan el puente MCP/IDE read-only y nunca sustituyen el gate de servidor; bajo blocking todo hallazgo nuevo no allowlistado de BUG/VULNERABILITY/SECURITY_HOTSPOT/CODE_SMELL bloquea con independencia de severidad; allowlist exacta rule#component:line; `bridgeUnavailable` es skip/warning y nunca PASS (I49-I51, D29-D31, AD-026-AD-028).

**Decisions and rationale:** D02, D04, D05, D07, D08, D11, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D27, D29, D30, D31.

### 4.5 Physical View

**Main diagram(s):** sin diagrama de despliegue en E7 (Deployment View `not_started`); vision fisica textual.

**Key constraints:** ejecucion local-first; `.agents` como submodulo git fijado por revision (`MethodRevision`); dominio activo en `.agents/openspec/artifacts/elven-forge/`; pins de sesion en `.atl/sessions/`; SVGs exportados y versionados en `.agents/out/openspec/artifacts/elven-forge/` (82 SVGs en E7); `out/` del host conserva solo exports del dominio host; integracion externa local con SonarQube Community `http://localhost:9000`, SonarQube for IDE Connected Mode y SonarQube MCP Server oficial por stdio (JAR preferido en Windows; Docker alternativa), con `.env.sonar`, `.vscode` y `opencode.json` ignorados; soporta Windows y Linux con rutas con espacios y acentos; sin base de datos de producto; contencion de rutas aun no aplicada (EP-001); automatizacion de instalacion/actualizacion/publicacion pendiente (EP-010), descriptor CLI pendiente (EP-011), tooling de consultas read-only pendiente (EP-012) y hook post-edicion/descubrimiento de puerto IDE pendiente (EP-013).

**Decisions and rationale:** D01, D02, D10, D12, D15, D17, D21, D22, D24, D25, D26, D27, D29, D30, D31.

## 5. Style and Pattern Decisions

| Style / Pattern | Context fit | Quality impact | Selected / Rejected | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| Layered packages with inward dependencies | adapters -> orchestration -> execution -> method -> storage | Evita ciclos y estabiliza las capas internas | Selected | Refleja la estructura real del codigo y los diagramas de capa (D05, D10) |
| Adapter (gate token) | Alias legacy y subgates frente a token canonico (VP-004) | Conserva lo escrito por el usuario con una gramatica canonica | Selected | `ApprovalRegistry` adapta con la tabla de alias de `FlowManifest` (D04, I2) |
| Chain of Responsibility (domain resolution) | flag > `UP_DOMAIN` > pin de sesion > dominio activo unico | Precedencia predecible y fallo ruidoso | Selected | `DomainPaths` + `SessionPin` + config (D02, AD-009) |
| Strategy (schema location fallback) | Candidatos de esquema host/submodulo/seed | Lookup intercambiable y bajo acoplamiento | Selected | `SchemaCatalog` recorre candidatos; la paridad protege la semilla (D03, D06, D12) |
| State (artifact lifecycle) | not_started, in_progress, approved, persisted, refined | Transiciones explicitas que impiden perdida silenciosa | Selected | `PhaseDriver` y `ArtifactRecord` aplican las transiciones (D05, D07, I12, I16) |
| Declarative manifest-driven engines | Pasos, gates, checks y presupuestos como datos | Extension sin codigo y contexto acotado | Selected | `FlowManifest`, `SchemaCatalog`, `CheckEngine` (D06, D11) |
| State (iteration lifecycle and guarded closure) | Ciclo de vida de `Iteration` con cierre protegido por `verifyBatch` (I7, I8, I12, I28) | Evita cierres con lote incompleto | Selected | `PhaseDriver` + `StateDocument` + `ArtifactIndex` (D14, AD-012) |
| Auto-selected active domain | Varios dominios activos sin seleccion (I25) | Aparente comodidad, riesgo de escritura cruzada | Rejected | Se devuelve `activeDomainRequired` y se exige seleccion explicita (D13, AD-011) |
| Lazy state initialization on first step | Bootstrap de proyecto (I29) | Menos pasos en `startProject`, estado parcial | Rejected | El dominio y su estado se inicializan antes del primer paso (D15, AD-013) |
| Global transaction / rollback manager | Persistencia sobre ficheros git | Eliminaria lotes parciales a coste de portabilidad | Rejected | Persistencia idempotente por artefacto y reintento dirigido (D07, AD-004) |
| Hardcoded per-step validators | Flujo de 20 pasos y extension continua | Barato al inicio, bloquea la extensibilidad | Rejected | Checks declarativos (D11, AD-008) |
| Facade (read-only recovery context) | `PhaseDriver.recoverContext` sobre `DomainPaths`, `StateDocument`, `JournalIndex` y `ArtifactIndex` (UC07 S1/S4) | Unifica el acceso read-only a la memoria | Selected | Evita exponer los tres niveles de memoria al adaptador (D17, AD-015) |
| Virtual Proxy / lazy derived index | `JournalIndex.rebuild` y `ArtifactIndex` opcional (I35, VP-006) | Evita exigir indices derivados y los regenera bajo demanda | Selected (lazy behavior on existing index classes) | Sin clase Proxy nueva; el fallback vive en los indices (D17, AD-015) |
| Null Object / Special Case (noPendingStep) | `PhaseDriver.resolveCurrentStep` con `pending_steps` vacio (UC09 S3, I30) | Evita un paso nulo y hace explicito el final de lista | Selected | Resultado nombrado `noPendingStep(phase)` sin clase extra (D16, AD-014) |
| Fallback to another domain on unknown recovery pin | Pin desconocido en UC07 S3 (I25) | Podria ocultar errores de configuracion | Rejected | Falla con `unknownSessionBinding` sin leer memoria (D17, AD-015) |
| Invent placeholder construction steps and gates | UC04 con EP-005 abierto | Falsa sensacion de capacidad | Rejected | `constructionNotAvailable` y contratos TBD (D18, AD-016) |
| Strategy (parity scopes) | `ParityChecker.checkParity` con `compareSchemaMirror` y `compareFlowParity` (UC14) | Comparaciones read-only intercambiables bajo un mismo punto de entrada | Selected | Un solo resultado con hallazgos por ruta/tipo; formato separado de contenido (D20, AD-018) |
| Memento (revision pin) | `Installation` fija una `MethodRevision` fuera de los artefactos de dominio (UC15) | Permite verificar instalado vs declarado sin reescribir estado | Selected | El pin vive en `Installation`; mismatch explicito sin fallback (D21, AD-019) |
| Chain of Responsibility (extension validation) | `PhaseDriver.extendFlow` -> `FlowManifest.validateExtension`, `SchemaCatalog.templateFor`, `PhaseDriver.validateStepContract`, `ParityChecker.checkFlowParity` (UC12) | Detiene la extension en la primera comprobacion fallida sin estado parcial | Selected | Validate-then-apply; desalineacion y contrato incompleto rechazan (D19, AD-017) |
| Treat EOL/BOM differences as parity errors | Paridad de copia host/seed en distintos checkouts | Bloquearia checkouts validos por formato | Rejected | Solo avisan; los errores de contenido siguen bloqueando (D20, AD-018) |
| Allow map/manifest drift during flow extension | Extension con `FlowMap` y `FlowManifest` divergentes (I36) | Deriva silenciosa de la ruta | Rejected | `flowParityMismatch(findings)` sin estado parcial (D19, AD-017) |
| Rewrite domain artifacts on framework update | Actualizacion del submodulo en proyecto consumidor (I40) | Riesgo de perdida de historia del dominio | Rejected | Update preserva artefactos y reporta mismatch (D21, AD-019) |
| Adapter (CLI porting) | `AdapterSurface.portFlow` mapea comandos, skills y subagentes y `verifyAdapterContracts` compara contra el adaptador de referencia (UC13) | Evita que el flujo dependa de un CLI y detecta divergencias de contrato | Selected | `AdapterSurface` vive en adapters y depende hacia dentro de method.contracts/flows; no cambia contratos de paso (D23, AD-021) |
| Chain of Responsibility (publication gate) | `PhaseDriver.publishVersion` -> `ParityChecker.checkParity`, `PhaseDriver.verifyIterationClosed`, `PhaseDriver.tagRevision` (UC16) | Ordena comprobaciones y corta en el primer rechazo | Selected | Sin efectos laterales: no crea ni reescribe tag si paridad/iteracion fallan (D24, AD-022) |
| Special Case (transitionNotAvailable) | `PhaseDriver.startTransition` sin manifiesto ni contratos de transicion (UC05 S1) | Hace explicita la frontera de transicion sin pasos placeholder | Selected | Resultado nombrado `transitionNotAvailable(phase)`; UC05 S2 en TBD EP-005 (D22, AD-020) |
| Run transition with placeholder delivery steps | UC05 v1 sin manifiesto (EP-005) | Falsa sensacion de capacidad de transicion | Rejected | `transitionNotAvailable` y contratos TBD (D22, AD-020) |
| Change step contracts per CLI to pass porting checks | UC13 portabilidad CLI | Deriva de contratos por herramienta | Rejected | `contractDivergence` sin tocar `ContractDocument` (D23, AD-021) |
| Publish with non-green parity or rewrite existing tags | UC16 publicacion | Releases irreproducibles o consumidores rotos | Rejected | Gate de publicacion y tag inmutable (D24, AD-022) |
| Facade (read-only query surface) | `PhaseDriver.inspectProcessStatus`/`getApprovalEvidence` sobre `StateDocument`, `ArtifactIndex`, `ApprovalRegistry` y `JournalIndex` (UC17/UC18) | Superficie de consulta simple sin duplicar estado | Selected | Consultas derivadas read-only; VP-009 (D25, D26; AD-023, AD-024) |
| Query Object / Projection (ProcessStatus, ApprovalEvidence) | Resultados derivados en lectura desde estado, aprobaciones y journal (UC17/UC18) | Evita persistir vistas duplicadas o cache de auditoria | Selected | D25, D26; I47, I48 |
| Special Case (activeDomainRequired) | `PhaseDriver.listActiveDomains` sin dominio activo resuelto (UC17 S3) | Rechazo nombrado sin auto-seleccion | Selected | `activeDomainRequired(registeredDomains)` sin leer memoria ajena (D25; I25) |
| Store duplicate process status in state | UC17 estado del proceso | Deriva de estado/artefactos | Rejected | Se deriva en lectura (D25, I47) |
| Reconstruct approval history from memory | UC18 evidencia de aprobaciones | No consultable ni auditable | Rejected | `ApprovalEvidence` desde ApprovalRecord/JournalIndex (D26, I48) |
| Reopen or rewrite closed slice contracts during upgrades | UC10/UC03/UC01/UC04/UC15/UC05 | Invalidaria historia cerrada | Rejected | Reuse SSD/contratos; anadir DSD/UCR y conservar TBD (D27, AD-025) |
| Count upgraded slices twice in cumulative average | E6 ledger | Distorsion de calibracion | Rejected | `counts_for_average: false` para S3-S8 (D27) |
| Facade (read-only early quality feedback) | `QualityGateEngine.runEarlyQualityCheck`/`requestLocalAnalysis` sobre `CheckEngine`, `ContractDocument`, `FlowManifest`, `StateDocument`, `DomainPaths` (E7-S1/S2) | Unifica feedback local y politica sin exponer detalles del MCP/IDE | Selected | AD-026, AD-027; D29, D30; I49-I51 |
| Strategy / Policy (strict blocking policy) | `QualityGateEngine.evaluateQualityPolicy` con modos advisory/blocking y allowlist exacta (E7-S3) | Hace explicita la variacion de politica y el bloqueo uniforme de los cuatro tipos | Selected | D30; AD-027; I50 |
| Null Object / Result Object (bridgeUnavailable) | `QualityGateEngine.requestLocalAnalysis` sin binding/puerto IDE (E7-S2 S2) | Evita falso PASS y hace explicita la indisponibilidad | Selected | D29, D31; AD-026, AD-028; I51 |
| Parse VS Code Problems panel or custom diagnostics exporter | E7-S1/S2 feedback local | Duplica el puente oficial y depende de UI | Rejected | Official MCP analyze_file_list bridge (D29, AD-026) |
| Replace server quality gate with local analysis | E7-S1/S3/S4 | Pierde cobertura, duplicacion y gate autoritativo | Rejected | Local feedback separate from server gate (D31, AD-028, I51) |
| Rule-wide allowlist or block untouched legacy lines | E7-S3 policy | Oculta deuda nueva o bloquea deuda ajena | Rejected | Exact rule#component:line and changed-line scope (D30, AD-027, I49-I50) |
| MVC web UI | Elven-Forge no tiene UI | No aplica en E7 | Rejected | Metodo headless; el limite de presentacion es el adaptador (D10) |

## 6. MVC and Presentation Architecture

Elven-Forge es un metodo headless sin UI grafica: no hay capa View ni framework de presentacion. El limite de presentacion es `AdapterSurface` (adaptador de referencia OpenCode), que mapea comandos, skills y subagentes a la orquestacion y fija el pin de dominio de la sesion sin asumir reglas del dominio. En E2-E6 esa superficie expuso seleccion de dominio, bootstrap, recuperacion, extension/paridad/instalacion, portabilidad CLI, transicion/publicacion y consultas read-only sin anadir UI ni mover reglas de dominio. En E7 el feedback local de calidad se expone via `QualityGateEngine` y el puente MCP/IDE, y el gate final sigue en `quality_report.py`/servidor; no se anade UI. El Modelo son los registros de estado, journal, esquema, indices derivados, ledger, instalacion, publicacion, calidad y proyecciones derivadas; el Controller es `PhaseDriver`, `QualityGateEngine` y, para la superficie CLI, `AdapterSurface`. Los flujos concretos no se repiten aqui; ver Process Views en 4.4. Decisiones aplicables: D10, D13, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D27, D29, D30, D31 (AD-007, AD-011, AD-013, AD-014, AD-015, AD-016, AD-017, AD-018, AD-019, AD-020, AD-021, AD-022, AD-023, AD-024, AD-025, AD-026, AD-027, AD-028).

## 7. Package Principles and Dependency Governance

**Package principles:** alta cohesion por capa; bajo acoplamiento via manifiestos y registros; dependencias aciclicas; dependencias estables hacia dentro (storage es la capa interna); extension open-closed mediante manifiestos declarativos (D06, D11); Information Expert en `DomainPaths` para rutas/dominio y en `PhaseDriver` para el ciclo de vida de persistencia.

**Allowed dependency directions**

| From | Allowed to | Evidence |
| :--- | :--- | :--- |
| `elvenforge.adapters` | `elvenforge.orchestration` y `elvenforge.method` (`method.contracts` y `method.flows` en E5) | `elvenforge.adapters.packageDiagram` (revision E7) y diagrama raiz |
| `elvenforge.orchestration` | `execution` (incluido `execution.indexing` en E3 y `execution.parity` en E4), `method`, `storage` (incluido `storage.schema` en E4) | `elvenforge.orchestration.packageDiagram` (revision E7) y diagrama raiz |
| `elvenforge.execution` | `method`, `storage` (`storage.schema` y `storage.conventions`) | `elvenforge.execution.packageDiagram` (revision E7) |
| `elvenforge.method` | `storage` | `elvenforge.method.packageDiagram` |
| `elvenforge.storage` | ninguna capa externa (`conventions -> schema` interno) | `elvenforge.storage.packageDiagram` |

**Dependency gaps resolved through E7:** E2 declared `execution.gates`, `execution.validation` and `execution.indexing` dependencies on `storage.conventions`; E3 added `orchestration.phases -> execution.indexing`; E4 added `orchestration.phases -> execution.parity` and `orchestration.phases -> storage.schema`; E5 added `adapters -> method` and `adapters -> method.contracts/method.flows`; E6/E7 add no package or edge (21 packages, 48 edges); `QualityGateEngine` lives in existing `execution.validation` and reuses existing inward dependencies. All edges point inward and preserve acyclicity.

**Forbidden dependencies:** cualquier arista contra la direccion hacia dentro o que forme ciclo: `storage ->` otra capa, `method -> execution/orchestration/adapters`, `execution -> orchestration/adapters`, `orchestration -> adapters`, `adapters -> execution/storage` (solo orchestration y method estan permitidos), y cualquier import entre subsistemas hermanos no listado arriba.

**Cycle breaking strategy:** mover el registro de datos compartido a la capa interna (`storage.conventions`), pasar referencias a manifiestos/DTO en lugar de callbacks, referenciar ids `D##`/`AD-##` en documentacion y verificar el cruce clases/DSD con `design-consistency.ps1`.

## 8. Quality Attributes and Scenarios

| Attribute | Source | Stimulus | Environment | Artifact | Response | Response measure |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Reliability (state integrity) | Drv-01, R-01, AD-003, D04 | El mismo token de gate se envia dos veces o llega fuera de orden | Paso de elaboracion normal con estado valido | ApprovalRegistry; Gate Approval | Repetido devuelve `alreadyApproved` con una sola Approval; fuera de orden se rechaza sin escribir | 0 aprobaciones duplicadas para la misma fase y paso |
| Security (deterministic path resolution) | Drv-02, Sec-01, AD-002, D03 | Un Artifact aprobado tiene un placeholder sin valor y se persiste sin `--file` | Dominio con esquema activo | DomainPaths; Artifact Persistence | Falla con placeholder irresoluble antes de escribir; se exige `explicitFile` | 0 rutas inventadas |
| Reliability (persistence without loss) | Drv-03, R-02, AD-004, D07 | Falla la escritura de un Artifact de un lote | Lote multi-artefacto sobre sistema de ficheros local | PhaseDriver; ArtifactIndex; Artifact Persistence | El fallido queda `approved`; se reporta `incompleteBatch` y `pendingArtifacts`; el reintento escribe solo pendientes | 0 Artifacts marcados `persisted` sin fichero |
| Functionality (evidence and auditability) | Drv-04, F-01, AD-005, AD-010, D08, D09 | Consultar una aprobacion y auditar un paso persistido | Modo batch de inception o paso de elaboracion | StateDocument; JournalRecord; Design Decisions | La aprobacion expone fase, paso, token canonico, fecha y hashes si existen; el paso persistido tiene JournalEntry | 100% de pasos aprobados con entrada de journal |
| Supportability (seed parity) | Drv-05, S-01, AD-006, D12 | Cualquier diferencia de contenido entre semilla y host del esquema | Cambio que toca esquema o plantillas | check_parity.py check_schema_mirror | Diferencia de contenido falla la paridad; EOL/BOM solo avisa | 0 diferencias de contenido |
| Supportability (portability) | Drv-06, S-03, S-04, AD-007, D10 | Checkout en Windows o Linux con Python 3 sin instalacion | Clon limpio con submodulo | scripts/*; AdapterSurface | Todos los scripts corren solo con stdlib; un CLI nuevo anade adaptador | 0 dependencias runtime de terceros |
| Performance (context and validation cost) | Drv-07, P-01, P-02, AD-008, D06, D11 | El orquestador carga el paso actual o el validador corre sobre un dominio de 44 artefactos | Paso de elaboracion | PhaseDriver; validate_step.py; CheckEngine | Se carga solo el contrato actual y se evaluan los checks declarados | 1 contrato por paso; validacion < 2 s |
| Usability (session isolation) | Drv-08, R-04, U-03, AD-009, D02 | Dos sesiones con dominios activos distintos corren sin `--domain` | Dos sesiones concurrentes con varios dominios activos | session_domain.py; DomainPaths; Gate Approval / Artifact Persistence | Cada sesion resuelve su dominio; un pin desconocido falla sin fallback | 0 escrituras cruzadas entre dominios |
| Supportability (extensibility) | Drv-09, S-02, AD-008, D06, D11 | Anadir un paso, skill o rubrica | Cambio de manifiesto o plantilla | flows/*.json; steps/; rubrics/; check_parity | El cambio se limita a contratos y manifiestos; la paridad confirma alineacion | 0 cambios de codigo requeridos por paso nuevo |
| Usability (explicit domain selection) | Drv-10, U-04, U-03, AD-011, D13 | Varios dominios activos sin seleccion o pin de sesion desconocido | Repositorio con varios dominios registrados | DomainPaths/SessionPin; Domain Management | Devuelve `activeDomainRequired` o `unknownSessionBinding` sin fallback | 0 escrituras cruzadas entre dominios |
| Reliability (inception batch closure) | Drv-11, R-05, F-04, AD-012, D14 | Un lote de inception tiene un artefacto que falla al persistir | Cierre de iteracion inception | PhaseDriver; ArtifactIndex; Inception Execution | El fallido queda `approved`; `verifyBatch` devuelve `pendingArtifacts`; `closeInception` queda bloqueado | 0 iteraciones inception cerradas con artefacto aprobado sin persistir |
| Functionality (deterministic project bootstrap) | Drv-12, F-05, R-06, AD-013, D15 | `startProject` sobre dominio duplicado o stack no detectado | Alta de un proyecto nuevo | PhaseDriver; DomainPaths; Project Bootstrap | Rechazo con `domainAlreadyRegistered` o `stackUndetected` sin cambios en router, seed ni estado | 0 proyectos iniciados con estado parcial o entrada duplicada |
| Functionality (active-step resolution) | Drv-13, F-06, AD-014, D16 | Estado con `current_step` pendiente, no pendiente o `pending_steps` vacio | Resolucion del paso actual en cualquier fase | PhaseDriver; StateDocument; FlowManifest; StepContractDocument | Devuelve `current_step`, el primer pendiente o `noPendingStep`; solo carga el contrato activo | 100% de resoluciones segun I30; 1 contrato cargado por paso activo |
| Reliability (read-only context recovery) | Drv-14, R-03, I32-I35, AD-015, D17 | Compactacion o nueva sesion; indice de journal ausente; dominio ambiguo o pin desconocido | Recuperacion con uno o varios dominios activos | PhaseDriver.recoverContext; DomainPaths; StateDocument; JournalIndex; ArtifactIndex | Devuelve `workContext` read-only; reconstruye/lee indice ausente; falla sin leer memoria ajena | 0 mutaciones de memoria; 0 fallos por indice derivado ausente |
| Functionality (construction flow and deployability gate) | Drv-15, F-07, I56, AD-029 | Iteracion `C#` de construccion sobre arquitectura base | Inicio de iteracion con manifiesto y contratos declarados | PhaseDriver; FlowManifest; Construction Iteration | Diseña y verifica un UC fully dressed (`S1`) como delta master-only mas una tarea `D1` de despliegue/entorno; la verificacion exige Deployability `DONE` o `DEFERRED` aprobado; sin manifiesto devuelve `constructionNotAvailable(phase)` sin efectos | 0 pasos de construccion ofrecidos sin manifiesto/contratos; 0 iteraciones READY con tareas D MISSING |
| Supportability (declarative flow extension) | Drv-16, S-08, I36, I37, AD-017, D19 | Anadir un paso, skill o rubrica con contrato, FlowMap y FlowManifest/Gates desalineados o con artifact id desconocido | Extension del flujo activo | PhaseDriver; FlowManifest; FlowMap; SchemaCatalog; ParityChecker | Acepta la extension con paridad verde o rechaza con `flowParityMismatch`/`invalidStepContract` sin estado parcial | 0 extensiones con ids/gates desalineados o artifact ids desconocidos; 0 cambios de codigo por extension |
| Reliability (method parity) | Drv-17, R-08, I38, I39, VP-007, AD-018, D20 | La copia host y la semilla difieren por ausencia/contenido o solo por EOL/BOM; flujo desalineado | Cambio de metodo o checkout con distinto formato | ParityChecker; DomainPaths; FlowManifest; FlowMap; SchemaCatalog | Ausencia/contenido devuelve `parityFailed(errors)` con ruta y tipo; solo formato devuelve `parityPassedWithWarnings`; nada se escribe | 0 diferencias de contenido reportadas como aviso; 0 avisos de formato bloqueando paridad |
| Functionality (revision-pinned installation and update) | Drv-18, F-08, I40, I41, AD-019, D21 | Instalacion en una MethodRevision, actualizacion a otra revision o verificacion con instalado y declarado distintos | Proyecto consumidor con submodulo del metodo | Installation; DomainPaths; SchemaCatalog | Install/update fijan la revision sin reescribir artefactos; verify devuelve `installationConsistent` o `installationMismatch` explicito | 0 artefactos reescritos en install/update; 0 mismatches de revision silenciados |
| Functionality (transition capability boundary) | Drv-19, F-09, I42, I43, AD-020, D22 | `startTransition` sin manifiesto ni contratos de transicion; flujo planificado TBD | Intento de transicion en v1 | PhaseDriver; StateDocument; JournalRecord; Transition Execution | Devuelve `transitionNotAvailable(phase)` sin crear DeliveryStep, Approval, DeliveryRecord ni JournalEntry; cada DeliveryStep exige aprobacion y evidencia | 0 pasos de transicion ofrecidos o aprobados sin manifiesto/contratos; 0 entregas registradas sin evidencia |
| Supportability (CLI porting conformance) | Drv-20, S-05, I23, I24, I44, AD-021, D23 | `portFlow` sobre CLI con superficie incompleta o contrato divergente | Portabilidad a otro CLI | AdapterSurface; ContractDocument; FlowManifest; FlowMap | Rechaza con `adapterSurfaceIncomplete` o `contractDivergence` sin registrar adaptador ni cambiar contratos; conforme devuelve `flowPorted` | 0 cambios de contrato por CLI; 0 adaptadores portados con divergencia |
| Reliability (publication gate) | Drv-21, R-06, I8, I39, I45, I46, VP-008, AD-022, D24 | `publishVersion` con paridad no verde, iteracion abierta/sin historial o tag existente | Publicacion de revision | PhaseDriver; ParityChecker; LedgerDocument; Installation | Rechaza con `publicationBlockedByParity`/`Iteration` o `publicationTagExists` sin crear ni reescribir tag ni artefactos; conforme devuelve `versionPublished` | 0 publicaciones con paridad no verde o iteracion abierta; 0 tags reescritos |
| Functionality (read-only process status query) | Drv-22, F-10, I25, I30, I47, AD-023, D25 | `inspectProcessStatus` con dominio resuelto, varios dominios o dominio ambiguo | Consulta de estado del proceso | PhaseDriver; DomainPaths; StateDocument; ArtifactIndex; Process Status Query | Devuelve `processStatus(...)` o `activeDomainRequired(registeredDomains)` sin mutar estado, journal, artefactos ni seleccion | 0 mutaciones; 0 lecturas de estado de dominios no activos |
| Reliability (consultable approval evidence) | Drv-23, R-07, I5, I14, I35, I48, AD-024, D26 | `getApprovalEvidence` con aprobaciones, sin aprobaciones o con JournalIndex ausente | Consulta de evidencia de aprobaciones | PhaseDriver; StateDocument; ApprovalRegistry; JournalIndex; Approval Evidence Query | Devuelve `approvalEvidence(approvals, journalEntries)` desde registros; indice ausente se reconstruye/lee; sin aprobaciones devuelve lista vacia | 100% aprobaciones con phase/step/token/fecha; 0 reconstrucciones de memoria o mutaciones |
| Supportability (slice-to-full upgrade) | Drv-24, S-06, I8, I42, I43, AD-025, D27 | Elevar 6 slices existentes a full sobre SSD/contratos E1-E5 | Documentacion full de UC10/UC03/UC01/UC04/UC15/UC05 | PhaseDriver; CheckEngine; ApprovalRegistry; Installation; LedgerDocument | Anade DSD/UCR y trazabilidad preservando SSD, contratos y TBD EP-005; 18/18 UCs full | 0 ids/postcondiciones de contrato cambiados o TBD eliminados; 18/18 UCs con UCR |

| Functionality (early quality feedback loop) | Drv-25, F-11, I49, I51, AD-026, D29 | `runEarlyQualityCheck(changedPaths)` sobre ficheros cambiados con MCP/IDE read-only; hallazgo bloqueante repite; `bridgeUnavailable` es skip/warning | Flujo 14B/14C | QualityGateEngine; AdapterSurface; Early Quality Feedback | Devuelve `earlyQualityFindings(findings)` o block loop; nunca PASS si el puente no esta disponible | 0 hallazgos nuevos bloqueantes avanzan; 0 puentes caidos registrados como PASS |
| Reliability (strict new-code blocking policy) | Drv-26, R-08, I49, I50, AD-027, D30 | Hallazgo nuevo de BUG/VULNERABILITY/SECURITY_HOTSPOT/CODE_SMELL en cualquier severidad | Gate temprano y final | QualityGateEngine; quality_report.py; test_gates.py | Devuelve `qualityVerdict(blockedFindings, verdict=BLOCK)` salvo allowlist exacta; legacy en lineas no tocadas no bloquea | 0 hallazgos nuevos no allowlistados pasan; 0 lineas legacy no tocadas bloquean |
| Supportability (local MCP bridge + authoritative server gate) | Drv-27, S-07, I51, AD-028, D31 | Puente MCP/IDE local, config del host y gate de servidor | Iteracion local y host | QualityGateEngine; SonarQube MCP Server; SonarQube for IDE; host config | Analisis local read-only separado del gate de servidor; config/token fuera de git; verificacion del host explicita | 0 tokens versionados; 0 analisis locales sustituyendo el gate final |


## 9. Risks, Trade-offs, and Technical Debt

- **EP-001 path containment no aplicada (riesgo abierto):** la ruta resuelta no se verifica bajo `artifacts_root` antes de escribir; mitigacion: AD-002 prohibe inventar rutas; diferido a E8+.
- **EP-002 placeholders por instancia (deuda):** `--file` explicito hasta ampliar la gramatica de placeholders; diferido a E8+.
- **EP-003 estado sin validacion estructural (riesgo):** claves duplicadas se leen last-one-wins; el parser lee solo campos conocidos; diferido a E8+.
- **EP-004 hashes agregados de lote (trade-off/deuda):** la aprobacion batch mantiene `draft_hash: null`; evidencia journal y hashes cuando existen (AD-010, D09); diferido a E8+.
- **EP-005 manifiestos de transicion (deuda):** construccion implementada en C1 (AD-029, I56); transicion sigue ausente y UC05 conserva TBD EP-005 y la frontera `transitionNotAvailable`. Los textos TBD historicos de UC04 se mantienen en sus artefactos previos de analisis/diseno; el flujo vigente esta en `flows/construction.*` y `steps/construction/`.
- **EP-006 atomicidad estricta de lote (trade-off):** sin rollback; persistencia idempotente con reporte de lote incompleto y reintento dirigido (D07, D14).
- **EP-007 validacion estructural del router (riesgo abierto):** entradas duplicadas o config malformada no se validan estructuralmente; mitigacion parcial: entrada unica y schema activo obligatorios en el alta (D13, I26, I27); diferido a E8+.
- **EP-008 perfiles de deteccion de stack (deuda):** la deteccion cubre perfiles conocidos; un stack no detectado rechaza sin escrituras parciales (D15); ampliar perfiles en E8+.
- **EP-009 helper ejecutable de recuperacion/resolucion (deuda):** recovery y resolucion del paso activo son procedimiento del orquestador; diferido a E8+ step 7 (AD-015).
- **EP-010 scaffolding de extension, instalacion/actualizacion y release/tag (deuda):** sin comando de install/update/release ni gobernanza de versiones; mitigacion: procedimiento documentado, `check_parity.py`, `Installation` y tag inmutable; diferido a E8+ step 7.
- **EP-011 descriptor de puertos CLI y checker de conformidad (deuda):** mapeo manual en `AdapterSurface`; mitigacion: modelo y proceso documentados (D23, I23, I44); diferido a E8+ step 7.
- **EP-012 tooling ejecutable de consulta/reporte de estado y evidencia (deuda):** `inspectProcessStatus` y `getApprovalEvidence` son procedimiento del orquestador; sin script/CLI; diferido a E8+ step 7.
- **EP-013 hook post-edicion y descubrimiento automatico del puerto IDE (deuda):** el contrato exige invocar `analyze_file_list` en cada microciclo y el puerto se refresca manualmente; un puente caido es skip/warning, nunca PASS; diferido a E8+ step 7.
- **Cobertura completa 18/18 UCs full (sin UCs diferidos):** todos los UCs tienen UCR; UC04/UC05 conservan 14 textos TBD EP-005; E7 es soporte/tooling y no modifica cobertura ni media; el cierre de fase (paso 19) queda sujeto a decision explicita del navegador.
- **Glossary ausente (deuda):** los UCR apoyan terminos en Domain Model/Semantics; crear Glossary on demand (paso 0).
- **Pasos 8, 9A y 9B sin checks declarados (deuda de proceso):** validacion manual y `design-consistency.ps1`; declarar checks en una revision posterior.
- **Metrics baseline ausente (open issue):** la auditoria de flujo del paso 18 debe fijar la linea base (E8+ step 18).
- **Deployment View no iniciada (alcance):** la vista fisica es solo textual en E7.
- **Primer baseline de calidad no es PASS y politica estricta incrementa triage:** se mantiene el baseline como deuda registrada y la allowlist exacta con evidencia; no se debilita la politica para pasar el gate.
- **Conectividad Docker/localhost y puerto IDE cambiante:** JAR oficial con Java 21 como opcion preferida en Windows; `bridgeUnavailable` registrado y gate de servidor obligatorio.

## 10. Validation and Evolution Plan

- Validacion del paso 13 con `validate_step --phase elaboration --step 13`: headings/patrones/links del SW Architecture Document; headings/columnas/registro/enlaces de Design Decisions (D01-D31); perfiles de carpeta de Process Views (19 ficheros, 1 PlantUML por flujo) y Architecture Delta (E1-E7, titulo, secciones, sin PlantUML).
- Vista logica validada con `design-consistency.ps1` (0 errores, 0 avisos, dcds=26, dsds=65, source=no); `export-plantuml-svg.ps1` exporto 82/82 SVG con 0 fallos en `.agents/out/openspec/artifacts/elven-forge/`; los 4 UCR E7 resuelven 21/21 postcondiciones con SVG embebidos y `validate_step --step 10` OK; `test_gates.py` y `check_parity.py` verifican la implementacion de framework/host.
- Evolucion: cobertura 18/18 UCs full; el paso 19 (cierre de fase) queda sujeto a decision explicita del navegador; abordar EP-001..EP-013; activar Code Quality `on` en la siguiente iteracion de implementacion del host; crear Glossary bajo demanda; declarar checks para pasos 8/9A/9B; producir Deployment View y baseline de metricas en fases posteriores.
- La evidencia por iteracion vive solo en `Deltas/E1 Architecture Delta.md` a `Deltas/E7 Architecture Delta.md`; este documento es estado actual y nunca anade secciones `E##`.

## 11. Traceability Matrix (Use Cases / Quality Attributes -> Views -> Decisions)

| Driver / Scenario | View | Decision | Artifact |
| :--- | :--- | :--- | :--- |
| S1 UC11 Persistir los artefactos aprobados | Use Case, Logical, Process | D01, D03, D05, D07, D08 | [UCR UC11](Use%20Case%20Realization/UCR%20UC11%20Persistir%20los%20artefactos%20aprobados.md), DSD UC11, [Artifact Persistence](Architecture/Process%20Views/Artifact%20Persistence.md) |
| S2 UC06 Aprobar un paso del flujo | Use Case, Logical, Process | D02, D04, D05 | [UCR UC06](Use%20Case%20Realization/UCR%20UC06%20Aprobar%20un%20paso%20del%20flujo.md), DSD UC06, [Gate Approval](Architecture/Process%20Views/Gate%20Approval.md) |
| S3 UC10 Validar un artefacto | Use Case, Logical, Process | D03, D06, D11 | [SSD UC10](../02%20Requirements/SSDs/SSD%20UC10%20Validar%20un%20artefacto.md), [Artifact Validation](Architecture/Process%20Views/Artifact%20Validation.md) |
| S4 UC03 Ejecutar una iteracion de elaboracion | Use Case, Logical, Process | D05, D06, D08 | [SSD UC03](../02%20Requirements/SSDs/SSD%20UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md), [Iteration Execution](Architecture/Process%20Views/Iteration%20Execution.md) |
| Drv-01 state integrity | Process, Logical | D04 | [Design Decisions](Architecture/Design%20Decisions.md), [Gate Approval](Architecture/Process%20Views/Gate%20Approval.md) |
| Drv-02 deterministic path resolution | Logical, Process | D01, D03 | [package diagram](Logical%20View/elvenforge.packageDiagram.plantuml), [Artifact Persistence](Architecture/Process%20Views/Artifact%20Persistence.md) |
| Drv-03 persistence without loss | Process, Physical | D07 | [Artifact Persistence](Architecture/Process%20Views/Artifact%20Persistence.md), EP-006 |
| Drv-04 evidence and auditability | Process, Physical | D08, D09 | [Gate Approval](Architecture/Process%20Views/Gate%20Approval.md), journal |
| Drv-05 seed parity | Development | D12 | check_parity.py check_schema_mirror |
| Drv-06 portability | Development, Physical | D10 | adapters, scripts |
| Drv-07 context economy | Logical, Process | D06, D11 | step checks, [Artifact Validation](Architecture/Process%20Views/Artifact%20Validation.md) |
| Drv-08 session isolation | Process, Physical | D02 | session pin, DomainPaths |
| Drv-09 extensibility | Logical, Development | D06, D11, D12 | manifiestos y checks |
| S1 UC08 Gestionar los dominios del repositorio | Use Case, Logical, Process | D03, D13 | [UCR UC08](Use%20Case%20Realization/UCR%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md), DSD UC08, [Domain Management](Architecture/Process%20Views/Domain%20Management.md) |
| S2 UC02 Ejecutar la fase de inception | Use Case, Logical, Process | D05, D07, D14 | [UCR UC02](Use%20Case%20Realization/UCR%20UC02%20Ejecutar%20la%20fase%20de%20inception.md), DSD UC02, [Inception Execution](Architecture/Process%20Views/Inception%20Execution.md) |
| S3 UC01 Iniciar un proyecto UP | Use Case, Logical, Process | D01, D13, D15 | [SSD UC01](../02%20Requirements/SSDs/SSD%20UC01%20Iniciar%20un%20proyecto%20UP.md), [Project Bootstrap](Architecture/Process%20Views/Project%20Bootstrap.md) |
| Drv-10 explicit domain selection | Process, Logical | D13 | [Domain Management](Architecture/Process%20Views/Domain%20Management.md), I25-I27 |
| Drv-11 inception batch closure | Process, Logical | D14 | [Inception Execution](Architecture/Process%20Views/Inception%20Execution.md), EP-006 |
| Drv-12 deterministic bootstrap | Process, Logical | D15 | [Project Bootstrap](Architecture/Process%20Views/Project%20Bootstrap.md), EP-008 |
| S1 UC04 Ejecutar una iteración de construcción (slice) | Use Case, Logical, Process | D05, D06, D18 | [SSD UC04](../02%20Requirements/SSDs/SSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md), [Operation Contracts UC04](../02%20Requirements/Operation%20Contracts/UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n%20-%20Operation%20Contracts.md), [Construction Iteration](Architecture/Process%20Views/Construction%20Iteration.md) |
| S2 UC07 Recuperar el contexto de trabajo | Use Case, Logical, Process | D17 | [UCR UC07](Use%20Case%20Realization/UCR%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md), DSD UC07 S1-S4, [Context Recovery](Architecture/Process%20Views/Context%20Recovery.md) |
| S3 UC09 Resolver el paso actual | Use Case, Logical, Process | D16 | [UCR UC09](Use%20Case%20Realization/UCR%20UC09%20Resolver%20el%20paso%20actual.md), DSD UC09 S1-S3, [Active Step Resolution](Architecture/Process%20Views/Active%20Step%20Resolution.md) |
| Drv-13 active-step resolution | Process, Logical | D16 | [Active Step Resolution](Architecture/Process%20Views/Active%20Step%20Resolution.md), I6, I30 |
| Drv-14 read-only context recovery | Process, Logical | D17 | [Context Recovery](Architecture/Process%20Views/Context%20Recovery.md), I32-I35, VP-006, EP-009 |
| Drv-15 construction flow and deployability gate | Process, Logical | D18, AD-029 | [Construction Iteration](Architecture/Process%20Views/Construction%20Iteration.md), I56, `flows/construction.flow.yaml` |
| E3 postconditions | Logical, Use Case | D16, D17, D18 | [E3 Transition Map](Logical%20View/03%20E3%20domain-to-design-transition.md) (33/33: 26 Assigned + 7 TBD), UCR UC07/UC09 (21/21) |
| S1 UC12 Extender el flujo | Use Case, Logical, Process | D19 | [UCR UC12](Use%20Case%20Realization/UCR%20UC12%20Extender%20el%20flujo.md), DSD UC12 S1-S4, [Flow Extension](Architecture/Process%20Views/Flow%20Extension.md) |
| S2 UC14 Verificar la paridad del método | Use Case, Logical, Process | D20 | [UCR UC14](Use%20Case%20Realization/UCR%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md), DSD UC14 S1-S3, [Method Parity](Architecture/Process%20Views/Method%20Parity.md) |
| S3 UC15 Instalar y actualizar el framework (slice) | Use Case, Logical, Process | D21 | [SSD UC15](../02%20Requirements/SSDs/SSD%20UC15%20Instalar%20y%20actualizar%20el%20framework.md), [Operation Contracts UC15](../02%20Requirements/Operation%20Contracts/UC15%20Instalar%20y%20actualizar%20el%20framework%20-%20Operation%20Contracts.md), [Installation and Update](Architecture/Process%20Views/Installation%20and%20Update.md) |
| Drv-16 declarative flow extension | Process, Logical | D19 | [Flow Extension](Architecture/Process%20Views/Flow%20Extension.md), I36-I37, EP-010 |
| Drv-17 method parity | Process, Logical | D20 | [Method Parity](Architecture/Process%20Views/Method%20Parity.md), I38-I39, VP-007 |
| Drv-18 revision-pinned install/update | Process, Logical, Physical | D21 | [Installation and Update](Architecture/Process%20Views/Installation%20and%20Update.md), I40-I41, EP-010 |
| E4 postconditions | Logical, Use Case | D19, D20, D21 | [E4 Transition Map](Logical%20View/04%20E4%20domain-to-design-transition.md) (32/32 Assigned), UCR UC12/UC14 (22/22) |
| S1 UC05 Ejecutar la transición (slice) | Use Case, Logical, Process | D22 | [SSD UC05](../02%20Requirements/SSDs/SSD%20UC05%20Ejecutar%20la%20transici%C3%B3n.md), [Operation Contracts UC05](../02%20Requirements/Operation%20Contracts/UC05%20Ejecutar%20la%20transici%C3%B3n%20-%20Operation%20Contracts.md), [Transition Execution](Architecture/Process%20Views/Transition%20Execution.md) |
| S2 UC13 Portar el flujo a otro CLI | Use Case, Logical, Process | D23 | [UCR UC13](Use%20Case%20Realization/UCR%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md), DSD UC13 S1-S3, [CLI Porting](Architecture/Process%20Views/CLI%20Porting.md) |
| S3 UC16 Publicar una versión del framework | Use Case, Logical, Process | D24 | [UCR UC16](Use%20Case%20Realization/UCR%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md), DSD UC16 S1-S4, [Version Publication](Architecture/Process%20Views/Version%20Publication.md) |
| Drv-19 transition capability boundary | Process, Logical | D22 | [Transition Execution](Architecture/Process%20Views/Transition%20Execution.md), I42-I43, EP-005 |
| Drv-20 CLI porting conformance | Process, Logical | D23 | [CLI Porting](Architecture/Process%20Views/CLI%20Porting.md), I23, I44, EP-011 |
| Drv-21 publication gate | Process, Logical, Physical | D24 | [Version Publication](Architecture/Process%20Views/Version%20Publication.md), I8, I45-I46, VP-008, EP-010 |
| E5 postconditions | Logical, Use Case | D22, D23, D24 | [E5 Transition Map](Logical%20View/05%20E5%20domain-to-design-transition.md) (33/33 Assigned), UCR UC13/UC16 (21/21) |
| S1 UC17 Consultar el estado del proceso | Use Case, Logical, Process | D25 | [UCR UC17](Use%20Case%20Realization/UCR%20UC17%20Consultar%20el%20estado%20del%20proceso.md), DSD UC17 S1-S3, [Process Status Query](Architecture/Process%20Views/Process%20Status%20Query.md) |
| S2 UC18 Consultar la evidencia de aprobaciones | Use Case, Logical, Process | D26 | [UCR UC18](Use%20Case%20Realization/UCR%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md), DSD UC18 S1-S3, [Approval Evidence Query](Architecture/Process%20Views/Approval%20Evidence%20Query.md) |
| S3-S8 Upgrades slice -> full (UC10, UC03, UC01, UC04, UC15, UC05) | Use Case, Logical, Process | D27 | 6 UCR y 14 DSD de upgrades, [E6 Transition Map](Logical%20View/06%20E6%20domain-to-design-transition.md) |
| Drv-22 read-only process status query | Process, Logical | D25 | [Process Status Query](Architecture/Process%20Views/Process%20Status%20Query.md), I25, I30, I47, AD-023, VP-009, EP-012 |
| Drv-23 consultable approval evidence | Process, Logical | D26 | [Approval Evidence Query](Architecture/Process%20Views/Approval%20Evidence%20Query.md), I5, I14, I35, I48, AD-024, VP-009, EP-012 |
| Drv-24 slice-to-full upgrade preserving contracts | Use Case, Logical | D27 | 6 upgraded UCRs, 14 DSDs, I8, I42, I43, AD-025, EP-005 |
| E6 postconditions | Logical, Use Case | D25, D26, D27 | [E6 Transition Map](Logical%20View/06%20E6%20domain-to-design-transition.md) (78/78 Assigned), E6 UCRs (78/78) |

| E7-S1 Early quality feedback loop | Use Case, Logical, Process | D29, D30 | [SSD E7-S1](../02%20Requirements/SSDs/SSD%20E7-S1%20Flujo%20de%20feedback%20temprano%20de%20calidad.md), [UCR E7-S1](Use%20Case%20Realization/UCR%20E7-S1%20Flujo%20de%20feedback%20temprano%20de%20calidad.md), [Early Quality Feedback](Architecture/Process%20Views/Early%20Quality%20Feedback.md) |
| E7-S2 MCP + IDE bridge | Use Case, Logical, Process | D29, D31 | [SSD E7-S2](../02%20Requirements/SSDs/SSD%20E7-S2%20Puente%20MCP%20Connected%20Mode.md), [UCR E7-S2](Use%20Case%20Realization/UCR%20E7-S2%20Puente%20MCP%20Connected%20Mode.md), [Early Quality Feedback](Architecture/Process%20Views/Early%20Quality%20Feedback.md) |
| E7-S3 Strict quality policy | Use Case, Logical, Process | D30 | [SSD E7-S3](../02%20Requirements/SSDs/SSD%20E7-S3%20Politica%20estricta%20de%20calidad.md), [UCR E7-S3](Use%20Case%20Realization/UCR%20E7-S3%20Politica%20estricta%20de%20calidad.md), quality_report/test_gates |
| E7-S4 Host verification | Use Case, Logical, Process | D31 | [SSD E7-S4](../02%20Requirements/SSDs/SSD%20E7-S4%20Verificacion%20del%20host.md), [UCR E7-S4](Use%20Case%20Realization/UCR%20E7-S4%20Verificacion%20del%20host.md), host smoke evidence |
| Drv-25..Drv-27 early feedback, strict policy and local bridge | Process, Logical | D29, D30, D31 | [Early Quality Feedback](Architecture/Process%20Views/Early%20Quality%20Feedback.md), I49-I51, VP-010, EP-013 |
| E7 postconditions | Logical, Use Case | D29, D30, D31 | [E7 Transition Map](Logical%20View/07%20E7%20domain-to-design-transition.md) (21/21 Assigned), E7 UCRs (21/21) |


## Validation Checklist

- [x] The 4+1 views describe the current state of E7
- [x] Decisions live only in `Design Decisions.md`
- [x] Process flows live only in `Process Views/`
- [x] Per-iteration evidence lives only in `Deltas/E1 Architecture Delta.md`, `Deltas/E2 Architecture Delta.md`, `Deltas/E3 Architecture Delta.md`, `Deltas/E4 Architecture Delta.md`, `Deltas/E5 Architecture Delta.md`, `Deltas/E6 Architecture Delta.md` and `Deltas/E7 Architecture Delta.md`
- [x] Sources are a compact table, not a per-iteration link dump
- [x] No section is appended per iteration
- [x] Every open decision or gap is recorded as risk/technical debt
