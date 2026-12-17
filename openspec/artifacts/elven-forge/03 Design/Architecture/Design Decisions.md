# Design Decisions

> Registro unico de decisiones de diseno (`D##`). Los ids son estables: planes de prueba, UCRs y memos los consumen por referencia. Cada fila declara su iteracion, estado y las decisiones de arquitectura (`AD-##`) que implementa.

- [SW Architecture Document](../SW%20Architecture%20Document.md)
- [E1 Architecture Delta](Deltas/E1%20Architecture%20Delta.md)
- [E2 Architecture Delta](Deltas/E2%20Architecture%20Delta.md)
- [E3 Architecture Delta](Deltas/E3%20Architecture%20Delta.md)
- [E4 Architecture Delta](Deltas/E4%20Architecture%20Delta.md)
- [E5 Architecture Delta](Deltas/E5%20Architecture%20Delta.md)
- [Process Views](Process%20Views)
- [Architectural Decisions](../../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-16 | Registro inicial: D01-D12 mapeados a AD-001..AD-010, recuperados de la implementacion y del diseno E1. | js-rom |
| E2 draft | 2026-12-17 | E2 delta: D13-D15 mapeados a AD-011..AD-013; sin supersesiones. | js-rom |
| E3 draft | 2026-12-17 | E3 delta: D16-D18 mapeados a AD-014..AD-016; sin supersesiones. | js-rom |
| E4 draft | 2026-12-17 | E4 delta: D19-D21 mapeados a AD-017..AD-019; sin supersesiones. | js-rom |
| E5 draft | 2026-12-17 | E5 delta: D22-D24 mapeados a AD-020..AD-022; sin supersesiones. | js-rom |

## Decisions

| ID | Title | Decision | Rationale | Consequences / trade-offs | Rejected alternatives | Iteration | Status | Superseded by | AD refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| D01 | Router-based domain location with declared `artifacts_root` | Resolver el directorio de cada dominio desde el router (`dirname(config_path)`, por defecto `openspec/artifacts/{domain}/`) con `artifacts_root` declarado por dominio; ese directorio es la base de estado, journal y rutas de artefactos. | Desacopla la ubicacion de la convencion y permite que un dominio viva dentro de un submodulo como `.agents/openspec/artifacts/elven-forge/` con una sola autoridad. | Dos saltos de resolucion y una clave de configuracion extra; un `config_path` erroneo falla el lookup; la contencion de rutas queda como deuda (EP-001). | Ruta fija `openspec/artifacts/{domain}/`; symlinks o junctions por dominio; variable de entorno por ruta. | E1 | Active | - | AD-001 |
| D02 | Session-pinned precedence chain for several active domains | Resolver el dominio activo por cadena de precedencia: flag `--domain`, `UP_DOMAIN`, pin de sesion `.atl/sessions/<OPENCODE_SESSION_ID>.domain` y dominio activo unico; un pin desconocido falla sin fallback. | Permite sesiones paralelas sobre dominios activos distintos sin colisiones; el pin queda aislado y es reemplazable (AD-009, R-04). | Una binding por sesion fuera del repositorio y dependiente del id de sesion; mas ramas de resolucion que probar. | Un solo dominio activo por repositorio; exigir `--domain` siempre; archivo compartido de dominio activo. | E1 | Active | - | AD-009 |
| D03 | Schema-derived deterministic paths, never invented | Derivar cada ruta de `Artifact` del `pathTemplate` del `SchemaCatalog` activo mas sus placeholders; un placeholder sin valor deja la ruta irresoluble y exige `--file`/`explicitFile`; rechazar un dominio no resuelto (I9, I11) antes de escribir. | Una sola autoridad para rutas, sin ubicaciones adivinadas y portable a cualquier layout de disciplinas. | Los artefactos por instancia necesitan `--file` hasta ampliar la gramatica (EP-002); lookup extra por artefacto; contencion aun no aplicada (EP-001). | Rutas hardcodeadas por artefacto; inferir valores de placeholder desde el nombre; fallback a nombre por defecto. | E1 | Active | - | AD-002 |
| D04 | Separate approval and persistence with canonical, ordered, idempotent gates | Separar aprobacion (`ApprovalRegistry`) de persistencia (`PhaseDriver`); normalizar el token a `OK <STEP>[.<SUBGATE>]` conservando lo escrito por el usuario; imponer orden estricto de pasos e idempotencia por fase y paso; aprobar nunca cambia el `status` de un `Artifact`. | El juicio humano se registra antes e independientemente de las escrituras; los alias legacy siguen funcionando y un gate repetido deja una sola `Approval` (I1-I5). | Dos operaciones a invocar; el registro por si solo no avanza el estado; los hashes quedan nulos en modo batch (AD-010). | Persistir al aprobar; rechazar alias legacy; renombrar el token escrito; permitir aprobaciones fuera de orden. | E1 | Active | - | AD-003 |
| D05 | PhaseDriver coordinates step advances and artifact writes | `PhaseDriver` es el punto de entrada que orquesta la resolucion de dominio/ruta, escribe o actualiza cada fichero en la ruta resuelta y aplica el avance del paso en `StateDocument`; los registros que usa viven en `storage.conventions`. | Mantiene el avance ordenado y la persistencia en un coordinador, delegando rutas en `DomainPaths` y datos de esquema en `SchemaCatalog` (Information Expert, mapa 9A). | El driver concentra responsabilidades; extraer un writer queda como candidato si crecen las reglas (atomicidad, contencion); el diagrama de capa `execution` omite la dependencia a `storage.conventions`. | Un writer dedicado sin comportamiento adicional; controladores que escriben ficheros directamente. | E1 | Active | - | AD-003, AD-004 |
| D06 | Declarative manifests and schema catalog with bounded contract loading | Modelar fases, pasos, gates, checks y presupuestos como registros de `FlowManifest` y los artefactos como `SchemaCatalog`; los motores leen el manifiesto y el orquestador carga solo el `StepContractDocument` del paso actual. | Anadir un paso o un check cambia datos, no codigo; el coste de contexto por paso queda acotado (I6, I18, I22). | Exige mantener alineados manifiestos, plantillas y checks (paridad); los pasos sin checks declarados quedan con validacion manual (8, 9A, 9B en E1). | Validadores hardcodeados por paso; cargar todos los contratos a la vez; generadores de codigo por paso. | E1 | Active | - | AD-008 |
| D07 | Idempotent per-artifact persistence with incomplete batch reporting | Persistir cada artefacto aprobado en su ruta resuelta; ante un fallo dejar solo el artefacto fallido en `approved`, reportar `incompleteBatch` con `pendingArtifacts` y reintentar unicamente los pendientes; sin transaccion global. | Los ficheros versionados en git no tienen gestor transaccional; el reintento idempotente converge y es portable (AD-004, I12). | El estado puede quedar temporalmente inconsistente; el llamador debe mirar `batchComplete`; la atomicidad estricta sigue como EP-006. | Carpeta de staging con swap atomico; backup y rollback; transaccion distribuida. | E1 | Active | - | AD-004 |
| D08 | Three-level memory: minimal state, append-only journal, derived index | Guardar solo el cursor y los ciclos de vida en `state.yaml`; escribir la evidencia de cada paso como notas append-only en `journal/{iteration}/notes`; derivar `index.json` de las notas; un unico master path por artefacto e iteracion (I13, I14, I16). | El estado cabe en contexto tras compactar y la historia de auditoria queda inmutable y versionada en git (AD-005). | Dos ficheros a leer en la recuperacion; el indice se regenera; la validacion estructural del estado sigue como EP-003. | Todo en `state.yaml`; journal sin resumen de estado; carpetas delta por iteracion. | E1 | Active | - | AD-005 |
| D09 | Persisted-name field mapping, embedded evidence and explicit batch hash gap | Mapear los conceptos de dominio a registros conservando las claves YAML (`draft_hash`, `persisted_hash`, `artifacts_root`, `created_at_step`) y mantener la evidencia como `JournalRecord.raw` embebido mas referencias a documentos, sin una clase anemica `Evidence`; en modo batch la aprobacion conserva `draft_hash: null` y la evidencia es la entrada de journal. | Diseno y estado comparten un mismo vocabulario; los conceptos sin comportamiento quedan como datos; forzar un hash en batch romperia el modelo (AD-005, AD-010). | La evidencia no es consultable estructuralmente; la aprobacion no queda ligada criptograficamente a los bytes persistidos en batch; el hash agregado queda en EP-004. | Una clase `Evidence` sin comportamiento; hash por artefacto al aprobar; rechazar aprobaciones sin hash. | E1 | Active | - | AD-005, AD-010 |
| D10 | Standard-library-only runtime with adapter-owned CLI portability | Implementar los scripts de ejecucion solo con la libreria estandar de Python 3 y concentrar las diferencias de CLI en la capa `elvenforge.adapters` (adaptador de referencia `opencode` mapea comandos, skills y subagentes) sin cambiar los contratos de paso (I23). | Cero instalacion, funciona en Windows y Linux y mantiene el metodo independiente de un proveedor (AD-007, VP-002). | Menos palancas de librerias; cada adaptador es codigo a mantener; el pin de sesion depende del id de sesion del CLI. | Framework de agente de terceros; incrustar comandos del CLI en los contratos de paso; un unico CLI obligatorio. | E1 | Active | - | AD-007 |
| D11 | Declarative validation contract with explicit errors, warnings and advisory rubrics | Declarar los checks por paso/artefacto en `step-checks.json`, `shared.checks.json` y `elaboration.checks.json`; evaluarlos con `CheckEngine`; un check declarado incumplido es error, los avisos son advisory y las rubricas son advisory salvo que el paso o el navegador las haga bloqueantes (I18-I20). | Las reglas de calidad evolucionan como datos y el coste de validacion queda acotado; errores y avisos no se mezclan (Drv-07, Drv-09). | Mantener checks y plantillas alineados; los pasos sin checks declarados en E1 (8, 9A, 9B) aceptan validacion manual; `design-consistency.ps1` cubre el cruce clases/DSD fuera de los checks de paso. | Validadores hardcodeados por artefacto; hacer bloqueantes las rubricas por defecto; saltar checks no declarados en silencio. | E1 | Active | - | AD-008 |
| D12 | Seed/host schema parity enforced on every change | Mantener las copias seed y host del esquema identicas salvo fin de linea o BOM; `check_parity.py check_schema_mirror` corre en cada cambio y falla ante diferencias de contenido (I21). | Garantiza que el metodo distribuido es el que se ejecuta; detecto deriva en E1. | Todo cambio de plantilla o manifiesto debe replicarse en el mismo commit; las diferencias solo de BOM/EOL avisan. | Confiar en revision manual; comparar solo `schema.yaml`; copia unica fuera del submodulo. | E1 | Active | - | AD-006 |
| D13 | Explicit domain registry and session-scoped active-domain selection | `DomainPaths` holds one Router entry per `Domain` with its `configPath`, validates that the config declares an active `Schema` and resolves domain directory, state, journal and artifacts from it; `SessionPin` binds at most one active domain per session; ambiguous selection returns `activeDomainRequired` and unknown pin `unknownSessionBinding` without fallback. | Makes multi-domain resolution deterministic and traceable; supports several products and parallel sessions without silent cross-domain writes (Drv-08, Drv-10; I25-I27). | Requires explicit selection when several domains are active; adds one session binding file outside the repository and config/schema validation on registration; structural router validation remains EP-007. | Auto-select first or only active domain; implicit last-registered domain; shared active-domain file; fallback from unknown pin. | E2 | Active | - | AD-011 |
| D14 | Inception closes only after a verified persisted batch | `closeInception` runs only after every approved artifact of the inception batch is persisted and `verifyBatch` returns `batchComplete=true`; an incomplete batch leaves the failed artifact in `approved`, records `incompleteBatch` in `JournalRecord` and retries only pending artifacts before handoff. | Prevents handing over to elaboration with a half-persisted inception batch; reuses idempotent per-artifact persistence and journal evidence (Drv-11; I12, I28). | A partial batch delays handoff until retry; strict all-or-nothing remains EP-006; verification adds an explicit step before closure. | Close with warnings for missing artifacts; implicit close on last approval; retry whole batch blindly. | E2 | Active | - | AD-012 |
| D15 | Deterministic project bootstrap before the first step | `startProject` registers one `Domain` entry in the `Router` with its config path, copies the method seed for the detected stack and initializes state (phase inception, iteration I1, in_progress) before returning the first step; duplicate domain or undetected stack rejects with no router or state changes. | Deterministic first-run behaviour and a valid initial state preserve single router entry and schema parity (Drv-12; I26, I27, I29). | Stack detection limits supported repositories; failed start leaves no partial state; stack profiles need evolution (EP-008). | Lazy initialization on first approved step; register domain before stack/config validation; allow duplicate domain entries. | E2 | Active | - | AD-013 |
| D16 | Deterministic active-step resolution | `PhaseDriver.resolveCurrentStep(state)` chooses `current_step` while it remains in `pending_steps`, otherwise the first pending step, and returns `noPendingStep(phase)` when none remain; only the active step's contract is loaded and resolution never mutates state. | Gives every step one routing rule and bounds context to one contract (Drv-13; I6, I30). | Rule over state, not a stored pointer; callers handle `noPendingStep`; no contract preloading. | Separate active-step file; load all pending contracts; mutate `current_step` on read. | E3 | Active | - | AD-014 |
| D17 | Read-only context recovery with derived-index fallback | `PhaseDriver.recoverContext` resolves the active domain via router and session binding, reads `StateDocument` and the last two journal entries, rebuilds or reads the journal directory when `JournalIndex` is absent and treats `ArtifactIndex` as optional; ambiguous or unknown domain fails without memory access and no state, artifact or journal is modified. | Correct recovery decides whether work survives compaction and keeps derived indexes disposable (Drv-14; I32-I35; VP-006). | Recovery remains an orchestrator procedure (EP-009); extra memory read; explicit domain selection when multiple domains active. | Store recovery report in state; require `artifact-index.json`; fall back to another domain on unknown pin; auto-select a domain. | E3 | Active | - | AD-015 |
| D18 | Explicit construction capability boundary | `PhaseDriver.startConstructionIteration` returns `constructionNotAvailable(phase)` when no construction manifest or step contracts exist; no Step, Approval, Artifact or JournalEntry is created and UC04 S1 contracts remain TBD until EP-005. | Avoids inventing unsupported steps or gates and keeps the phase map honest (Drv-15; I31; EP-005). | UC04 stays a slice with TBD postconditions; future manifest work revisits UC04 and construction steps/gates. | Invent placeholder construction steps and gates; reuse elaboration steps under construction names; omit UC04. | E3 | Active | - | AD-016 |

| D19 | Declarative, parity-gated flow extension | `PhaseDriver.extendFlow` valida la extension con `FlowManifest.validateExtension`, comprueba artifact ids contra `SchemaCatalog.templateFor` y `validateStepContract`, valida skills/rubricas con `validateSkillOrRubric` y confirma paridad con `ParityChecker.checkFlowParity`; si el mapa y el manifiesto no coinciden devuelve `flowParityMismatch(findings)` y un contrato incompleto `invalidStepContract(step, findings)` sin crear el Step ni modificar flujos o artefactos. | Mantener alineados FlowMap, FlowManifest, gates, contratos y Schema sin cambios de codigo y sin estados a medias (Drv-16; I6, I22, I24, I36, I37). | Rechazar una extension invalida cuesta un camino de error explicito; la edicion sigue siendo manual hasta EP-010; no hay transaccion global, la extension se aplica solo tras todas las comprobaciones. | Permitir deriva entre mapa y manifiesto; dejar artifact ids desconocidos al fallo en runtime; generar pasos por codigo en E4. | E4 | Active | - | AD-017 |
| D20 | Read-only parity separating content errors from format warnings | `ParityChecker.checkParity` ejecuta comparaciones read-only `compareSchemaMirror` (via `DomainPaths.seedMirrorPath`) y `compareFlowParity` (FlowMap, FlowManifest, contratos y Schema) y devuelve hallazgos por ruta y tipo: ausencia/contenido devuelven `parityFailed(errors)`, solo EOL/BOM devuelven `parityPassedWithWarnings(warnings)` y la coincidencia total `parityResult(ok=true, errors=[], warnings=[])`. | La copia distribuida debe ser verificablemente la usada y un cambio de metodo no se cierra con paridad no verde, sin bloquear checkouts por formato (Drv-17; I21, I22, I36-I39; VP-007). | Un solo punto de entrada con dos ambitos; los hallazgos quedan embebidos en el resultado hasta que se justifique un tipo propio; la paridad no corrige diferencias. | Tratar todo byte distinto como error; comparar solo schema.yaml e ignorar flujos; corregir diferencias automaticamente. | E4 | Active | - | AD-018 |
| D21 | Revision-pinned installation and update with explicit mismatch reporting | `Installation` registra ruta, `installedRevision`, `declaredRevision` y estado; `installFramework(revision)` fija una MethodRevision y pone metodo y ejecucion en la misma revision sin alterar artefactos de dominio; `updateFramework(revision)` mueve la revision sin reescribir artefactos; `verifyInstallation()` compara instalado y declarado y devuelve `installationConsistent(revision)` o `installationMismatch(installedRevision, declaredRevision)` sin fallback ni resolucion silenciosa. | Hace reproducible la adopcion por revision y protege la historia del dominio consumidor (Drv-18; I21, I40, I41). | El pin vive fuera de los artefactos de dominio; la automatizacion de install/update y la gobernanza de versiones quedan en EP-010; un mismatch se reporta, no se repara. | Reescribir artefactos del dominio en update; resolver el mismatch con otra revision o fallback; copiar el metodo como ficheros sueltos sin pin. | E4 | Active | - | AD-019 |
| D22 | Declarative transition capability boundary with per-step approval and evidence | `PhaseDriver.startTransition` returns `transitionNotAvailable(phase)` when no transition manifest or step contracts exist, without offering a DeliveryStep or creating Approval, DeliveryRecord or JournalEntry; once manifest and contracts exist, `verifyDeliveryStep` records evidence per delivery step and `closeTransition` closes only after each DeliveryStep has its Approval and Evidence, recording what was delivered; UC05 contracts keep TBD until EP-005. | Keeps the transition map honest and avoids placeholder delivery steps; prepares per-step approval and evidence for EP-005 (Drv-19; I42, I43). | UC05 stays a slice with TBD; future manifest work revisits UC05; no delivery automation yet (EP-005). | Inventing placeholder transition steps and gates; treating transition as elaboration with renamed steps; recording deliveries without per-step approval and evidence. | E5 | Active | - | AD-020 |
| D23 | CLI porting through AdapterSurface with contract conformance | `AdapterSurface.portFlow(cli, surface)` describes CLI commands, skills and subagents, maps them to an adapter and `verifyAdapterContracts` checks that every Step executes the same Contract as the reference adapter; incomplete surface returns `adapterSurfaceIncomplete(cli, findings)` and divergence returns `contractDivergence(adapter, findings)` without registering the adapter or changing step Contracts; adapters may depend inward on method.contracts and method.flows; descriptor and tooling stay in EP-011. | Keeps the method independent of a particular CLI and detects contract drift when adopting another agent tool (Drv-20; I23, I24, I44). | CLI surface must be described to port; verification is declarative over Contract comparison; no descriptor compiler or tooling yet (EP-011); adds three inward package edges. | Changing step contracts per CLI; accepting incomplete CLI surfaces; coupling step execution to a CLI. | E5 | Active | - | AD-021 |
| D24 | Publication gated by green parity, closed iteration and immutable tag | `PhaseDriver.publishVersion(tag)` registers a Publication on the current MethodRevision only when `ParityChecker.checkParity` is green and the iteration is closed in `LedgerDocument` with its history evidence; `tagRevision` leaves an immutable tag; parity errors return `publicationBlockedByParity(errors)`, open or history-less iterations return `publicationBlockedByIteration(iteration, findings)` and existing tags return `publicationTagExists(tag)`; rejections rewrite no tag or domain artifacts. | Makes releases coherent and reproducible for consumer projects and protects published identifiers (Drv-21; I8, I39, I45, I46; VP-008). | Publication is a declaration, not a file copy; tag/release automation and governance remain EP-010; no new class is added for UC16. | Publishing with non-green parity or an open iteration; copying files instead of tagging a revision; rewriting or moving an existing tag. | E5 | Active | - | AD-022 |

## Decision Lineage

| Decision | Note |
| :--- | :--- |
| D01 | Creada en E1; sin supersesion. |
| D02 | Creada en E1; sin supersesion. |
| D03 | Creada en E1; sin supersesion. |
| D04 | Creada en E1; sin supersesion. |
| D05 | Creada en E1; sin supersesion. |
| D06 | Creada en E1; sin supersesion. |
| D07 | Creada en E1; sin supersesion. |
| D08 | Creada en E1; sin supersesion. |
| D09 | Creada en E1; sin supersesion. |
| D10 | Creada en E1; sin supersesion. |
| D11 | Creada en E1; sin supersesion. |
| D12 | Creada en E1; sin supersesion. |
| D13 | Creada en E2; sin supersesion. |
| D14 | Creada en E2; sin supersesion. |
| D15 | Creada en E2; sin supersesion. |
| D16 | Creada en E3; sin supersesion. |
| D17 | Creada en E3; sin supersesion. |
| D18 | Creada en E3; sin supersesion. |
| D19 | Creada en E4; sin supersesion. |
| D20 | Creada en E4; sin supersesion. |
| D21 | Creada en E4; sin supersesion. |
| D22 | Creada en E5; sin supersesion. |
| D23 | Creada en E5; sin supersesion. |
| D24 | Creada en E5; sin supersesion. |

## Architecture to Design Mapping

| AD | Design decisions |
| :--- | :--- |
| AD-001 | D01 |
| AD-002 | D03 |
| AD-003 | D04, D05 |
| AD-004 | D05, D07 |
| AD-005 | D08, D09 |
| AD-006 | D12 |
| AD-007 | D10 |
| AD-008 | D06, D11 |
| AD-009 | D02 |
| AD-010 | D09 |
| AD-011 | D13 |
| AD-012 | D14 |
| AD-013 | D15 |
| AD-014 | D16 |
| AD-015 | D17 |
| AD-016 | D18 |
| AD-017 | D19 |
| AD-018 | D20 |
| AD-019 | D21 |
| AD-020 | D22 |
| AD-021 | D23 |
| AD-022 | D24 |

## Validation Checklist

- [x] Every decision has decision, rationale, consequences and rejected alternatives
- [x] Every decision has an iteration, a status and a stable id
- [x] No id is renumbered or reused
- [x] Every `AD-##` referenced exists in the architecture registry
- [x] Supersessions point to the replacing id (none in E1/E2/E3/E4/E5)
