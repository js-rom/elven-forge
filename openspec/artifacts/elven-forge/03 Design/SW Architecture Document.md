# SW Architecture Document - Elaboration E1

> Documentacion 4+1 del estado actual de Elven-Forge. Las decisiones viven en `Design Decisions.md`, los flujos en `Process Views/` y la evidencia por iteracion en `Deltas/`. Este documento nunca acumula secciones por iteracion.

- [Design Decisions](Architecture/Design%20Decisions.md)
- [Process Views](Architecture/Process%20Views)
- [Architecture Deltas](Architecture/Deltas)
- [E1 Architecture Delta](Architecture/Deltas/E1%20Architecture%20Delta.md)
- [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)
- [Architectural Decisions](../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md)

## Sources

| Source | What it provides | Iteration |
| :--- | :--- | :--- |
| [Vision and Business Case](../02%20Requirements/vision.md) | Alcance del producto, stakeholders y criterios de exito | I1 |
| [Use Case Model](../02%20Requirements/Use%20Case%20Model.md) | 18 casos de uso y seleccion del ranking S1-S4 | I1 |
| [Supplementary Specification](../02%20Requirements/supplementary-specification.md) | Factores FURPS+, escenarios de calidad y open issues | I1, refinado E1 |
| [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md) | Drivers Drv-01..Drv-09, prioridades, riesgos over/under-engineering | E1 |
| [Architectural Decisions](../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md) | AD-001..AD-010, VP-001..VP-004, EP-001..EP-006 | E1 |
| [Technical memos](../02%20Requirements/Technical%20memos) | 3 memos heredados + 3 nuevos (resolucion de dominio, placeholders, binding de aprobacion, atomicidad, contencion, sesion) | I1, E1 |
| [Domain Model](../01%20Business%20Modeling/Domain%20Model.md), [Domain Semantics](../01%20Business%20Modeling/Domain%20Semantics.md), [Domain Invariants](../01%20Business%20Modeling/Domain%20Invariants.md) | Lenguaje comun e invariantes I1-I24 | E1 |
| [SSDs](../02%20Requirements/SSDs) y [Operation Contracts](../02%20Requirements/Operation%20Contracts) | 4 SSD, 13 contratos, 46 postcondiciones | E1 |
| [Logical View package diagram](Logical%20View/elvenforge.packageDiagram.plantuml), diagramas de capa, clases y 8 DSD; [Domain-to-Design Transition Map](Logical%20View/01%20E1%20domain-to-design-transition.md) | Paquetes, clases, escenarios y asignacion de postcondiciones | E1 |
| [Use Case Realizations](Use%20Case%20Realization) | UCR UC11 y UC06 con 31/31 postcondiciones verificadas | E1 |
| [E1 Plan](../08%20Project%20Management/01%20E1%20Plan.md) | Alcance, tailoring y criterios de salida | E1 |

## 1. Scope and Architecture Drivers

### Current scope (E1)

- S1 UC11 Persistir los artefactos aprobados: caso full con SSD, contratos, DSD y UCR.
- S2 UC06 Aprobar un paso del flujo: caso full con SSD, contratos, DSD y UCR.
- S3 UC10 Validar un artefacto: slice de analisis con SSD y contratos; sin DSD/UCR.
- S4 UC03 Ejecutar una iteracion de elaboracion: slice de analisis con SSD y contratos; sin DSD/UCR.
- Tailoring: pasos 5-6, 11, 12, 14A-14D y 15-16 fuera del alcance de E1; la arquitectura se recupera de la implementacion existente sin introducir codigo de produccion.

### Key drivers

- **Drv-01 integridad del estado (R-01):** gate y aprobacion deben dejar una sola entrada y rechazar tokens fuera de orden sin escribir.
- **Drv-02 resolucion determinista de rutas (Sec-01):** toda ruta de artefacto sale del esquema activo; un placeholder sin valor falla explicitamente y nunca se inventa una ruta.
- **Drv-03 persistencia sin perdida (R-02):** un fallo de escritura deja el artefacto fallido en `approved`, reporta lote incompleto y el reintento solo escribe los pendientes.
- **Drv-04 evidencia y auditabilidad (F-01):** cada aprobacion registra fase, paso, token canonico y fecha, con hashes cuando existen; cada paso persistido deja JournalEntry.
- **Drv-05 paridad seed-host (S-01):** semilla y host son identicos salvo EOL/BOM; cualquier diferencia de contenido falla la paridad.
- **Drv-06 portabilidad sin dependencias (S-03/S-04):** runtime solo con libreria estandar de Python 3; un CLI nuevo se soporta con un adaptador.
- **Drv-07 economia de contexto (P-01/P-02):** el orquestador carga solo el contrato del paso actual y la validacion de un paso queda bajo 2 s en un dominio de 44 artefactos.
- **Drv-08 sesiones aisladas (R-04/U-03):** dos sesiones con dominios activos distintos resuelven cada una su dominio sin `--domain`; un pin desconocido falla ruidosamente.
- **Drv-09 extensibilidad (S-02):** anadir paso, skill o rubrica toca solo contratos y manifiestos; la paridad confirma alineacion.

## 2. Significant Decisions and Rationale

Las decisiones `D##` viven en [Design Decisions](Architecture/Design%20Decisions.md) con iteracion, estado, supersesion y mapeo a `AD-##`. Este documento no las repite.

| View | Decisions vigentes |
| :--- | :--- |
| Use Case / Process | D02, D04, D05, D07 |
| Logical / Development | D01, D03, D06, D08, D10, D11, D12 |
| Presentation | D06, D10 |
| Physical / Data | D07, D08, D09 |

## 3. Architecture Overview

### Processing elements

- `elvenforge.orchestration`: `PhaseDriver` coordina el cursor de iteracion, el avance de paso, la escritura de artefactos y el cierre; `elvenforge.orchestration.agent` aporta las reglas globales.
- `elvenforge.execution`: `DomainPaths` resuelve dominio, `artifacts_root` y ruta de artefacto; `ApprovalRegistry` normaliza tokens, comprueba orden y registra aprobaciones; `CheckEngine` evalua los checks declarados; `ArtifactIndex` construye el indice derivado y ejecuta `verifyBatch`; scripts de paridad y docs completan la capa. Runtime solo stdlib Python 3.
- `elvenforge.method`: manifiestos `FlowManifest` (pasos, gates, checks, presupuestos), contratos de paso (`StepContractDocument`), rubricas, contratos y skills.
- `elvenforge.storage`: `SchemaCatalog` con el esquema activo y la semilla espejo; registros de convenciones (`StateDocument`, `ApprovalRecord`, `ArtifactRecord`, `JournalRecord`, `JournalIndex`, `LedgerDocument`).
- `elvenforge.adapters`: `AdapterSurface` del adaptador (referencia OpenCode) y `SessionPin` para el pin de dominio por sesion.

### Data elements

- `state.yaml` por dominio: fase, iteracion, estado, cursor de pasos, aprobaciones y registros de artefactos; sin historia.
- `journal/{iteration}/notes`: notas append-only de paso/artefacto; `index.json` derivado de las notas.
- Ledger de iteraciones por dominio (`LedgerDocument`): estado, fechas, fiabilidad y calibracion.
- Esquema activo (`schema.yaml`, plantillas, instrucciones, state template) y su semilla espejo, byte-identicos salvo EOL/BOM (I21).
- Artefactos persistidos master-only bajo `{artifacts_root}/{path}`, un unico path por iteracion (I16).

### Connectors

- CLI -> adaptador -> `PhaseDriver`; `gate.py` registra aprobaciones en el estado; `validate_step.py` evalua manifiestos de checks; el sistema de ficheros recibe estado, journal y artefactos; git submodule distribuye el metodo. Sin red ni base de datos.
- Diagramas autoritativos: [package diagram raiz](Logical%20View/elvenforge.packageDiagram.plantuml) y sus diagramas de capa; los flujos viven en Process Views. Este documento no incrusta diagramas.

## 4. 4+1 Views

### 4.1 Use Case View

**Intent:** describir los escenarios que ejercitan la arquitectura y su trazabilidad a diseno. **Scope:** S1-S4 (UC11, UC06, UC10, UC03).

**Main diagram(s):** [SSD UC11](../02%20Requirements/SSDs/SSD%20UC11%20Persistir%20los%20artefactos%20aprobados.md), [SSD UC06](../02%20Requirements/SSDs/SSD%20UC06%20Aprobar%20un%20paso%20del%20flujo.md), [SSD UC10](../02%20Requirements/SSDs/SSD%20UC10%20Validar%20un%20artefacto.md), [SSD UC03](../02%20Requirements/SSDs/SSD%20UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md); [UCR UC11](Use%20Case%20Realization/UCR%20UC11%20Persistir%20los%20artefactos%20aprobados.md), [UCR UC06](Use%20Case%20Realization/UCR%20UC06%20Aprobar%20un%20paso%20del%20flujo.md); [Domain-to-Design Transition Map](Logical%20View/01%20E1%20domain-to-design-transition.md).

**Key constraints:** invariantes I1-I24; 46/46 postcondiciones asignadas en el mapa 9A; 31/31 postcondiciones verificadas en los UCR de UC11 y UC06 (S3/S4 quedan en SSD y contratos); la validacion no muta estado, aprobar no persiste y persistir solo escribe artefactos aprobados.

**Decisions and rationale:** D02, D04, D05, D07.

### 4.2 Logical View

**Main diagram(s):** [elvenforge.packageDiagram](Logical%20View/elvenforge.packageDiagram.plantuml); capas [adapters](Logical%20View/elvenforge.adapters.packageDiagram.plantuml), [orchestration](Logical%20View/elvenforge.orchestration.packageDiagram.plantuml), [execution](Logical%20View/elvenforge.execution.packageDiagram.plantuml), [method](Logical%20View/elvenforge.method.packageDiagram.plantuml), [storage](Logical%20View/elvenforge.storage.packageDiagram.plantuml). Clases: [orchestration.phases](Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml), [execution.paths](Logical%20View/elvenforge.execution.paths.classDiagram.plantuml), [execution.gates](Logical%20View/elvenforge.execution.gates.classDiagram.plantuml), [execution.indexing](Logical%20View/elvenforge.execution.indexing.classDiagram.plantuml), [storage.conventions](Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml), [storage.schema](Logical%20View/elvenforge.storage.schema.classDiagram.plantuml), [method.flows](Logical%20View/elvenforge.method.flows.classDiagram.plantuml), [method.contracts](Logical%20View/elvenforge.method.contracts.classDiagram.plantuml). DSD: [UC11 Persistir los artefactos aprobados - S1](Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S1.sequenceDiagram.plantuml), [UC11 Persistir los artefactos aprobados - S2](Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S2.sequenceDiagram.plantuml), [UC11 Persistir los artefactos aprobados - S3](Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S3.sequenceDiagram.plantuml), [UC11 Persistir los artefactos aprobados - S4](Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S4.sequenceDiagram.plantuml), [UC06 Aprobar un paso del flujo - S1](Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S1.sequenceDiagram.plantuml), [UC06 Aprobar un paso del flujo - S2](Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S2.sequenceDiagram.plantuml), [UC06 Aprobar un paso del flujo - S3](Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S3.sequenceDiagram.plantuml), [UC06 Aprobar un paso del flujo - S4](Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S4.sequenceDiagram.plantuml). Mapa de transicion: [01 E1 domain-to-design-transition](Logical%20View/01%20E1%20domain-to-design-transition.md).

**Key constraints:** dependencias solo hacia dentro y sin ciclos; registro de convenciones unico en `storage.conventions`; los DSD y clases de UC11/UC06 detallan escenarios; S3/S4 no tienen DSD ni UCR.

**Decisions and rationale:** D01, D03, D06, D08, D10, D11, D12. Brecha de diagrama: la capa `execution` dibuja solo la dependencia a `storage.schema`; la arista `execution.* ..> storage.conventions` usada por clases y DSD esta permitida por la regla R1 y se consolida en la seccion 7 como deuda de documentacion.

### 4.3 Development View

**Main diagram(s):** diagramas de capa de la seccion 4.2; sin diagrama de build. Scripts en `scripts/` y skills en `.agents/skills/`.

**Key constraints:** runtime solo stdlib (D10); manifiestos y checks declarativos (D06, D11); paridad seed-host con `check_parity.py check_schema_mirror` (D12); el repositorio distribuye el metodo como submodulo git; `build_docs.py` mantiene la documentacion de uso.

**Decisions and rationale:** D06, D10, D11, D12.

### 4.4 Process View

**Main diagram(s):**

| Scenario | Flow | Iteration |
| :--- | :--- | :--- |
| UC11 Persistir los artefactos aprobados | [Artifact Persistence Process View](Architecture/Process%20Views/Artifact%20Persistence.md) | E1 |
| UC06 Aprobar un paso del flujo | [Gate Approval Process View](Architecture/Process%20Views/Gate%20Approval.md) | E1 |
| UC10 Validar un artefacto | [Artifact Validation Process View](Architecture/Process%20Views/Artifact%20Validation.md) | E1 |
| UC03 Ejecutar una iteracion de elaboracion | [Iteration Execution Process View](Architecture/Process%20Views/Iteration%20Execution.md) | E1 |

**Key constraints / rules:** un gate invalido o fuera de orden no escribe y la aprobacion repetida es idempotente (I1-I5); validar separa errores de avisos y no muta estado (I18-I20); persistir exige ruta resoluble, deja el fallido en `approved` y reporta lote incompleto (I11, I12); aprobar no persiste ni cambia el status de artefactos; el cierre de iteracion no se reabre (I7, I8, I13).

**Decisions and rationale:** D02, D04, D05, D07, D08, D11.

### 4.5 Physical View

**Main diagram(s):** sin diagrama de despliegue en E1 (Deployment View `not_started`); vision fisica textual.

**Key constraints:** ejecucion local-first; `.agents` como submodulo git; dominio activo en `.agents/openspec/artifacts/elven-forge/`; pins de sesion en `.atl/sessions/`; `out/` del workspace host contiene SVGs y docs exportados sin versionar en el submodulo; soporta Windows y Linux con rutas con espacios y acentos; sin red ni base de datos; contencion de rutas aun no aplicada (EP-001).

**Decisions and rationale:** D01, D02, D10, D12.

## 5. Style and Pattern Decisions

| Style / Pattern | Context fit | Quality impact | Selected / Rejected | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| Layered packages with inward dependencies | adapters -> orchestration -> execution -> method -> storage | Evita ciclos y estabiliza las capas internas | Selected | Refleja la estructura real del codigo y los diagramas de capa (D05, D10) |
| Adapter (gate token) | Alias legacy y subgates frente a token canonico (VP-004) | Conserva lo escrito por el usuario con una gramatica canonica | Selected | `ApprovalRegistry` adapta con la tabla de alias de `FlowManifest` (D04, I2) |
| Chain of Responsibility (domain resolution) | flag > `UP_DOMAIN` > pin de sesion > dominio activo unico | Precedencia predecible y fallo ruidoso | Selected | `DomainPaths` + `SessionPin` + config (D02, AD-009) |
| Strategy (schema location fallback) | Candidatos de esquema host/submodulo/seed | Lookup intercambiable y bajo acoplamiento | Selected | `SchemaCatalog` recorre candidatos; la paridad protege la semilla (D03, D06, D12) |
| State (artifact lifecycle) | not_started, in_progress, approved, persisted, refined | Transiciones explicitas que impiden perdida silenciosa | Selected | `PhaseDriver` y `ArtifactRecord` aplican las transiciones (D05, D07, I12, I16) |
| Declarative manifest-driven engines | Pasos, gates, checks y presupuestos como datos | Extension sin codigo y contexto acotado | Selected | `FlowManifest`, `SchemaCatalog`, `CheckEngine` (D06, D11) |
| Global transaction / rollback manager | Persistencia sobre ficheros git | Eliminaria lotes parciales a coste de portabilidad | Rejected | Persistencia idempotente por artefacto y reintento dirigido (D07, AD-004) |
| Hardcoded per-step validators | Flujo de 20 pasos y extension continua | Barato al inicio, bloquea la extensibilidad | Rejected | Checks declarativos (D11, AD-008) |
| MVC web UI | Elven-Forge no tiene UI | No aplica en E1 | Rejected | Metodo headless; el limite de presentacion es el adaptador (D10) |

## 6. MVC and Presentation Architecture

Elven-Forge es un metodo headless sin UI grafica: no hay capa View ni framework de presentacion. El limite de presentacion es `AdapterSurface` (adaptador de referencia OpenCode), que mapea comandos, skills y subagentes a la orquestacion y fija el pin de dominio de la sesion sin asumir reglas del dominio. El Modelo son los registros de estado, journal, esquema y ledger; el Controller es `PhaseDriver` como unico coordinador. Los flujos concretos no se repiten aqui; ver Process Views en 4.4. Decision aplicable: D10 (AD-007, VP-002).

## 7. Package Principles and Dependency Governance

**Package principles:** alta cohesion por capa; bajo acoplamiento via manifiestos y registros; dependencias aciclicas; dependencias estables hacia dentro (storage es la capa interna); extension open-closed mediante manifiestos declarativos (D06, D11); Information Expert en `DomainPaths` para rutas y en `PhaseDriver` para el ciclo de vida de persistencia.

**Allowed dependency directions**

| From | Allowed to | Evidence |
| :--- | :--- | :--- |
| `elvenforge.adapters` | `elvenforge.orchestration` | `elvenforge.adapters.packageDiagram` |
| `elvenforge.orchestration` | `execution`, `method`, `storage` | `elvenforge.orchestration.packageDiagram` y diagrama raiz |
| `elvenforge.execution` | `method`, `storage` (`storage.schema` y `storage.conventions`) | `elvenforge.execution.packageDiagram` y regla R1 del mapa 9A |
| `elvenforge.method` | `storage` | `elvenforge.method.packageDiagram` |
| `elvenforge.storage` | ninguna capa externa (`conventions -> schema` interno) | `elvenforge.storage.packageDiagram` |

**Flagged diagram gap:** el diagrama detallado `elvenforge.execution.packageDiagram` solo dibuja `execution.* ..> storage.schema`; las clases y los DSD usan `StateDocument`, `JournalRecord`, `JournalIndex`, `LedgerDocument` y `ArtifactRecord` de `storage.conventions`. La arista `execution.* ..> storage.conventions` esta permitida por la regla R1 y es necesaria; se consolida aqui como regla vigente y se registra como deuda documental para la proxima revision de la vista logica (sin redibujar diagramas en este paso).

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

## 9. Risks, Trade-offs, and Technical Debt

- **EP-001 path containment no aplicada (riesgo abierto):** la ruta resuelta no se verifica bajo `artifacts_root` antes de escribir; mitigacion: AD-002 prohibe inventar rutas y EP-001 queda planificado para E2.
- **EP-002 placeholders por instancia (deuda):** `--file` explicito hasta ampliar la gramatica de placeholders desde el estado.
- **EP-003 estado sin validacion estructural (riesgo):** claves duplicadas se leen last-one-wins; el parser lee solo campos conocidos y el defecto de grabacion se corrigio; queda como evolution point.
- **EP-004 hashes agregados de lote (trade-off/deuda):** la aprobacion batch mantiene `draft_hash: null`; la evidencia es el journal y los hashes cuando existen (AD-010, D09).
- **EP-005 manifiestos de construccion/transicion (deuda):** ausentes; se planifican para la siguiente fase.
- **EP-006 atomicidad estricta de lote (trade-off):** sin rollback; se acepta persistencia idempotente con reporte de lote incompleto y reintento dirigido (D07).
- **Arista faltante `execution.* ..> storage.conventions` (deuda documental):** permitida por R1 y usada por clases/DSD; consolidada en la seccion 7; actualizar el diagrama de capa en la proxima revision de la vista logica.
- **Glossary ausente en E1 (deuda):** los UCR apoyan los terminos en Domain Model/Semantics; crear Glossary on demand (paso 0).
- **Pasos 8, 9A y 9B sin checks declarados (deuda de proceso):** validacion manual y `design-consistency.ps1`; declarar checks en una revision posterior.
- **Metrics baseline ausente (open issue):** la auditoria de flujo del paso 18/E2 debe fijar la linea base.
- **Deployment View no iniciada (alcance):** la vista fisica es solo textual en E1.

## 10. Validation and Evolution Plan

- Validacion del paso 13 con `validate_step --phase elaboration --step 13`: headings y patrones del SW Architecture Document, headings/columnas/registro/enlaces de Design Decisions, perfiles de carpeta de Process Views (1 PlantUML por flujo, titulo y secciones) y Architecture Delta (titulo, secciones, sin PlantUML).
- Los bloques PlantUML de los process views se comprueban con `plantuml.jar -checkonly`; la vista logica permanece validada con `design-consistency.ps1` (0 errores, 0 avisos, 8 DSD); `export-plantuml-svg.ps1` exporto 22/22 SVG con 0 fallos en `.agents/out/openspec/artifacts/elven-forge/` y los UCR actualizados resuelven 46/46 imagenes.
- Evolucion: abordar EP-001..EP-006; anadir la arista faltante al diagrama de capa `execution` en la proxima revision de la vista logica; crear Glossary bajo demanda; declarar checks para pasos 8/9A/9B; producir manifiestos de construccion/transicion, Deployment View y baseline de metricas en fases posteriores.
- La evidencia por iteracion vive solo en `Deltas/E1 Architecture Delta.md`; este documento es estado actual y nunca anade secciones `E##`.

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

## Validation Checklist

- [x] The 4+1 views describe the current state of E1
- [x] Decisions live only in `Design Decisions.md`
- [x] Process flows live only in `Process Views/`
- [x] Per-iteration evidence lives only in `Deltas/E1 Architecture Delta.md`
- [x] Sources are a compact table, not a per-iteration link dump
- [x] No section is appended per iteration
- [x] Every open decision or gap is recorded as risk/technical debt
