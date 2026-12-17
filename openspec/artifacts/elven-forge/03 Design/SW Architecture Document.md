# SW Architecture Document - Elaboration E3

> Documentacion 4+1 del estado actual de Elven-Forge. Las decisiones viven en `Design Decisions.md`, los flujos en `Process Views/` y la evidencia por iteracion en `Deltas/`. Este documento nunca acumula secciones por iteracion.

- [Design Decisions](Architecture/Design%20Decisions.md)
- [Process Views](Architecture/Process%20Views)
- [Architecture Deltas](Architecture/Deltas)
- [E1 Architecture Delta](Architecture/Deltas/E1%20Architecture%20Delta.md)
- [E2 Architecture Delta](Architecture/Deltas/E2%20Architecture%20Delta.md)
- [E3 Architecture Delta](Architecture/Deltas/E3%20Architecture%20Delta.md)
- [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)
- [Architectural Decisions](../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md)

## Sources

| Source | What it provides | Iteration |
| :--- | :--- | :--- |
| [Vision and Business Case](../02%20Requirements/vision.md) | Alcance del producto, stakeholders y criterios de exito | I1 |
| [Use Case Model](../02%20Requirements/Use%20Case%20Model.md) | 18 casos de uso y seleccion del ranking | I1, E1, E2, E3 |
| [Supplementary Specification](../02%20Requirements/supplementary-specification.md) | Factores FURPS+, escenarios de calidad y open issues | I1, refinado E1, E2 y E3 |
| [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md) | Drivers Drv-01..Drv-15, prioridades, riesgos over/under-engineering | E1, E2, E3 |
| [Architectural Decisions](../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md) | AD-001..AD-016, VP-001..VP-006, EP-001..EP-009 | E1, E2, E3 |
| [Architectural Analysis History](../02%20Requirements/Architectural%20Analysis/History) | Bloques FURPS+ por iteracion (E1, E2, E3) | E1, E2, E3 |
| [Technical memos](../02%20Requirements/Technical%20memos) | 3 memos heredados + 3 E1 + 3 E2 + 3 E3 (dominio, placeholders, binding, atomicidad, contencion, sesion, seleccion, cierre inception, bootstrap, active-step, recovery, construccion) | I1, E1, E2, E3 |
| [Domain Model](../01%20Business%20Modeling/Domain%20Model.md), [Domain Semantics](../01%20Business%20Modeling/Domain%20Semantics.md), [Domain Invariants](../01%20Business%20Modeling/Domain%20Invariants.md) | Lenguaje comun e invariantes I1-I35 | E1, E2, E3 |
| [SSDs](../02%20Requirements/SSDs) y [Operation Contracts](../02%20Requirements/Operation%20Contracts) | 10 SSD; 10 ficheros de contratos (46 postcondiciones E1 + 44 E2 + 33 E3; 7 TBD EP-005) | E1, E2, E3 |
| [Logical View package diagram](Logical%20View/elvenforge.packageDiagram.plantuml), diagramas de capa, 9 class diagrams y 24 DSD; [E1 Transition Map](Logical%20View/01%20E1%20domain-to-design-transition.md), [E2 Transition Map](Logical%20View/02%20E2%20domain-to-design-transition.md) y [E3 Transition Map](Logical%20View/03%20E3%20domain-to-design-transition.md) | Paquetes, clases, escenarios y asignacion de postcondiciones | E1, E2, E3 |
| [Use Case Realizations](Use%20Case%20Realization) | 6 UCR (UC11, UC06, UC08, UC02, UC07, UC09) con 85/85 postcondiciones verificadas | E1, E2, E3 |
| [E1 Plan](../08%20Project%20Management/01%20E1%20Plan.md), [E2 Plan](../08%20Project%20Management/02%20E2%20Plan.md) y [E3 Plan](../08%20Project%20Management/03%20E3%20Plan.md) | Alcance, tailoring y criterios de salida | E1, E2, E3 |

## 1. Scope and Architecture Drivers

### Current scope (E3)

- S1 UC04 Ejecutar una iteración de construcción: slice de analisis con SSD y contratos; manifiesto, contratos de paso y verificacion de iteracion TBD por EP-005; sin DSD/UCR.
- S2 UC07 Recuperar el contexto de trabajo: caso full con SSD, contratos, DSD y UCR.
- S3 UC09 Resolver el paso actual: caso full con SSD, contratos, DSD y UCR.
- Baseline E1+E2 vigente: E1 S1-S4 (UC11, UC06, UC10, UC03) y E2 S1-S3 (UC08, UC02, UC01). Cobertura actual 10/18 UCs; los 8 UCs restantes (UC05, UC12, UC13, UC14, UC15, UC16, UC17, UC18) quedan diferidos a E4+.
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

## 2. Significant Decisions and Rationale

Las decisiones `D##` viven en [Design Decisions](Architecture/Design%20Decisions.md) con iteracion, estado, supersesion y mapeo a `AD-##`. Este documento no las repite.

| View | Decisions vigentes |
| :--- | :--- |
| Use Case / Process | D02, D04, D05, D07, D13, D14, D15, D16, D17, D18 |
| Logical / Development | D01, D03, D06, D08, D10, D11, D12, D16, D17, D18 |
| Presentation | D06, D10 |
| Physical / Data | D07, D08, D09, D17 |

## 3. Architecture Overview

### Processing elements

- `elvenforge.orchestration`: `PhaseDriver` coordina el cursor de iteracion, el avance de paso, la escritura de artefactos, el cierre, `resolveCurrentStep` y (NEW in E3) `recoverContext`, `loadStepContract` y las operaciones de construccion TBD (`startConstructionIteration`, `verifyConstructionStep`, `closeConstructionIteration`); `elvenforge.orchestration.agent` aporta las reglas globales.
- `elvenforge.execution`: `DomainPaths` resuelve dominio, router, `artifacts_root`, rutas, registro/consulta/seleccion/resolucion de dominios y (NEW in E3) `resolveActiveDomain(domain)`; `SessionPin` conserva el pin de sesion; `ApprovalRegistry` normaliza tokens, comprueba orden y registra aprobaciones; `CheckEngine` evalua checks declarados; `ArtifactIndex` construye el indice derivado opcional y ejecuta `verifyBatch`; paridad y docs completan la capa. Runtime stdlib Python 3.
- `elvenforge.method`: manifiestos `FlowManifest` (pasos, gates, checks, presupuestos), contratos de paso (`StepContractDocument`), rubricas, contratos y skills; construccion no tiene manifiesto ni contratos en v1 (EP-005).
- `elvenforge.storage`: `SchemaCatalog` con esquema activo y semilla espejo; registros de convenciones (`StateDocument`, `ApprovalRecord`, `ArtifactRecord`, `JournalRecord`, `JournalIndex`, `ArtifactIndex` derivado en execution, `LedgerDocument`); `StateDocument` amplia en E3 la memoria de trabajo (`pendingSteps`, `lastApprovedStep`, `summary`) y sus lecturas.
- `elvenforge.adapters`: `AdapterSurface` del adaptador (referencia OpenCode); el pin de dominio por sesion se apoya en `SessionPin` (`execution.paths`).

### Data elements

- `state.yaml` por dominio: fase, iteracion, estado, cursor de pasos, `current_step`, `pending_steps`, `lastApprovedStep`, `approved_steps`, `summary`, aprobaciones y registros de artefactos; sin historia. `pendingSteps`/`lastApprovedStep`/`summary` son la memoria de trabajo E3 (I30, I34).
- Router (`openspec/config.yaml`) y configuracion por dominio (`config.yaml`, con `schema` y `artifacts_root`); un pin por sesion en `.atl/sessions/<session-id>.domain`.
- `journal/{iteration}/notes`: notas append-only de paso/artefacto; `index.json` derivado de las notas, reconstruible si falta (I14, I35).
- Ledger de iteraciones por dominio (`LedgerDocument`): estado, fechas, fiabilidad y calibracion.
- Esquema activo (`schema.yaml`, plantillas, instrucciones, state template) y su semilla espejo, byte-identicos salvo EOL/BOM (I21).
- Artefactos persistidos master-only bajo `{artifacts_root}/{path}`, un unico path por iteracion (I16); `ArtifactIndex` derivado y opcional (VP-006, I35).

### Connectors

- CLI -> adaptador -> `PhaseDriver`/`DomainPaths`; `gate.py` registra aprobaciones en el estado; `validate_step.py` evalua manifiestos de checks; el sistema de ficheros recibe estado, journal y artefactos; git submodule distribuye el metodo. Sin red ni base de datos.
- E3 anade el flujo adaptador -> `PhaseDriver.recoverContext`/`resolveCurrentStep` sobre `DomainPaths`, `StateDocument` y `JournalIndex`; `ArtifactIndex` es opcional y no bloquea la recuperacion.
- Diagramas autoritativos: [package diagram raiz](Logical%20View/elvenforge.packageDiagram.plantuml) y sus diagramas de capa; los flujos viven en Process Views. Este documento no incrusta diagramas.

## 4. 4+1 Views

### 4.1 Use Case View

**Intent:** describir los escenarios que ejercitan la arquitectura y su trazabilidad a diseno. **Scope:** E1 S1-S4 (UC11, UC06, UC10, UC03) + E2 S1-S3 (UC08, UC02, UC01) + E3 S1-S3 (UC04, UC07, UC09).

**Main diagram(s):** [SSD UC11](../02%20Requirements/SSDs/SSD%20UC11%20Persistir%20los%20artefactos%20aprobados.md), [SSD UC06](../02%20Requirements/SSDs/SSD%20UC06%20Aprobar%20un%20paso%20del%20flujo.md), [SSD UC10](../02%20Requirements/SSDs/SSD%20UC10%20Validar%20un%20artefacto.md), [SSD UC03](../02%20Requirements/SSDs/SSD%20UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md), [SSD UC08](../02%20Requirements/SSDs/SSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md), [SSD UC02](../02%20Requirements/SSDs/SSD%20UC02%20Ejecutar%20la%20fase%20de%20inception.md), [SSD UC01](../02%20Requirements/SSDs/SSD%20UC01%20Iniciar%20un%20proyecto%20UP.md), [SSD UC04](../02%20Requirements/SSDs/SSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md), [SSD UC07](../02%20Requirements/SSDs/SSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md), [SSD UC09](../02%20Requirements/SSDs/SSD%20UC09%20Resolver%20el%20paso%20actual.md); [UCR UC11](Use%20Case%20Realization/UCR%20UC11%20Persistir%20los%20artefactos%20aprobados.md), [UCR UC06](Use%20Case%20Realization/UCR%20UC06%20Aprobar%20un%20paso%20del%20flujo.md), [UCR UC08](Use%20Case%20Realization/UCR%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md), [UCR UC02](Use%20Case%20Realization/UCR%20UC02%20Ejecutar%20la%20fase%20de%20inception.md), [UCR UC07](Use%20Case%20Realization/UCR%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md), [UCR UC09](Use%20Case%20Realization/UCR%20UC09%20Resolver%20el%20paso%20actual.md); [E1 Transition Map](Logical%20View/01%20E1%20domain-to-design-transition.md), [E2 Transition Map](Logical%20View/02%20E2%20domain-to-design-transition.md) y [E3 Transition Map](Logical%20View/03%20E3%20domain-to-design-transition.md).

**Key constraints:** invariantes I1-I35; 123 postcondiciones trazadas en mapas de transicion (E1 46 + E2 44 + E3 33: 26 Assigned y 7 TBD por EP-005); 85/85 postcondiciones verificadas en UCR (E1 31/31 + E2 33/33 + E3 21/21); UC10, UC03, UC01 y UC04 quedan como slices sin UCR; cobertura actual 10/18 UCs, 8 diferidos a E4+; la validacion no muta estado, aprobar no persiste y persistir solo escribe artefactos aprobados.

**Decisions and rationale:** D02, D04, D05, D07, D13, D14, D15, D16, D17, D18.

### 4.2 Logical View

**Main diagram(s):** [elvenforge.packageDiagram](Logical%20View/elvenforge.packageDiagram.plantuml); capas [adapters](Logical%20View/elvenforge.adapters.packageDiagram.plantuml), [orchestration](Logical%20View/elvenforge.orchestration.packageDiagram.plantuml), [execution](Logical%20View/elvenforge.execution.packageDiagram.plantuml), [method](Logical%20View/elvenforge.method.packageDiagram.plantuml), [storage](Logical%20View/elvenforge.storage.packageDiagram.plantuml). Clases: [orchestration.phases](Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml), [execution.paths](Logical%20View/elvenforge.execution.paths.classDiagram.plantuml), [execution.gates](Logical%20View/elvenforge.execution.gates.classDiagram.plantuml), [execution.indexing](Logical%20View/elvenforge.execution.indexing.classDiagram.plantuml), [execution.validation](Logical%20View/elvenforge.execution.validation.classDiagram.plantuml), [storage.conventions](Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml), [storage.schema](Logical%20View/elvenforge.storage.schema.classDiagram.plantuml), [method.flows](Logical%20View/elvenforge.method.flows.classDiagram.plantuml), [method.contracts](Logical%20View/elvenforge.method.contracts.classDiagram.plantuml). DSD (24: 8 E1 + 9 E2 + 7 E3) y transiciones en `03 Design/Logical View/`; mapas de transicion: [E1](Logical%20View/01%20E1%20domain-to-design-transition.md), [E2](Logical%20View/02%20E2%20domain-to-design-transition.md) y [E3](Logical%20View/03%20E3%20domain-to-design-transition.md).

**Key constraints:** dependencias solo hacia dentro y sin ciclos; registro de convenciones unico en `storage.conventions`; E3 mantiene 21 clasificadores en 9 class diagrams y 6 package diagrams revisados a E3, sin paquetes nuevos, y anade la arista `orchestration.phases ..> execution.indexing` para `ArtifactIndex` opcional; las operaciones nuevas sobre tipos existentes estan marcadas `NEW in E3` y registradas en la seccion 7 del mapa E3 (14 operaciones); DSD E3: UC07 S1-S4 y UC09 S1-S3; UC04 slice sin DSD/UCR; `design-consistency.ps1` errors=0 warnings=0 dcds=21 dsds=24.

**Decisions and rationale:** D01, D03, D06, D08, D10, D11, D12, D13, D15, D16, D17, D18.

### 4.3 Development View

**Main diagram(s):** diagramas de capa de la seccion 4.2; sin diagrama de build. Scripts en `scripts/` y skills en `.agents/skills/`.

**Key constraints:** runtime solo stdlib (D10); manifiestos y checks declarativos (D06, D11); paridad seed-host con `check_parity.py check_schema_mirror` (D12); sin codigo nuevo en E3; documentacion de validacion con `design-consistency.ps1` (0 errores, 0 avisos, 21 clasificadores, 24 DSD), PlantUML `-checkonly`, export 39/39 SVG y `validate_step`.

**Decisions and rationale:** D06, D10, D11, D12.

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

**Key constraints / rules:** un gate invalido o fuera de orden no escribe y la aprobacion repetida es idempotente (I1-I5); validar separa errores de avisos y no muta estado (I18-I20); persistir exige ruta resoluble, deja el fallido en `approved` y reporta lote incompleto (I11, I12); un dominio no registrado o sin schema activo no se resuelve (I26, I27); seleccion ambigua o pin de sesion desconocido fallan sin fallback (I25); inception cierra solo con lote persistido y verificado (I28); bootstrap registra dominio, seed y estado inicial antes del primer paso (I29); resolucion del paso activo solo carga el contrato activo y es read-only (I6, I30); recovery es read-only, tolera indices derivados ausentes y falla sin leer memoria ajena si el dominio es ambiguo o el pin desconocido (I13, I14, I32-I35); construccion sin manifiesto/contratos responde `constructionNotAvailable` sin efectos (I31, EP-005).

**Decisions and rationale:** D02, D04, D05, D07, D08, D11, D13, D14, D15, D16, D17, D18.

### 4.5 Physical View

**Main diagram(s):** sin diagrama de despliegue en E3 (Deployment View `not_started`); vision fisica textual.

**Key constraints:** ejecucion local-first; `.agents` como submodulo git; dominio activo en `.agents/openspec/artifacts/elven-forge/`; pins de sesion en `.atl/sessions/`; SVGs exportados y versionados en `.agents/out/openspec/artifacts/elven-forge/` (39 SVGs en E3); `out/` del host conserva solo exports del dominio host; soporta Windows y Linux con rutas con espacios y acentos; sin red ni base de datos; contencion de rutas aun no aplicada (EP-001).

**Decisions and rationale:** D01, D02, D10, D12, D15, D17.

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
| MVC web UI | Elven-Forge no tiene UI | No aplica en E3 | Rejected | Metodo headless; el limite de presentacion es el adaptador (D10) |

## 6. MVC and Presentation Architecture

Elven-Forge es un metodo headless sin UI grafica: no hay capa View ni framework de presentacion. El limite de presentacion es `AdapterSurface` (adaptador de referencia OpenCode), que mapea comandos, skills y subagentes a la orquestacion y fija el pin de dominio de la sesion sin asumir reglas del dominio. En E2 la seleccion de dominio y el bootstrap de proyecto se exponen a traves del adaptador sin anadir UI ni mover reglas de dominio. En E3 la recuperacion de contexto y la resolucion del paso actual se exponen tambien a traves del adaptador sin anadir UI ni mover reglas de dominio. El Modelo son los registros de estado, journal, esquema, indices derivados y ledger; el Controller es `PhaseDriver` como unico coordinador. Los flujos concretos no se repiten aqui; ver Process Views en 4.4. Decisiones aplicables: D10, D13, D15, D16, D17, D18 (AD-007, AD-011, AD-013, AD-014, AD-015, AD-016).

## 7. Package Principles and Dependency Governance

**Package principles:** alta cohesion por capa; bajo acoplamiento via manifiestos y registros; dependencias aciclicas; dependencias estables hacia dentro (storage es la capa interna); extension open-closed mediante manifiestos declarativos (D06, D11); Information Expert en `DomainPaths` para rutas/dominio y en `PhaseDriver` para el ciclo de vida de persistencia.

**Allowed dependency directions**

| From | Allowed to | Evidence |
| :--- | :--- | :--- |
| `elvenforge.adapters` | `elvenforge.orchestration` | `elvenforge.adapters.packageDiagram` |
| `elvenforge.orchestration` | `execution` (incluido `execution.indexing` en E3), `method`, `storage` | `elvenforge.orchestration.packageDiagram` (revision E3) y diagrama raiz |
| `elvenforge.execution` | `method`, `storage` (`storage.schema` y `storage.conventions`) | `elvenforge.execution.packageDiagram` (revision E2) |
| `elvenforge.method` | `storage` | `elvenforge.method.packageDiagram` |
| `elvenforge.storage` | ninguna capa externa (`conventions -> schema` interno) | `elvenforge.storage.packageDiagram` |

**Dependency gaps resolved through E3:** E2 declared `execution.gates`, `execution.validation` and `execution.indexing` dependencies on `storage.conventions`; E3 adds `orchestration.phases -> execution.indexing` for optional `ArtifactIndex` during recovery. No package is added in E3; both changes point inward and preserve acyclicity.

**Forbidden dependencies:** cualquier arista contra la direccion hacia dentro o que forme ciclo: `storage ->` otra capa, `method -> execution/orchestration/adapters`, `execution -> orchestration/adapters`, `orchestration -> adapters`, y cualquier import entre subsistemas hermanos no listado arriba.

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


## 9. Risks, Trade-offs, and Technical Debt

- **EP-001 path containment no aplicada (riesgo abierto):** la ruta resuelta no se verifica bajo `artifacts_root` antes de escribir; mitigacion: AD-002 prohibe inventar rutas; diferido a E4+.
- **EP-002 placeholders por instancia (deuda):** `--file` explicito hasta ampliar la gramatica de placeholders desde el estado; diferido a E4+.
- **EP-003 estado sin validacion estructural (riesgo):** claves duplicadas se leen last-one-wins; el parser lee solo campos conocidos; diferido a E4+.
- **EP-004 hashes agregados de lote (trade-off/deuda):** la aprobacion batch mantiene `draft_hash: null`; la evidencia es el journal y los hashes cuando existen (AD-010, D09); diferido a E4+.
- **EP-005 manifiestos de construccion/transicion (deuda):** ausentes; UC04 slice documenta la frontera `constructionNotAvailable` y mantiene 7 postcondiciones TBD hasta definir manifiesto, contratos y verificacion de iteracion; target construction phase.
- **EP-006 atomicidad estricta de lote (trade-off):** sin rollback; se acepta persistencia idempotente con reporte de lote incompleto y reintento dirigido (D07, D14).
- **EP-007 validacion estructural del router (riesgo abierto):** entradas duplicadas o config malformada no se validan estructuralmente; mitigacion parcial: entrada unica y schema activo obligatorios en el alta (D13, I26, I27); diferido a E4+.
- **EP-008 perfiles de deteccion de stack (deuda):** la deteccion cubre perfiles conocidos; un stack no detectado rechaza sin escrituras parciales (D15); ampliar perfiles en E4+.
- **EP-009 helper ejecutable de recuperacion/resolucion (deuda):** recovery y resolucion del paso activo son procedimiento del orquestador; no hay script ejecutable; diferido a E4+ step 7 (AD-015).
- **8 UCs diferidos tras el alcance de E3 (riesgo de cobertura):** UC05, UC12, UC13, UC14, UC15, UC16, UC17, UC18; E4+ debe cubrirlos para alcanzar 18/18 antes del cierre de fase.
- **Glossary ausente (deuda):** los UCR apoyan los terminos en Domain Model/Semantics; crear Glossary on demand (paso 0).
- **Pasos 8, 9A y 9B sin checks declarados (deuda de proceso):** validacion manual y `design-consistency.ps1`; declarar checks en una revision posterior.
- **Metrics baseline ausente (open issue):** la auditoria de flujo del paso 18 debe fijar la linea base.
- **Deployment View no iniciada (alcance):** la vista fisica es solo textual en E3.
- **Arista `orchestration.phases ..> execution.indexing` documentada en E3:** el diagrama de capa E3 ya la incluye para `ArtifactIndex` opcional; arista hacia dentro y sin ciclo.

## 10. Validation and Evolution Plan

- Validacion del paso 13 con `validate_step --phase elaboration --step 13`: headings y patrones del SW Architecture Document, headings/columnas/registro/enlaces de Design Decisions (D01-D18), perfiles de carpeta de Process Views (10 ficheros: 4 E1 + 3 E2 + 3 E3, 1 PlantUML por flujo) y Architecture Delta (E1, E2 y E3, titulo, secciones, sin PlantUML).
- Los bloques PlantUML de los process views E3 se comprueban con `plantuml.jar -checkonly` (3/3 E3; 10/10 total); la vista logica se valida con `design-consistency.ps1` (0 errores, 0 avisos, 21 clasificadores, 24 DSD); `export-plantuml-svg.ps1` exporto 39/39 SVG con 0 fallos en `.agents/out/openspec/artifacts/elven-forge/`; los UCR UC07/UC09 resuelven 33/33 imagenes y 21/21 postcondiciones; `validate_step --step 10` ok en ambos.
- Evolucion: E4+ cubre los 8 UCs restantes (UC05, UC12, UC13, UC14, UC15, UC16, UC17, UC18) para alcanzar 18/18 y solicitar el cierre de fase (paso 19); abordar EP-001..EP-009; crear Glossary bajo demanda; declarar checks para pasos 8/9A/9B; producir Deployment View y baseline de metricas en fases posteriores.
- La evidencia por iteracion vive solo en `Deltas/E1 Architecture Delta.md`, `Deltas/E2 Architecture Delta.md` y `Deltas/E3 Architecture Delta.md`; este documento es estado actual y nunca anade secciones `E##`.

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


## Validation Checklist

- [x] The 4+1 views describe the current state of E3
- [x] Decisions live only in `Design Decisions.md`
- [x] Process flows live only in `Process Views/`
- [x] Per-iteration evidence lives only in `Deltas/E1 Architecture Delta.md`, `Deltas/E2 Architecture Delta.md` and `Deltas/E3 Architecture Delta.md`
- [x] Sources are a compact table, not a per-iteration link dump
- [x] No section is appended per iteration
- [x] Every open decision or gap is recorded as risk/technical debt
