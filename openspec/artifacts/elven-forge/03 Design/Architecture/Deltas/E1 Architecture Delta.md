# E1 Architecture Delta (Elven-Forge architecture recovery, S1-S4)

> Un fichero por iteracion bajo `Deltas/`. Se crea una vez y nunca se edita en una iteracion posterior. El estado actual vive en el SW Architecture Document; las decisiones en `Design Decisions.md`.

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [Process Views](../Process%20Views)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 | 2026-12-16 | Iteration delta created: scope S1-S4, D01-D12, 4 process views and validation evidence. | js-rom |

## Scope and Architecture Drivers

E1 recupera por ingenieria inversa la arquitectura de Elven-Forge desde la implementacion y la contrasta con los requisitos aprobados. Alcance: S1 UC11 Persistir los artefactos aprobados y S2 UC06 Aprobar un paso del flujo como casos full (SSD, contratos, DSD y UCR); S3 UC10 Validar un artefacto y S4 UC03 Ejecutar una iteracion de elaboracion como slice de analisis (SSD y contratos, sin DSD/UCR). Tailoring del plan E1: pasos 5-6, 11, 12, 14A-14D y 15-16 fuera del alcance; no se introduce codigo de produccion.

Drivers recuperados en [Architectural Analysis](../../../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md): Drv-01 integridad del estado; Drv-02 resolucion determinista de rutas; Drv-03 persistencia sin perdida; Drv-04 evidencia y auditabilidad; Drv-05 paridad seed-host; Drv-06 portabilidad sin dependencias; Drv-07 economia de contexto y coste de validacion; Drv-08 sesiones aisladas con varios dominios activos; Drv-09 extensibilidad del metodo sin codigo.

## Significant Decisions and Rationale

Se anaden D01-D12 en [Design Decisions](../Design%20Decisions.md), que implementan AD-001..AD-010:

| Decision | Title | AD refs |
| :--- | :--- | :--- |
| D01 | Router-based domain location with declared `artifacts_root` | AD-001 |
| D02 | Session-pinned precedence chain for several active domains | AD-009 |
| D03 | Schema-derived deterministic paths, never invented | AD-002 |
| D04 | Separate approval and persistence with canonical, ordered, idempotent gates | AD-003 |
| D05 | PhaseDriver coordinates step advances and artifact writes | AD-003, AD-004 |
| D06 | Declarative manifests and schema catalog with bounded contract loading | AD-008 |
| D07 | Idempotent per-artifact persistence with incomplete batch reporting | AD-004 |
| D08 | Three-level memory: minimal state, append-only journal, derived index | AD-005 |
| D09 | Persisted-name field mapping, embedded evidence and explicit batch hash gap | AD-005, AD-010 |
| D10 | Standard-library-only runtime with adapter-owned CLI portability | AD-007 |
| D11 | Declarative validation contract with explicit errors, warnings and advisory rubrics | AD-008 |
| D12 | Seed/host schema parity enforced on every change | AD-006 |

Sin supersesiones ni retiradas en E1.

## Architecture Overview

### Processing elements

- `elvenforge.orchestration`: `PhaseDriver` coordina el cursor de iteracion, el avance de paso, la escritura de artefactos y el cierre; `agent` concentra reglas de orquestacion.
- `elvenforge.execution`: `DomainPaths` (dominio y rutas), `ApprovalRegistry` (tokens, orden, idempotencia), `CheckEngine` (validacion declarativa), `ArtifactIndex` (`verifyBatch`), paridad y build de docs; scripts solo con libreria estandar de Python 3.
- `elvenforge.method`: manifiestos `FlowManifest` y contratos de paso, rubricas, contratos y skills.
- `elvenforge.storage`: `SchemaCatalog` (esquema activo y semilla espejo) y registros de convenciones.
- `elvenforge.adapters`: superficie CLI del adaptador (referencia OpenCode) y pin de dominio por sesion.

### Data elements

- Por dominio: `state.yaml` (`StateDocument`, `ApprovalRecord`, `ArtifactRecord`), ledger de iteraciones (`LedgerDocument`) y `journal/{iteration}/notes` con `JournalRecord` append-only e `index.json` derivado (`JournalIndex`).
- Esquema activo (`schema.yaml`, plantillas, instrucciones, state template) y su semilla espejo, byte-identicos salvo EOL o BOM (I21).
- Artefactos persistidos master-only bajo `{artifacts_root}/{path}`; sin carpetas por iteracion ni merge de deltas (I16).

### Connectors

- Invocacion CLI -> adaptador -> `PhaseDriver`; `gate.py` registra aprobaciones en el estado; `validate_step.py` evalua manifiestos de checks; el sistema de ficheros recibe estado, journal y artefactos; git submodule distribuye el metodo. Sin red ni base de datos.
- Diagrama de vision general autoritativo: [elvenforge.packageDiagram](../../Logical%20View/elvenforge.packageDiagram.plantuml); diagramas de capa en `03 Design/Logical View/`.

## 4+1 Views

### Use Case View

Se anaden 4 SSDs (UC11, UC06, UC10, UC03), 13 Operation Contracts con 46 postcondiciones asignadas en el mapa de transicion 9A y 2 UCR (UC11 y UC06) con 31/31 postcondiciones verificadas. Los UCR de S1 y S2 referencian DSD y diagramas de clases embebidos como SVG; S3 y S4 quedan en nivel SSD/contratos.

### Logical View

Se anaden 6 diagramas de paquetes (raiz y 5 capas), 8 diagramas de clases y 8 DSD. Vinculos: [package diagram](../../Logical%20View/elvenforge.packageDiagram.plantuml), [domain-to-design transition map](../../Logical%20View/01%20E1%20domain-to-design-transition.md), [UCR UC11](../../Use%20Case%20Realization/UCR%20UC11%20Persistir%20los%20artefactos%20aprobados.md), [UCR UC06](../../Use%20Case%20Realization/UCR%20UC06%20Aprobar%20un%20paso%20del%20flujo.md). Deuda de diagrama: la capa `execution` solo dibuja `..> storage.schema`; la regla R1 y los DSD/clases usan `storage.conventions` (ver Package Principles).

### Development View

Scripts de ejecucion solo stdlib (D10), manifiestos y checks declarativos (D06, D11) y paridad seed-host verificada con `check_parity.py check_schema_mirror` (D12). `build_docs.py` genera la documentacion de uso; el runtime no tiene dependencias externas.

### Process View

Se anaden 4 process views: [Artifact Persistence](../Process%20Views/Artifact%20Persistence.md), [Gate Approval](../Process%20Views/Gate%20Approval.md), [Artifact Validation](../Process%20Views/Artifact%20Validation.md) e [Iteration Execution](../Process%20Views/Iteration%20Execution.md). Cada flujo posee su diagrama PlantUML; el SW Architecture Document los enlaza desde 4.4 y no los repite.

### Physical View

Sin diagrama de despliegue en E1 (Deployment View en estado `not_started`). Estado textual: ejecucion local-first; repositorio con `.agents` como submodulo git; dominio activo bajo `.agents/openspec/artifacts/elven-forge/`; pins de sesion en `.atl/sessions/`; SVGs y docs exportados en `out/` del workspace host (no versionados en el submodulo); Windows y Linux con rutas con espacios y acentos.

## Style and Pattern

Estilo por capas con dependencias hacia dentro; patrones seleccionados para los hotspots con evidencia del modelo de dominio: Adapter (normalizacion de token de gate, D04), Chain of Responsibility (resolucion de dominio por precedencia, D02), Strategy (fallback de esquema, D03/D06), State (ciclo de vida del artefacto, D05/D07) y motores declarativos sobre manifiestos (D06, D11). Rechazados: transaccion global con rollback (D07), validadores hardcodeados por paso (D11) y controlador con logica de presentacion (D10).

## MVC and Presentation Architecture

Delta de presentacion: no hay UI grafica; el limite de presentacion es `AdapterSurface` (adaptador de referencia OpenCode), que mapea comandos, skills y subagentes a la orquestacion y fija el pin de dominio de la sesion sin asumir reglas del dominio. El Modelo son los registros de estado, journal, esquema y ledger; el Controller es `PhaseDriver`. Flujos no repetidos aqui; ver Process Views.

## Package Principles

Principios: alta cohesion por capa, bajo acoplamiento via manifiestos y registros, dependencias aciclicas y estables hacia dentro (storage es la capa interna), extension open-closed por manifiestos declarativos (D06, D11) y Information Expert en `DomainPaths` y `PhaseDriver`.

| From | Allowed to | Evidence |
| :--- | :--- | :--- |
| `elvenforge.adapters` | `elvenforge.orchestration` | `elvenforge.adapters.packageDiagram` |
| `elvenforge.orchestration` | `execution`, `method`, `storage` | `elvenforge.orchestration.packageDiagram` y raiz |
| `elvenforge.execution` | `method`, `storage` (`storage.schema`, `storage.conventions`) | `elvenforge.execution.packageDiagram` y regla R1/9A |
| `elvenforge.method` | `storage` | `elvenforge.method.packageDiagram` |
| `elvenforge.storage` | ninguna capa externa (`conventions -> schema` interno) | `elvenforge.storage.packageDiagram` |

Prohibidas: cualquier arista contra la direccion hacia dentro o que forme ciclo (`storage ->` otra capa, `method -> execution/orchestration/adapters`, `execution -> orchestration/adapters`, `orchestration -> adapters`). Estrategia para romper ciclos: mover el registro compartido a la capa interna (`storage.conventions`), pasar referencias a manifiestos/DTO en lugar de callbacks y referenciar `D##`/`AD-##` en documentacion.

**Brecha de diagrama consolidada:** el diagrama detallado `elvenforge.execution.packageDiagram` solo anota `execution.* ..> storage.schema`; las clases y DSD usan `StateDocument`, `JournalRecord`, `JournalIndex`, `LedgerDocument` y `ArtifactRecord` de `storage.conventions`. La arista `execution.* ..> storage.conventions` esta permitida por la regla R1 y es necesaria; se documenta aqui como regla vigente y se registra como deuda para anadirla en la proxima revision de la vista logica.

## Quality Attributes and Scenarios

| Scenario | Stimulus | Response | Measure |
| :--- | :--- | :--- | :--- |
| Drv-01 state integrity | El mismo gate se envia dos veces o llega fuera de orden | `alreadyApproved` o rechazo sin escritura; una sola `Approval` | 0 aprobaciones duplicadas por fase y paso |
| Drv-02 deterministic paths | Un `Artifact` aprobado tiene un placeholder sin valor y se persiste sin `--file` | Falla con `unresolvableArtifact` antes de escribir; se exige `explicitFile` | 0 rutas inventadas |
| Drv-03 persistence without loss | Falla la escritura de un artefacto de un lote | El fallido queda `approved`; `incompleteBatch` con `pendingArtifacts`; reintento solo de pendientes | 0 artefactos marcados `persisted` sin fichero |
| Drv-04 evidence and auditability | Consulta de una aprobacion y auditoria de un paso persistido | Devuelve fase, paso, token canonico, fecha y hashes si existen; hay `JournalEntry` del paso | 100% de pasos aprobados con evidencia en journal |
| Drv-05 seed parity | Diferencia de contenido entre semilla y host | Falla `check_schema_mirror`; diferencias solo de EOL/BOM avisan | 0 diferencias de contenido |
| Drv-06 portability | Checkout en Windows o Linux con Python 3 sin instalacion | Todos los scripts se ejecutan solo con stdlib; un CLI nuevo anade adaptador | 0 dependencias runtime de terceros |
| Drv-07 context economy | Cargar el paso actual o validar un dominio de 44 artefactos | Se carga un solo contrato y se evaluan los checks declarados | 1 contrato por paso; validacion < 2 s |
| Drv-08 session isolation | Dos sesiones con dominios activos distintos sin `--domain` | Cada sesion resuelve su dominio; un pin desconocido falla sin fallback | 0 escrituras cruzadas entre dominios |
| Drv-09 extensibility | Anadir un paso, skill o rubrica | Cambio limitado a contratos, manifiestos y checks; la paridad confirma alineacion | 0 cambios de codigo por paso nuevo |

## Risks, Trade-offs and Technical Debt

| Risk | Type | Mitigation |
| :--- | :--- | :--- |
| EP-001 path containment not enforced before writing | Under-engineering / security | AD-002 prohibe inventar rutas; evolucion planificada para E2 |
| EP-002 per-instance placeholders not expanded from state | Technical debt | `--file` explicito funciona hoy; ampliar gramatica como evolucion |
| EP-003 state files lack structural validation | Under-engineering / reliability | El parser lee solo campos conocidos; defecto de grabacion corregido; evolucion pendiente |
| EP-004 batch approval keeps `draft_hash: null` | Trade-off / audit | Entrada de journal y hashes cuando existen (AD-010); hash agregado como evolucion |
| EP-005 construction/transition manifests absent | Technical debt / scope | Planificar en la siguiente fase |
| EP-006 no strict all-or-nothing batch atomicity | Trade-off / reliability | Persistencia idempotente por artefacto y reintento dirigido (AD-004, D07) |
| Missing `execution.* ..> storage.conventions` edge in layer diagram | Documentation debt | Regla consolidada en Package Principles; actualizar diagrama en la proxima revision logica |
| Glossary artifact not persisted in E1 | Documentation debt | Terminos tomados de Domain Model/Semantics en los UCR; crear Glossary on demand |
| Steps 8, 9A, 9B have no declared step checks | Process debt | Validacion manual y `design-consistency.ps1`; declarar checks en una revision posterior |
| Metrics baseline missing for business success criteria | Open issue / process | Auditar el flujo en el paso 18; fijar baseline en E2 |
| Deployment View not started | Scope | Vista fisica solo textual en E1; diagrama en fase posterior |

## Validation and Evolution Plan

- Validacion del paso 13: `validate_step --phase elaboration --step 13` sobre los cuatro artefactos (headings, patrones prohibidos, enlaces, columnas y registro de `D##`, perfiles de carpeta de Process Views y Architecture Delta); bloques PlantUML de los process views comprobados con `-checkonly`.
- Evidencia acumulada: `export-plantuml-svg.ps1` exporto 22/22 SVG con 0 fallos en `.agents/out/openspec/artifacts/elven-forge/`; los UCR UC11/UC06 referencian esos SVG y sus 46 imagenes resuelven (correccion previa al paso 13, `a026695` / `fd39ca3`); `design-consistency.ps1` sobre la vista logica: 0 errores, 0 avisos, 8 DSD; UCRs validados con `validate_step --step 10` (31/31 postcondiciones).
- Evolucion: abordar EP-001..EP-006, anadir la arista `execution.* ..> storage.conventions` en la proxima revision de la vista logica, declarar checks para los pasos 8/9A/9B, crear Glossary bajo demanda, y producir manifiestos de construccion/transicion y Deployment View en fases posteriores.
- Este delta es inmutable; el estado vigente se documenta en el SW Architecture Document y las decisiones en `Design Decisions.md`.

## Traceability

| Requirement / decision | Views | Decisions | Evidence |
| :--- | :--- | :--- | :--- |
| S1 / UC11 Persistir los artefactos aprobados | Use Case, Logical, Process | D01, D03, D05, D07, D08 | `UCR UC11`, DSD UC11 S1-S4, Artifact Persistence |
| S2 / UC06 Aprobar un paso del flujo | Use Case, Logical, Process | D02, D04, D05 | `UCR UC06`, DSD UC06 S1-S4, Gate Approval |
| S3 / UC10 Validar un artefacto | Use Case, Logical, Process | D03, D06, D11 | SSD UC10, Artifact Validation |
| S4 / UC03 Ejecutar una iteracion de elaboracion | Use Case, Logical, Process | D05, D06, D08 | SSD UC03, Iteration Execution |
| Drv-01 integridad del estado | Process, Logical | D04 | Gate Approval, pruebas de gate |
| Drv-02 resolucion determinista de rutas | Logical, Process | D01, D03 | DomainPaths, Artifact Persistence |
| Drv-03 persistencia sin perdida | Process, Physical | D07 | Artifact Persistence, EP-006 |
| Drv-04 evidencia y auditabilidad | Process, Physical | D08, D09 | Gate Approval, journal |
| Drv-05 paridad seed-host | Development | D12 | check_parity |
| Drv-06 portabilidad | Development, Physical | D10 | adapters, scripts |
| Drv-07 contexto y coste de validacion | Logical, Process | D06, D11 | checks declarativos |
| Drv-08 sesiones aisladas | Process, Physical | D02 | session pin |
| Drv-09 extensibilidad | Logical, Development | D06, D11, D12 | manifiestos y checks |
