# SW Architecture Document - Elaboration E5

> Documentacion 4+1 del estado actual de Elven-Forge. Las decisiones viven en `Design Decisions.md`, los flujos en `Process Views/` y la evidencia por iteracion en `Deltas/`. Este documento nunca acumula secciones por iteracion.

- [Design Decisions](Architecture/Design%20Decisions.md)
- [Process Views](Architecture/Process%20Views)
- [Architecture Deltas](Architecture/Deltas)
- [E1 Architecture Delta](Architecture/Deltas/E1%20Architecture%20Delta.md)
- [E2 Architecture Delta](Architecture/Deltas/E2%20Architecture%20Delta.md)
- [E3 Architecture Delta](Architecture/Deltas/E3%20Architecture%20Delta.md)
- [E4 Architecture Delta](Architecture/Deltas/E4%20Architecture%20Delta.md)
- [E5 Architecture Delta](Architecture/Deltas/E5%20Architecture%20Delta.md)
- [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)
- [Architectural Decisions](../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md)

## Sources

| Source | What it provides | Iteration |
| :--- | :--- | :--- |
| [Vision and Business Case](../02%20Requirements/vision.md) | Alcance del producto, stakeholders y criterios de exito | I1 |
| [Use Case Model](../02%20Requirements/Use%20Case%20Model.md) | 18 casos de uso y seleccion del ranking | I1, E1, E2, E3, E4, E5 |
| [Supplementary Specification](../02%20Requirements/supplementary-specification.md) | Factores FURPS+, escenarios de calidad y open issues | I1, refinado E1, E2, E3, E4 y E5 |
| [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md) | Drivers Drv-01..Drv-21, prioridades, riesgos over/under-engineering | E1, E2, E3, E4, E5 |
| [Architectural Decisions](../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md) | AD-001..AD-022, VP-001..VP-008, EP-001..EP-011 | E1, E2, E3, E4, E5 |
| [Architectural Analysis History](../02%20Requirements/Architectural%20Analysis/History) | Bloques FURPS+ por iteracion (E1, E2, E3, E4, E5) | E1, E2, E3, E4, E5 |
| [Technical memos](../02%20Requirements/Technical%20memos) | 3 memos heredados + 3 E1 + 3 E2 + 3 E3 + 3 E4 + 3 E5 (dominio, placeholders, binding, atomicidad, contencion, sesion, seleccion, cierre inception, bootstrap, active-step, recovery, construccion, extension declarativa, paridad, instalacion, transicion, portabilidad CLI, publicacion) | I1, E1, E2, E3, E4, E5 |
| [Domain Model](../01%20Business%20Modeling/Domain%20Model.md), [Domain Semantics](../01%20Business%20Modeling/Domain%20Semantics.md), [Domain Invariants](../01%20Business%20Modeling/Domain%20Invariants.md) | Lenguaje comun e invariantes I1-I46 | E1, E2, E3, E4, E5 |
| [SSDs](../02%20Requirements/SSDs) y [Operation Contracts](../02%20Requirements/Operation%20Contracts) | 16 SSD; 16 ficheros de contratos (46 postcondiciones E1 + 44 E2 + 33 E3 + 32 E4 + 33 E5; 14 con texto TBD por EP-005) | E1, E2, E3, E4, E5 |
| [Logical View package diagram](Logical%20View/elvenforge.packageDiagram.plantuml), diagramas de capa, 11 class diagrams y 38 DSD; [E1 Transition Map](Logical%20View/01%20E1%20domain-to-design-transition.md), [E2 Transition Map](Logical%20View/02%20E2%20domain-to-design-transition.md), [E3 Transition Map](Logical%20View/03%20E3%20domain-to-design-transition.md), [E4 Transition Map](Logical%20View/04%20E4%20domain-to-design-transition.md) y [E5 Transition Map](Logical%20View/05%20E5%20domain-to-design-transition.md) | Paquetes, clases, escenarios y asignacion de postcondiciones | E1, E2, E3, E4, E5 |
| [Use Case Realizations](Use%20Case%20Realization) | 10 UCR (UC11, UC06, UC08, UC02, UC07, UC09, UC12, UC14, UC13, UC16) con 128/128 postcondiciones verificadas | E1, E2, E3, E4, E5 |
| [E1 Plan](../08%20Project%20Management/01%20E1%20Plan.md), [E2 Plan](../08%20Project%20Management/02%20E2%20Plan.md), [E3 Plan](../08%20Project%20Management/03%20E3%20Plan.md), [E4 Plan](../08%20Project%20Management/04%20E4%20Plan.md) y [E5 Plan](../08%20Project%20Management/04%20E5%20Plan.md) | Alcance, tailoring y criterios de salida | E1, E2, E3, E4, E5 |

## 1. Scope and Architecture Drivers

### Current scope (E5)

- S1 UC05 Ejecutar la transición: slice con SSD y contratos; manifiestos de transicion TBD por EP-005; sin DSD/UCR.
- S2 UC13 Portar el flujo a otro CLI: caso full con SSD, contratos, DSD y UCR.
- S3 UC16 Publicar una versión del framework: caso full con SSD, contratos, DSD y UCR.
- Baseline E1+E2+E3+E4 vigente: E1 S1-S4 (UC11, UC06, UC10, UC03), E2 S1-S3 (UC08, UC02, UC01), E3 S1-S3 (UC04, UC07, UC09) y E4 S1-S3 (UC12, UC14, UC15). Cobertura actual 16/18 UCs; los 2 UCs restantes (UC17, UC18) quedan diferidos a E6+.
- Tailoring: pasos 5-6, 11, 12, 14A-14D y 15-16 fuera del alcance; sin codigo de produccion nuevo.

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
- **Drv-15 frontera explicita de capacidad de construccion (F-07):** sin manifiesto ni contratos de construccion, `startConstructionIteration` devuelve `constructionNotAvailable(phase)` sin ofrecer paso ni crear aprobaciones, artefactos o journal; UC04 S1 queda en TBD hasta EP-005.
- **Drv-16 extension declarativa del flujo alineada con mapa y manifiesto (S-08):** anadir Step, Skill o Rubric actualiza su contrato, `FlowMap` y `FlowManifest`/gates; la paridad comprueba ids de paso/gate, secciones del contrato y artifact ids producidos contra el Schema activo, rechazando desalineaciones sin estado parcial.
- **Drv-17 paridad del metodo con errores de contenido y avisos de formato separados (R-08):** la paridad compara schema host con la semilla espejo y valida `FlowMap`, `FlowManifest` y contratos; ausencia o diferencia de contenido falla con hallazgos por ruta, mientras que solo EOL/BOM avisan y no bloquean.
- **Drv-18 instalacion y actualizacion fijadas a revision sin reescribir artefactos (F-08):** install fija una `MethodRevision` y pone metodo y ejecucion en la misma revision; update mueve la revision preservando los artefactos de dominio; `verifyInstallation` reporta coincidencia o mismatch explicito.
- **Drv-19 frontera explicita de capacidad de transicion con aprobacion y evidencia por paso (F-09):** sin manifiesto ni contratos de transicion, `startTransition(domain)` devuelve `transitionNotAvailable(phase)` sin ofrecer `DeliveryStep` ni crear aprobaciones, `DeliveryRecord` o journal; cada `DeliveryStep` exige aprobacion y evidencia; UC05 S2 queda en TBD hasta EP-005.
- **Drv-20 portabilidad CLI verificada contra contratos del adaptador de referencia (S-05):** `portFlow(cli, surface)` mapea comandos, skills y subagentes a `AdapterSurface` y `verifyAdapterContracts` confirma que cada `Step` ejecuta el mismo contrato que el adaptador de referencia; superficie incompleta o divergencia rechazan sin cambiar contratos de paso ni registrar el adaptador (I23, I24, I44; EP-011).
- **Drv-21 publicacion condicionada a paridad verde, iteracion cerrada y tag inmutable (R-06):** `publishVersion(tag)` registra `Publication` sobre `MethodRevision` solo con paridad verde y cierre en el `Ledger` con historial; errores de paridad, iteracion abierta o tag existente rechazan sin crear ni reescribir tag (I8, I39, I45, I46; VP-008, EP-010).

## 2. Significant Decisions and Rationale

Las decisiones `D##` viven en [Design Decisions](Architecture/Design%20Decisions.md) con iteracion, estado, supersesion y mapeo a `AD-##`. Este documento no las repite.

| View | Decisions vigentes |
| :--- | :--- |
| Use Case / Process | D02, D04, D05, D07, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24 |
| Logical / Development | D01, D03, D06, D08, D10, D11, D12, D16, D17, D18, D19, D20, D21, D22, D23, D24 |
| Presentation | D06, D10 |
| Physical / Data | D07, D08, D09, D17, D21, D24 |

## 3. Architecture Overview

### Processing elements

- `elvenforge.orchestration`: `PhaseDriver` coordina el cursor de iteracion, el avance de paso, la escritura de artefactos, el cierre, `resolveCurrentStep` (E3), `recoverContext`, `loadStepContract` y las operaciones de construccion TBD (`startConstructionIteration`, `verifyConstructionStep`, `closeConstructionIteration`); en E4 anade `extendFlow`, `validateStepContract` y `validateSkillOrRubric` (NEW in E4); en E5 anade `startTransition`, `verifyDeliveryStep`, `closeTransition`, `checkTransitionManifest`, `publishVersion`, `verifyIterationClosed` y `tagRevision` (NEW in E5) sobre `StateDocument`, `LedgerDocument`, `ParityChecker` y `JournalRecord`; `elvenforge.orchestration.agent` aporta las reglas globales.
- `elvenforge.execution`: `DomainPaths` resuelve dominio, router, `artifacts_root`, rutas, registro/consulta/seleccion/resolucion de dominios y (NEW in E3) `resolveActiveDomain(domain)`, y anade (NEW in E4) `seedMirrorPath(schema)`; `SessionPin` conserva el pin de sesion; `ApprovalRegistry` normaliza tokens, comprueba orden y registra aprobaciones; `CheckEngine` evalua checks declarados; `ArtifactIndex` construye el indice derivado opcional y ejecuta `verifyBatch`; en `execution.parity`, `ParityChecker` (NEW in E4) ejecuta `checkParity`, `checkFlowParity`, `compareSchemaMirror` y `compareFlowParity`, y en E5 `checkParity` se reutiliza para el gate de publicacion; en `execution.paths`, `Installation` (NEW in E4) aporta `installFramework`, `updateFramework` y `verifyInstallation`; paridad y docs completan la capa. Runtime stdlib Python 3.
- `elvenforge.method`: manifiestos `FlowManifest` (pasos, gates, checks, presupuestos) con (NEW in E4) `validateExtension(phase, extension)` y `compareMapAndManifest(phase)`; `FlowMap` (NEW in E4) mantiene el mapa legible alineado con el manifiesto; contratos de paso (`StepContractDocument`), rubricas, contratos y skills; en E5 `FlowManifest` y `FlowMap` aportan los contratos/rutas de referencia para la portabilidad CLI; construccion y transicion no tienen manifiesto ni contratos en v1 (EP-005).
- `elvenforge.storage`: `SchemaCatalog` con esquema activo y semilla espejo, consultado en E4 para `templateFor`/artifact ids y para el seed de la instalacion; registros de convenciones (`StateDocument`, `ApprovalRecord`, `ArtifactRecord`, `JournalRecord`, `JournalIndex`, `ArtifactIndex` derivado en execution, `LedgerDocument`); `StateDocument` amplia en E3 la memoria de trabajo (`pendingSteps`, `lastApprovedStep`, `summary`) y sus lecturas; en E5 `LedgerDocument` aporta `recordFor(iteration)` como evidencia de iteracion cerrada y `StateDocument`/`JournalRecord` sostienen la frontera de transicion sin nuevas claves.
- `elvenforge.adapters`: `AdapterSurface` del adaptador (referencia OpenCode); en E5 `AdapterSurface` (NEW in E5 class) aporta `portFlow`, `describeCliSurface`, `mapSurfaceToAdapter` y `verifyAdapterContracts`, mapea comandos, skills y subagentes y depende hacia dentro de `method.contracts` y `method.flows` para comparar contratos; el pin de dominio por sesion se apoya en `SessionPin` (`execution.paths`).

### Data elements

- `state.yaml` por dominio: fase, iteracion, estado, cursor de pasos, `current_step`, `pending_steps`, `lastApprovedStep`, `approved_steps`, `summary`, aprobaciones y registros de artefactos; sin historia. `pendingSteps`/`lastApprovedStep`/`summary` son la memoria de trabajo E3 (I30, I34).
- Router (`openspec/config.yaml`) y configuracion por dominio (`config.yaml`, con `schema` y `artifacts_root`); un pin por sesion en `.atl/sessions/<session-id>.domain`.
- `journal/{iteration}/notes`: notas append-only de paso/artefacto; `index.json` derivado de las notas, reconstruible si falta (I14, I35).
- Ledger de iteraciones por dominio (`LedgerDocument`): estado, fechas, fiabilidad y calibracion; en E5 su registro cerrado con historial es la evidencia que exige `publishVersion` (I8, I45).
- Esquema activo (`schema.yaml`, plantillas, instrucciones, state template) y su semilla espejo, byte-identicos salvo EOL/BOM (I21); en E4 la paridad amplia el alcance a `FlowMap`, `FlowManifest`, contratos y gates, con hallazgos por ruta y tipo (VP-007, I36-I39).
- `Installation` por proyecto consumidor: fija una `MethodRevision` (`installedRevision`, `declaredRevision`, `status`) fuera de los artefactos del dominio; install/update no reescriben artefactos y verify reporta coincidencia o mismatch sin fallback (I40, I41).
- `Transition` en v1: sin manifiesto ni contratos, `startTransition` devuelve `transitionNotAvailable(phase)` sin `DeliveryStep`, `Approval`, `DeliveryRecord` ni `JournalEntry`; el flujo planificado exige aprobacion y evidencia por `DeliveryStep` y deja `DeliveryRecord` en journal/ledger (I42, I43; EP-005).
- `AdapterSurface` por CLI: mapea `cli`, `commands`, `skills` y `subagents` y devuelve `flowPorted` o hallazgos (`adapterSurfaceIncomplete`, `contractDivergence`); no modifica step contracts ni estado del dominio (I23, I24, I44; AD-021; EP-011).
- `Publication`/tag de metodo: `publishVersion(tag)` registra una `Publication` sobre la `MethodRevision` vigente (`Installation`) solo con paridad verde y cierre en el `Ledger` con historial; un tag existente no se reescribe ni mueve y ningun artefacto de dominio cambia (I8, I39, I45, I46; VP-008; AD-022; EP-010).
- Artefactos persistidos master-only bajo `{artifacts_root}/{path}`, un unico path por iteracion (I16); `ArtifactIndex` derivado y opcional (VP-006, I35).

### Connectors

- CLI -> adaptador -> `PhaseDriver`/`DomainPaths`; `gate.py` registra aprobaciones en el estado; `validate_step.py` evalua manifiestos de checks; el sistema de ficheros recibe estado, journal y artefactos; git submodule distribuye el metodo. Sin red ni base de datos.
- E3 anade el flujo adaptador -> `PhaseDriver.recoverContext`/`resolveCurrentStep` sobre `DomainPaths`, `StateDocument` y `JournalIndex`; `ArtifactIndex` es opcional y no bloquea la recuperacion.
- E4 anade adaptador -> `PhaseDriver.extendFlow` (sobre `FlowManifest`, `SchemaCatalog` y `ParityChecker`), `ParityChecker.checkParity` (read-only sobre `DomainPaths`, `FlowManifest`, `FlowMap` y `SchemaCatalog`) e `Installation.installFramework`/`updateFramework`/`verifyInstallation` (sobre `DomainPaths` y `SchemaCatalog`).
- E5 anade adaptador/superficie CLI -> `AdapterSurface.portFlow` (sobre `ContractDocument`, `FlowManifest` y `FlowMap`; aristas `adapters -> method.contracts/method.flows`), `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition` (frontera `transitionNotAvailable` en v1; TBD EP-005) y `PhaseDriver.publishVersion` (sobre `ParityChecker`, `LedgerDocument` e `Installation`; tag inmutable).
- Diagramas autoritativos: [package diagram raiz](Logical%20View/elvenforge.packageDiagram.plantuml) y sus diagramas de capa; los flujos viven en Process Views. Este documento no incrusta diagramas.

## 4. 4+1 Views

### 4.1 Use Case View

**Intent:** describir los escenarios que ejercitan la arquitectura y su trazabilidad a diseno. **Scope:** E1 S1-S4 (UC11, UC06, UC10, UC03) + E2 S1-S3 (UC08, UC02, UC01) + E3 S1-S3 (UC04, UC07, UC09) + E4 S1-S3 (UC12, UC14, UC15) + E5 S1-S3 (UC05, UC13, UC16).

**Main diagram(s):** [SSD UC11](../02%20Requirements/SSDs/SSD%20UC11%20Persistir%20los%20artefactos%20aprobados.md), [SSD UC06](../02%20Requirements/SSDs/SSD%20UC06%20Aprobar%20un%20paso%20del%20flujo.md), [SSD UC10](../02%20Requirements/SSDs/SSD%20UC10%20Validar%20un%20artefacto.md), [SSD UC03](../02%20Requirements/SSDs/SSD%20UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md), [SSD UC08](../02%20Requirements/SSDs/SSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md), [SSD UC02](../02%20Requirements/SSDs/SSD%20UC02%20Ejecutar%20la%20fase%20de%20inception.md), [SSD UC01](../02%20Requirements/SSDs/SSD%20UC01%20Iniciar%20un%20proyecto%20UP.md), [SSD UC04](../02%20Requirements/SSDs/SSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md), [SSD UC07](../02%20Requirements/SSDs/SSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md), [SSD UC09](../02%20Requirements/SSDs/SSD%20UC09%20Resolver%20el%20paso%20actual.md), [SSD UC12](../02%20Requirements/SSDs/SSD%20UC12%20Extender%20el%20flujo.md), [SSD UC14](../02%20Requirements/SSDs/SSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md), [SSD UC15](../02%20Requirements/SSDs/SSD%20UC15%20Instalar%20y%20actualizar%20el%20framework.md), [SSD UC05](../02%20Requirements/SSDs/SSD%20UC05%20Ejecutar%20la%20transici%C3%B3n.md), [SSD UC13](../02%20Requirements/SSDs/SSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md), [SSD UC16](../02%20Requirements/SSDs/SSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md); [UCR UC11](Use%20Case%20Realization/UCR%20UC11%20Persistir%20los%20artefactos%20aprobados.md), [UCR UC06](Use%20Case%20Realization/UCR%20UC06%20Aprobar%20un%20paso%20del%20flujo.md), [UCR UC08](Use%20Case%20Realization/UCR%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md), [UCR UC02](Use%20Case%20Realization/UCR%20UC02%20Ejecutar%20la%20fase%20de%20inception.md), [UCR UC07](Use%20Case%20Realization/UCR%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md), [UCR UC09](Use%20Case%20Realization/UCR%20UC09%20Resolver%20el%20paso%20actual.md), [UCR UC12](Use%20Case%20Realization/UCR%20UC12%20Extender%20el%20flujo.md), [UCR UC14](Use%20Case%20Realization/UCR%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md), [UCR UC13](Use%20Case%20Realization/UCR%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md), [UCR UC16](Use%20Case%20Realization/UCR%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md); [E1 Transition Map](Logical%20View/01%20E1%20domain-to-design-transition.md), [E2 Transition Map](Logical%20View/02%20E2%20domain-to-design-transition.md), [E3 Transition Map](Logical%20View/03%20E3%20domain-to-design-transition.md), [E4 Transition Map](Logical%20View/04%20E4%20domain-to-design-transition.md) y [E5 Transition Map](Logical%20View/05%20E5%20domain-to-design-transition.md).

**Key constraints:** invariantes I1-I46; 188 postcondiciones trazadas en mapas de transicion (E1 46 + E2 44 + E3 33 + E4 32 + E5 33: 181 Assigned y 7 TBD por EP-005); 128/128 postcondiciones verificadas en UCR (E1 31/31 + E2 33/33 + E3 21/21 + E4 22/22 + E5 21/21); UC10, UC03, UC01, UC04, UC15 y UC05 quedan como slices sin UCR; cobertura actual 16/18 UCs, 2 diferidos a E6+; la validacion no muta estado, aprobar no persiste y persistir solo escribe artefactos aprobados.

**Decisions and rationale:** D02, D04, D05, D07, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24.

### 4.2 Logical View

**Main diagram(s):** [elvenforge.packageDiagram](Logical%20View/elvenforge.packageDiagram.plantuml); capas [adapters](Logical%20View/elvenforge.adapters.packageDiagram.plantuml), [orchestration](Logical%20View/elvenforge.orchestration.packageDiagram.plantuml), [execution](Logical%20View/elvenforge.execution.packageDiagram.plantuml), [method](Logical%20View/elvenforge.method.packageDiagram.plantuml), [storage](Logical%20View/elvenforge.storage.packageDiagram.plantuml). Clases (11): [adapters](Logical%20View/elvenforge.adapters.classDiagram.plantuml), [orchestration.phases](Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml), [execution.paths](Logical%20View/elvenforge.execution.paths.classDiagram.plantuml), [execution.gates](Logical%20View/elvenforge.execution.gates.classDiagram.plantuml), [execution.indexing](Logical%20View/elvenforge.execution.indexing.classDiagram.plantuml), [execution.validation](Logical%20View/elvenforge.execution.validation.classDiagram.plantuml), [execution.parity](Logical%20View/elvenforge.execution.parity.classDiagram.plantuml), [storage.conventions](Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml), [storage.schema](Logical%20View/elvenforge.storage.schema.classDiagram.plantuml), [method.flows](Logical%20View/elvenforge.method.flows.classDiagram.plantuml), [method.contracts](Logical%20View/elvenforge.method.contracts.classDiagram.plantuml). DSD (38: 8 E1 + 9 E2 + 7 E3 + 7 E4 + 7 E5) y transiciones en `03 Design/Logical View/`; mapas de transicion: [E1](Logical%20View/01%20E1%20domain-to-design-transition.md), [E2](Logical%20View/02%20E2%20domain-to-design-transition.md), [E3](Logical%20View/03%20E3%20domain-to-design-transition.md), [E4](Logical%20View/04%20E4%20domain-to-design-transition.md) y [E5](Logical%20View/05%20E5%20domain-to-design-transition.md).

**Key constraints:** dependencias solo hacia dentro y sin ciclos; registro de convenciones unico en `storage.conventions`; E5 mantiene 21 paquetes (6 package diagrams revisados a E5, 48 aristas), 25 clasificadores en 11 class diagrams y 38 DSD; sin paquetes nuevos en E5, anade las aristas `adapters ..> method` (root) y `adapters ..> method.contracts` / `adapters ..> method.flows` para la verificacion de contratos de portabilidad CLI (hacia dentro, sin ciclo); las operaciones nuevas sobre tipos existentes estan marcadas `NEW in E5` y registradas en la seccion 7 del mapa E5 (11 operaciones; `AdapterSurface` es la clase NEW in E5); DSD E5: UC13 S1-S3 y UC16 S1-S4; UC05 slice sin DSD/UCR; `design-consistency.ps1` errors=0 warnings=0 dcds=25 dsds=38.

**Decisions and rationale:** D01, D03, D06, D08, D10, D11, D12, D13, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24.

### 4.3 Development View

**Main diagram(s):** diagramas de capa de la seccion 4.2; sin diagrama de build. Scripts en `scripts/` y skills en `.agents/skills/`.

**Key constraints:** runtime solo stdlib (D10); manifiestos y checks declarativos (D06, D11); paridad seed-host y de flujo con `check_parity.py` (`check_schema_mirror` y comparacion de flujo, D12, D20); sin codigo nuevo en E5; documentacion de validacion con `design-consistency.ps1` (0 errores, 0 avisos, 25 clasificadores, 38 DSD), PlantUML `-checkonly`, export 55/55 SVG y `validate_step`; la portabilidad CLI y la automatizacion de publicacion/descriptor difieren su tooling a EP-011 y EP-010.

**Decisions and rationale:** D06, D10, D11, D12, D19, D20, D22, D23.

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
| UC14 Verificar la paridad del método | [Method Parity Process View](Architecture/Process%20Views/Method%20Parity.md) | E4 |
| UC15 Instalar y actualizar el framework | [Installation and Update Process View](Architecture/Process%20Views/Installation%20and%20Update.md) | E4 |
| UC05 Ejecutar la transición (slice) | [Transition Execution Process View](Architecture/Process%20Views/Transition%20Execution.md) | E5 |
| UC13 Portar el flujo a otro CLI | [CLI Porting Process View](Architecture/Process%20Views/CLI%20Porting.md) | E5 |
| UC16 Publicar una versión del framework | [Version Publication Process View](Architecture/Process%20Views/Version%20Publication.md) | E5 |

**Key constraints / rules:** un gate invalido o fuera de orden no escribe y la aprobacion repetida es idempotente (I1-I5); validar separa errores de avisos y no muta estado (I18-I20); persistir exige ruta resoluble, deja el fallido en `approved` y reporta lote incompleto (I11, I12); un dominio no registrado o sin schema activo no se resuelve (I26, I27); seleccion ambigua o pin de sesion desconocido fallan sin fallback (I25); inception cierra solo con lote persistido y verificado (I28); bootstrap registra dominio, seed y estado inicial antes del primer paso (I29); resolucion del paso activo solo carga el contrato activo y es read-only (I6, I30); recovery es read-only, tolera indices derivados ausentes y falla sin leer memoria ajena si el dominio es ambiguo o el pin desconocido (I13, I14, I32-I35); construccion sin manifiesto/contratos responde `constructionNotAvailable` sin efectos (I31, EP-005). En E4, una extension de flujo incompleta o desalineada se rechaza sin estado parcial (I36, I37); la paridad es read-only y separa errores de contenido/ausencia de avisos de formato (I38, I39, VP-007); install/update fijan una MethodRevision sin reescribir artefactos de dominio y `verifyInstallation` reporta mismatch sin resolverlo (I40, I41, EP-010). En E5, transicion sin manifiesto/contratos responde `transitionNotAvailable` sin efectos y cada DeliveryStep exige aprobacion y evidencia (I42, I43, EP-005); `portFlow` mapea comandos, skills y subagentes y PortabilityCheck exige el mismo Contract que el adaptador de referencia sin cambiar contratos por CLI (I23, I24, I44, EP-011); `publishVersion` exige paridad verde, iteracion cerrada en el ledger con historial y tag inmutable, y los rechazos no crean ni reescriben tag o artefactos (I8, I39, I45, I46, VP-008, AD-022).

**Decisions and rationale:** D02, D04, D05, D07, D08, D11, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24.

### 4.5 Physical View

**Main diagram(s):** sin diagrama de despliegue en E5 (Deployment View `not_started`); vision fisica textual.

**Key constraints:** ejecucion local-first; `.agents` como submodulo git fijado por revision (`MethodRevision`); dominio activo en `.agents/openspec/artifacts/elven-forge/`; pins de sesion en `.atl/sessions/`; SVGs exportados y versionados en `.agents/out/openspec/artifacts/elven-forge/` (55 SVGs en E5); `out/` del host conserva solo exports del dominio host; soporta Windows y Linux con rutas con espacios y acentos; sin red ni base de datos; contencion de rutas aun no aplicada (EP-001); automatizacion de instalacion/actualizacion/publicacion pendiente (EP-010) y descriptor CLI pendiente (EP-011).

**Decisions and rationale:** D01, D02, D10, D12, D15, D17, D21, D22, D24.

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
| MVC web UI | Elven-Forge no tiene UI | No aplica en E5 | Rejected | Metodo headless; el limite de presentacion es el adaptador (D10) |

## 6. MVC and Presentation Architecture

Elven-Forge es un metodo headless sin UI grafica: no hay capa View ni framework de presentacion. El limite de presentacion es `AdapterSurface` (adaptador de referencia OpenCode), que mapea comandos, skills y subagentes a la orquestacion y fija el pin de dominio de la sesion sin asumir reglas del dominio. En E2 la seleccion de dominio y el bootstrap de proyecto se exponen a traves del adaptador sin anadir UI ni mover reglas de dominio. En E3 la recuperacion de contexto y la resolucion del paso actual se exponen tambien a traves del adaptador sin anadir UI ni mover reglas de dominio. En E4 la extension de flujo, la paridad y la instalacion/actualizacion se exponen por el mismo adaptador sin anadir UI ni mover reglas de dominio. En E5 la portabilidad CLI se modela en `AdapterSurface` y la frontera de transicion y la publicacion se orquestan en `PhaseDriver` sin anadir UI ni mover reglas de dominio. El Modelo son los registros de estado, journal, esquema, indices derivados, ledger, instalacion y publicacion; el Controller es `PhaseDriver` y, para la superficie CLI, `AdapterSurface`. Los flujos concretos no se repiten aqui; ver Process Views en 4.4. Decisiones aplicables: D10, D13, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24 (AD-007, AD-011, AD-013, AD-014, AD-015, AD-016, AD-017, AD-018, AD-019, AD-020, AD-021, AD-022).

## 7. Package Principles and Dependency Governance

**Package principles:** alta cohesion por capa; bajo acoplamiento via manifiestos y registros; dependencias aciclicas; dependencias estables hacia dentro (storage es la capa interna); extension open-closed mediante manifiestos declarativos (D06, D11); Information Expert en `DomainPaths` para rutas/dominio y en `PhaseDriver` para el ciclo de vida de persistencia.

**Allowed dependency directions**

| From | Allowed to | Evidence |
| :--- | :--- | :--- |
| `elvenforge.adapters` | `elvenforge.orchestration` y `elvenforge.method` (`method.contracts` y `method.flows` en E5) | `elvenforge.adapters.packageDiagram` (revision E5) y diagrama raiz |
| `elvenforge.orchestration` | `execution` (incluido `execution.indexing` en E3 y `execution.parity` en E4), `method`, `storage` (incluido `storage.schema` en E4) | `elvenforge.orchestration.packageDiagram` (revision E5) y diagrama raiz |
| `elvenforge.execution` | `method`, `storage` (`storage.schema` y `storage.conventions`) | `elvenforge.execution.packageDiagram` (revision E5) |
| `elvenforge.method` | `storage` | `elvenforge.method.packageDiagram` |
| `elvenforge.storage` | ninguna capa externa (`conventions -> schema` interno) | `elvenforge.storage.packageDiagram` |

**Dependency gaps resolved through E5:** E2 declared `execution.gates`, `execution.validation` and `execution.indexing` dependencies on `storage.conventions`; E3 added `orchestration.phases -> execution.indexing` for optional `ArtifactIndex` during recovery; E4 added `orchestration.phases -> execution.parity` and `orchestration.phases -> storage.schema`; E5 adds `adapters -> method` and `adapters -> method.contracts/method.flows` for CLI contract conformance. No package is added in E3, E4 or E5; all edges point inward and preserve acyclicity.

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
| Functionality (construction capability boundary) | Drv-15, F-07, I31, AD-016, D18 | `startConstructionIteration` sin manifiesto ni contratos de paso | Intento de construccion en v1 | PhaseDriver; FlowManifest; Construction Iteration | Devuelve `constructionNotAvailable(phase)` sin crear Step, Approval, Artifact ni JournalEntry; UC04 S1 queda TBD | 0 pasos de construccion ofrecidos o aprobados sin manifiesto y contratos |
| Supportability (declarative flow extension) | Drv-16, S-08, I36, I37, AD-017, D19 | Anadir un paso, skill o rubrica con contrato, FlowMap y FlowManifest/Gates desalineados o con artifact id desconocido | Extension del flujo activo | PhaseDriver; FlowManifest; FlowMap; SchemaCatalog; ParityChecker | Acepta la extension con paridad verde o rechaza con `flowParityMismatch`/`invalidStepContract` sin estado parcial | 0 extensiones con ids/gates desalineados o artifact ids desconocidos; 0 cambios de codigo por extension |
| Reliability (method parity) | Drv-17, R-08, I38, I39, VP-007, AD-018, D20 | La copia host y la semilla difieren por ausencia/contenido o solo por EOL/BOM; flujo desalineado | Cambio de metodo o checkout con distinto formato | ParityChecker; DomainPaths; FlowManifest; FlowMap; SchemaCatalog | Ausencia/contenido devuelve `parityFailed(errors)` con ruta y tipo; solo formato devuelve `parityPassedWithWarnings`; nada se escribe | 0 diferencias de contenido reportadas como aviso; 0 avisos de formato bloqueando paridad |
| Functionality (revision-pinned installation and update) | Drv-18, F-08, I40, I41, AD-019, D21 | Instalacion en una MethodRevision, actualizacion a otra revision o verificacion con instalado y declarado distintos | Proyecto consumidor con submodulo del metodo | Installation; DomainPaths; SchemaCatalog | Install/update fijan la revision sin reescribir artefactos; verify devuelve `installationConsistent` o `installationMismatch` explicito | 0 artefactos reescritos en install/update; 0 mismatches de revision silenciados |
| Functionality (transition capability boundary) | Drv-19, F-09, I42, I43, AD-020, D22 | `startTransition` sin manifiesto ni contratos de transicion; flujo planificado TBD | Intento de transicion en v1 | PhaseDriver; StateDocument; JournalRecord; Transition Execution | Devuelve `transitionNotAvailable(phase)` sin crear DeliveryStep, Approval, DeliveryRecord ni JournalEntry; cada DeliveryStep exige aprobacion y evidencia | 0 pasos de transicion ofrecidos o aprobados sin manifiesto/contratos; 0 entregas registradas sin evidencia |
| Supportability (CLI porting conformance) | Drv-20, S-05, I23, I24, I44, AD-021, D23 | `portFlow` sobre CLI con superficie incompleta o contrato divergente | Portabilidad a otro CLI | AdapterSurface; ContractDocument; FlowManifest; FlowMap | Rechaza con `adapterSurfaceIncomplete` o `contractDivergence` sin registrar adaptador ni cambiar contratos; conforme devuelve `flowPorted` | 0 cambios de contrato por CLI; 0 adaptadores portados con divergencia |
| Reliability (publication gate) | Drv-21, R-06, I8, I39, I45, I46, VP-008, AD-022, D24 | `publishVersion` con paridad no verde, iteracion abierta/sin historial o tag existente | Publicacion de revision | PhaseDriver; ParityChecker; LedgerDocument; Installation | Rechaza con `publicationBlockedByParity`/`Iteration` o `publicationTagExists` sin crear ni reescribir tag ni artefactos; conforme devuelve `versionPublished` | 0 publicaciones con paridad no verde o iteracion abierta; 0 tags reescritos |


## 9. Risks, Trade-offs, and Technical Debt

- **EP-001 path containment no aplicada (riesgo abierto):** la ruta resuelta no se verifica bajo `artifacts_root` antes de escribir; mitigacion: AD-002 prohibe inventar rutas; diferido a E6+.
- **EP-002 placeholders por instancia (deuda):** `--file` explicito hasta ampliar la gramatica de placeholders desde el estado; diferido a E6+.
- **EP-003 estado sin validacion estructural (riesgo):** claves duplicadas se leen last-one-wins; el parser lee solo campos conocidos; diferido a E6+.
- **EP-004 hashes agregados de lote (trade-off/deuda):** la aprobacion batch mantiene `draft_hash: null`; la evidencia es el journal y los hashes cuando existen (AD-010, D09); diferido a E6+.
- **EP-005 manifiestos de construccion/transicion (deuda):** ausentes; UC04 y UC05 slices documentan `constructionNotAvailable`/`transitionNotAvailable` y mantienen TBD por EP-005 hasta definir manifiesto, contratos y verificacion.
- **EP-006 atomicidad estricta de lote (trade-off):** sin rollback; se acepta persistencia idempotente con reporte de lote incompleto y reintento dirigido (D07, D14); extension y publicacion rechazan antes de aplicar para no dejar estado parcial.
- **EP-007 validacion estructural del router (riesgo abierto):** entradas duplicadas o config malformada no se validan estructuralmente; mitigacion parcial: entrada unica y schema activo obligatorios en el alta (D13, I26, I27); diferido a E6+.
- **EP-008 perfiles de deteccion de stack (deuda):** la deteccion cubre perfiles conocidos; un stack no detectado rechaza sin escrituras parciales (D15); ampliar perfiles en E6+.
- **EP-009 helper ejecutable de recuperacion/resolucion (deuda):** recovery y resolucion del paso activo son procedimiento del orquestador; no hay script ejecutable; diferido a E6+ step 7 (AD-015).
- **EP-010 scaffolding de extension, automatizacion de instalacion/actualizacion y release/tag (deuda):** la extension y la publicacion siguen siendo edicion/declaracion documental sin comando de install/update/release ni gobernanza de versiones; mitigacion: procedimiento documentado, `check_parity.py`, `Installation` y tag inmutable (D19, D20, D21, D24); diferido a E6+ step 7.
- **EP-011 descriptor de puertos CLI y checker de conformidad (deuda):** el mapeo de comandos, skills y subagentes y la comparacion de contratos siguen siendo manuales en `AdapterSurface`; mitigacion: modelo y proceso documentados (D23, I23, I44); diferido a E6+ step 7.
- **2 UCs diferidos tras el alcance de E5 (riesgo de cobertura):** UC17 y UC18; E6+ debe cubrirlos para alcanzar 18/18 antes del cierre de fase.
- **Glossary ausente (deuda):** los UCR apoyan los terminos en Domain Model/Semantics; crear Glossary on demand (paso 0).
- **Pasos 8, 9A y 9B sin checks declarados (deuda de proceso):** validacion manual y `design-consistency.ps1`; declarar checks en una revision posterior.
- **Metrics baseline ausente (open issue):** la auditoria de flujo del paso 18 debe fijar la linea base.
- **Deployment View no iniciada (alcance):** la vista fisica es solo textual en E5.
- **Aristas `orchestration.phases ..> execution.indexing` (E3), `..> execution.parity` y `..> storage.schema` (E4), y `adapters ..> method` / `method.contracts` / `method.flows` (E5):** los diagramas de capa E5 ya las incluyen; todas apuntan hacia dentro y no forman ciclo.

## 10. Validation and Evolution Plan

- Validacion del paso 13 con `validate_step --phase elaboration --step 13`: headings y patrones del SW Architecture Document, headings/columnas/registro/enlaces de Design Decisions (D01-D24), perfiles de carpeta de Process Views (16 ficheros: 4 E1 + 3 E2 + 3 E3 + 3 E4 + 3 E5, 1 PlantUML por flujo) y Architecture Delta (E1, E2, E3, E4 y E5, titulo, secciones, sin PlantUML).
- Los bloques PlantUML de los process views E5 se comprueban con `plantuml.jar -checkonly` (3/3 E5; 16/16 total); la vista logica se valida con `design-consistency.ps1` (0 errores, 0 avisos, 25 clasificadores, 38 DSD); `export-plantuml-svg.ps1` exporto 55/55 SVG con 0 fallos en `.agents/out/openspec/artifacts/elven-forge/`; los UCR UC13/UC16 resuelven 33/33 imagenes SVG y 21/21 postcondiciones; `validate_step --step 10` ok en ambos.
- Evolucion: E6+ cubre los 2 UCs restantes (UC17, UC18) para alcanzar 18/18 y solicitar el cierre de fase (paso 19); abordar EP-001..EP-011; crear Glossary bajo demanda; declarar checks para pasos 8/9A/9B; producir Deployment View y baseline de metricas en fases posteriores.
- La evidencia por iteracion vive solo en `Deltas/E1 Architecture Delta.md`, `Deltas/E2 Architecture Delta.md`, `Deltas/E3 Architecture Delta.md`, `Deltas/E4 Architecture Delta.md` y `Deltas/E5 Architecture Delta.md`; este documento es estado actual y nunca anade secciones `E##`.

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
| Drv-15 construction capability boundary | Process, Logical | D18 | [Construction Iteration](Architecture/Process%20Views/Construction%20Iteration.md), I31, EP-005 |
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


## Validation Checklist

- [x] The 4+1 views describe the current state of E5
- [x] Decisions live only in `Design Decisions.md`
- [x] Process flows live only in `Process Views/`
- [x] Per-iteration evidence lives only in `Deltas/E1 Architecture Delta.md`, `Deltas/E2 Architecture Delta.md`, `Deltas/E3 Architecture Delta.md`, `Deltas/E4 Architecture Delta.md` and `Deltas/E5 Architecture Delta.md`
- [x] Sources are a compact table, not a per-iteration link dump
- [x] No section is appended per iteration
- [x] Every open decision or gap is recorded as risk/technical debt
