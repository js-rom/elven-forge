# Iteration Plan - E6

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for E6: cover pending UC17 and UC18 as full and upgrade existing slice UCs (UC10, UC03, UC01, UC04, UC15, UC05) to full to reach 18/18. | js-rom |

## Iteration Context

- **Iteration:** E6
- **Phase:** elaboration
- **Time Box:** 3 días laborables (21,0 h de tareas ≈ 2,63 días de 8 h)
- **Start Date:** 2026-12-17
- **End Date:** 2026-12-21
- **Iteration Goal:** cubrir los 2 casos de uso pendientes del ranking (S1 UC17, S2 UC18) como full y elevar a full los 6 slices existentes de E1-E5 (S3 UC10, S4 UC03, S5 UC01, S6 UC04, S7 UC15, S8 UC05) para alcanzar la cobertura 18/18 con todos los UCs en nivel full. UC04 y UC05 mantienen los TBD de manifiestos por EP-005 en su documentacion full.

---

## Team Availability

| Member | Role | Available Hours | Notes |
| :--- | :--- | ---: | :--- |
| Desarrollador | Navigator | 20 | ~2 h/dia de revision y gates (asunción de E1) |
| Agente | Driver | 20 | misma ventana de sesion que el navegador |
| **Total** |  | **40** | |

---

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | Medium | Use Case | UC17 Consultar el estado del proceso | Ranking 15 (5); consulta del dominio activo, fase, iteracion, paso en curso y artefactos pendientes sin interrumpir. | Full: SSD, Operation Contracts, DSD y UCR. |
| S2 | Medium | Use Case | UC18 Consultar la evidencia de aprobaciones | Ranking 18 (5); consulta de pasos aprobados, token, fecha y decisiones registradas en journal. | Full: SSD, Operation Contracts, DSD y UCR. |
| S3 | Medium | Use Case | UC10 Validar un artefacto | Slice E1; SSD y contratos existen; se completa el diseno y la realizacion para llevarlo a full. | Upgrade a full: DSD y UCR sobre SSD/contratos existentes. |
| S4 | Medium | Use Case | UC03 Ejecutar una iteración de elaboración | Slice E1; SSD y contratos existen; orquesta validar, aprobar, persistir y cerrar iteracion. | Upgrade a full: DSD y UCR sobre SSD/contratos existentes. |
| S5 | Medium | Use Case | UC01 Iniciar un proyecto UP | Slice E2; SSD y contratos existen; bootstrap determinista antes del primer paso. | Upgrade a full: DSD y UCR sobre SSD/contratos existentes. |
| S6 | Medium | Use Case | UC04 Ejecutar una iteración de construcción | Slice E3; SSD y contratos existen con TBD EP-005; se completa DSD/UCR manteniendo TBD. | Upgrade a full: DSD y UCR con TBD explicitos por EP-005. |
| S7 | Medium | Use Case | UC15 Instalar y actualizar el framework | Slice E4; SSD y contratos existen; se completa DSD/UCR de instalacion/actualizacion. | Upgrade a full: DSD y UCR sobre SSD/contratos existentes. |
| S8 | Medium | Use Case | UC05 Ejecutar la transición | Slice E5; SSD y contratos existen con TBD EP-005; se completa DSD/UCR manteniendo TBD. | Upgrade a full: DSD y UCR con TBD explicitos por EP-005. |

The `Scope ID` is stable for the iteration. The Test Plan, the Acceptance Test Plan and the Iteration Verification use it as the traceability key.

E5 dejo la cobertura en 16/18 UCs. E6 incorpora los 2 UCs pendientes del ranking confirmados por el navegador (UC17 y UC18) y amplia el alcance, por decision explicita del navegador, con los 6 slices existentes (UC10, UC03, UC01, UC04, UC15, UC05) para elevarlos a full. Cobertura objetivo al cierre: 18/18 UCs, todos en nivel full. No se cambian prioridades del ranking.

---

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E6 no produce codigo (tailoring: pasos 14A-14D fuera del alcance de la iteracion).

## Code Quality

| Field | Value |
| :--- | :--- |
| Code quality | off |
| Policy | advisory |
| Runtime budget | 0 |

Sin codigo nuevo. `test_gates.py`, `test_paths.py` y `check_parity.py` se ejecutan como verificacion de la documentacion, no como gate de calidad de codigo.

---

## History Tracking

| Scope ID | Scope Item | UC ID | Delivery Type | Counts for average |
| :--- | :--- | :--- | :--- | :--- |
| S1 | UC17 Consultar el estado del proceso | UC17 | full | Yes |
| S2 | UC18 Consultar la evidencia de aprobaciones | UC18 | full | Yes |
| S3 | UC10 Validar un artefacto | UC10 | full (upgrade) | No |
| S4 | UC03 Ejecutar una iteración de elaboración | UC03 | full (upgrade) | No |
| S5 | UC01 Iniciar un proyecto UP | UC01 | full (upgrade) | No |
| S6 | UC04 Ejecutar una iteración de construcción | UC04 | full (upgrade) | No |
| S7 | UC15 Instalar y actualizar el framework | UC15 | full (upgrade) | No |
| S8 | UC05 Ejecutar la transición | UC05 | full (upgrade) | No |

Los upgrades S3-S8 cuentan como entrega full para la cobertura (18/18) pero no computan en la media acumulada (`counts_for_average: false`) porque esos UCs ya se contabilizaron como slice en sus iteraciones de origen (E1-E5). Solo UC17 y UC18 son UCs nuevos y computan para la media, de modo que el denominador acumulado de UCs unicos es 18.

---

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations History` + `Elaboration Iterations Ledger`, cutoff `2026-12-17` |
| Sample iterations | `E1`, `E2`, `E3`, `E4`, `E5` |
| Sample UCs | `16` (E1: 4; E2: 3; E3: 3; E4: 3; E5: 3) |
| Effective days per UC | `0.50` E1 (2/4); `0.67` E2 (2/3); `0.33` E3 (1/3); `0.33` E4 (1/3); `0.33` E5 (1/3); media `0.43` (7/16) |
| Median days per UC | `0.33` (0.3333) |
| Weighted average days per UC | `0.44` (7 dias efectivos / 16 UCs = 0.4375) |
| Range | `0.33-0.67` |
| Applied to | `S1-S8` (8 UCs: UC17, UC18, UC10, UC03, UC01, UC04, UC15, UC05) |
| Adjustment | E6 combina 2 UCs nuevos full (UC17, UC18) con 6 upgrades de slice a full (UC10, UC03, UC01, UC04, UC15, UC05) que reutilizan SSD, contratos y Process Views existentes y anaden DSD/UCR/trazabilidad de diseno; la estimacion por tareas (21,0 h) fija el timebox de 3 dias laborables |
| Calibrated estimate | `2.67 dias efectivos` (8 UCs x 0.3333 mediana; ponderado 3.50 dias) |
| Reconciliation with task breakdown | 21.0 h (2.63 dias de 8 h) frente a 2.67 dias de mediana: **-1.6 %**, dentro del margen del 30 %. La estimacion incluye el coste fijo de los pasos 7, 13, 17 y 18 repartido entre 8 UCs y reconoce que los 6 upgrades parten de SSD/contratos ya persistidos. |
| Confidence | High - cinco iteraciones historicas (E1-E5) y 16 UCs; rango 0.33-0.67; muestra pequena frente a un alcance de 8 UCs |

**Convencion de timebox E6 (leccion E3 -> E4):** el Time Box se deriva de la estimacion de horas de las tareas calibradas (21,0 h ≈ 2,63 dias de 8 h → 3 dias laborables: 2026-12-17, 2026-12-18 y 2026-12-21), en lugar de una ventana fija de dos semanas. El buffer de 10 h cubre la diferencia entre el timebox y la capacidad disponible.

---

## Selected Work Detail

### S1 - UC17 Consultar el estado del proceso

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, Operation Contracts, DSD y UCR de UC17 persistidos y trazados al ranking.
- **Description:** El Responsable tecnico consulta el dominio activo y obtiene fase, iteracion, paso en curso y artefactos pendientes; si hay varios dominios, distingue el activo de los demas, sin interrumpir el trabajo.
- **Questions Resolved:** Ranking 15 (5); UC pendiente de consulta de estado del proceso; se modela full para completar la cobertura 18/18.
- **Open Questions:** Separar lectura de estado activo y listado de dominios; distinguir estado de proceso de la recuperacion de contexto de UC07 (que carga contratos y journal) y de UC08 (gestion de dominios).
- **Expected Result:** SSD, Operation Contracts, DSD y UCR de UC17 persistidos y trazados al ranking.

### S2 - UC18 Consultar la evidencia de aprobaciones

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, Operation Contracts, DSD y UCR de UC18 persistidos y trazados al ranking.
- **Description:** La Auditoria consulta que pasos se aprobaron, con que token y en que fecha, y que decisiones quedaron registradas en el journal; la respuesta es un registro consultable, no una reconstruccion de memoria.
- **Questions Resolved:** Ranking 18 (5); UC pendiente de consulta de evidencia de auditoria; se modela full para completar la cobertura 18/18.
- **Open Questions:** Separar la consulta de aprobaciones (ApprovalRecord) de la consulta del journal (JournalIndex); no duplicar la recuperacion de contexto de UC07; definir resultados para evidencia ausente o incompleta.
- **Expected Result:** SSD, Operation Contracts, DSD y UCR de UC18 persistidos y trazados al ranking.

### S3 - UC10 Validar un artefacto

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** upgrade slice -> full - DSD y UCR de UC10 sobre SSD y Operation Contracts existentes (E1).
- **Description:** Validar un artefacto contra los checks declarados del paso, separando errores de avisos y sin mutar estado.
- **Questions Resolved:** Slice E1; `CheckEngine` y el contrato ya existen; completa DSD/UCR para su nivel full sin cambiar el contrato.
- **Open Questions:** Mantener la trazabilidad de las postcondiciones E1 y el mapeo a `CheckEngine`/`FlowManifest`/`StateDocument`.
- **Expected Result:** DSD y UCR de UC10 persistidos; SSD y contratos E1 se reutilizan sin cambios.

### S4 - UC03 Ejecutar una iteración de elaboración

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** upgrade slice -> full - DSD y UCR de UC03 sobre SSD y Operation Contracts existentes (E1).
- **Description:** Orquestar una iteracion de elaboracion: inicio, resolucion del paso, validacion, aprobacion, persistencia y cierre con historial y auditoria.
- **Questions Resolved:** Slice E1; contrato y flujo principal ya existen; completa DSD/UCR reutilizando UC10/UC06/UC11/UC09.
- **Open Questions:** Reflejar el bucle por pasos en el DSD y mantener el cierre con historial/auditoria trazable a `LedgerDocument`/`PhaseDriver`.
- **Expected Result:** DSD y UCR de UC03 persistidos; SSD y contratos E1 se reutilizan sin cambios.

### S5 - UC01 Iniciar un proyecto UP

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** upgrade slice -> full - DSD y UCR de UC01 sobre SSD y Operation Contracts existentes (E2).
- **Description:** Iniciar un proyecto UP detectando stack, copiando seed, registrando dominio e inicializando estado antes del primer paso; rechazar dominio duplicado o stack no detectado.
- **Questions Resolved:** Slice E2; `startProject` y sus contratos existen; completa DSD/UCR con los tres escenarios.
- **Open Questions:** Mantener el reparto entre `DomainPaths`, `SchemaCatalog`, `StateDocument` y `PhaseDriver` sin introducir escrituras parciales.
- **Expected Result:** DSD y UCR de UC01 persistidos; SSD y contratos E2 se reutilizan sin cambios.

### S6 - UC04 Ejecutar una iteración de construcción

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** upgrade slice -> full - DSD y UCR de UC04 sobre SSD y Operation Contracts existentes (E3), manteniendo TBD de manifiestos por EP-005.
- **Description:** Ejecutar una iteracion de construccion con flujo planificado TBD y frontera `constructionNotAvailable` en v1.
- **Questions Resolved:** Slice E3; SSD/contratos existen con TBD EP-005; completa DSD/UCR manteniendo ambos escenarios y los TBD.
- **Open Questions:** No inventar manifiestos ni pasos de construccion; los DSD/UCR deben conservar la frontera y los TBD de EP-005.
- **Expected Result:** DSD y UCR de UC04 persistidos con TBD explicitos; SSD y contratos E3 se reutilizan sin cambios.

### S7 - UC15 Instalar y actualizar el framework

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** upgrade slice -> full - DSD y UCR de UC15 sobre SSD y Operation Contracts existentes (E4).
- **Description:** Instalar y actualizar el framework como submodulo versionado, preservar artefactos de dominio y verificar revision instalada frente a declarada.
- **Questions Resolved:** Slice E4; `Installation` y contratos existen; completa DSD/UCR con los cuatro escenarios.
- **Open Questions:** Mantener `Installation`/`DomainPaths`/`SchemaCatalog` y la ausencia de reescritura de artefactos; automatizacion y gobernanza siguen en EP-010.
- **Expected Result:** DSD y UCR de UC15 persistidos; SSD y contratos E4 se reutilizan sin cambios.

### S8 - UC05 Ejecutar la transición

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** upgrade slice -> full - DSD y UCR de UC05 sobre SSD y Operation Contracts existentes (E5), manteniendo TBD de manifiestos por EP-005.
- **Description:** Ejecutar la transicion de entrega con pasos de despliegue, migracion, formacion y estabilizacion (TBD) y frontera `transitionNotAvailable` en v1.
- **Questions Resolved:** Slice E5; SSD/contratos existen con TBD EP-005; completa DSD/UCR manteniendo ambos escenarios y los TBD.
- **Open Questions:** No inventar manifiestos ni pasos de transicion; los DSD/UCR deben conservar la frontera, la evidencia por paso y los TBD de EP-005.
- **Expected Result:** DSD y UCR de UC05 persistidos con TBD explicitos; SSD y contratos E5 se reutilizan sin cambios.

---

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | E6 Iteration Plan, revision del ranking y apertura del registro E6 en el ledger | S1-S8 | 1.0 | 1.0 | Driver |  |
| T2 | Domain | Refinamiento del Domain Model/Semantics/Invariants para consulta de estado y evidencia de aprobaciones | S1, S2 | 1.5 | 2.5 | Driver |  |
| T3 | Requirements | 2 SSDs nuevos de S1-S2 (UC17, UC18) | S1, S2 | 1.0 | 3.5 | Driver |  |
| T4 | Requirements | 2 Operation Contracts nuevos de S1-S2 y postcondiciones | S1, S2 | 1.0 | 4.5 | Driver |  |
| T5 | Design | Domain-to-Design Transition Map E6 (9A) | S1-S8 | 1.0 | 5.5 | Driver |  |
| T6 | Design | 14 DSD de upgrades de slices y deltas de clases necesarios (9B) | S3-S8 | 3.5 | 9.0 | Driver | UC10 2, UC03 1, UC01 3, UC04 2, UC15 4, UC05 2 |
| T7 | Design | 6 DSD de UC17/UC18 y deltas de clases de consulta de estado/evidencia (9B) | S1, S2 | 1.5 | 10.5 | Driver | UC17 3, UC18 3 |
| T8 | Design | 8 UCR con SVGs embebidos (10) | S1-S8 | 3.5 | 14.0 | Driver | UC17, UC18 y upgrades UC10, UC03, UC01, UC04, UC15, UC05 |
| T9 | Design | Actualizacion de diagramas de paquetes/clases afectados | S1-S8 | 0.5 | 14.5 | Driver |  |
| T10 | Architecture | Architectural Analysis E6, Decisions/memos/SS refinement e History E6 (7) | S1-S8 | 1.5 | 16.0 | Driver |  |
| T11 | Architecture | SW Architecture Document E6, Process Views y Architecture Delta E6 (13) | S1-S8 | 1.5 | 17.5 | Driver | Process Views nuevos para UC17/UC18; se conservan los 6 de slices |
| T12 | Review | Validacion por paso (validate_step, links, PlantUML, design-consistency) | S1-S8 | 1.5 | 19.0 | Navigator |  |
| T13 | Closure | Cycle close 17, history/flow audit 18 y verificacion de cobertura 18/18 | S1-S8 | 2.0 | 21.0 | Driver |  |

---

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 21.0
- **Planned Buffer:** 10
- **Remaining Capacity:** 9
- **Time Box:** 3 días laborables (2026-12-17 a 2026-12-21), derivado de las 21,0 h de tareas calibradas (≈ 2,63 días de 8 h); no es una ventana fija de dos semanas.
- **Scope Cut Line:** si la estimacion crece, se recorta primero T9 (detalle no imprescindible de diagramas de paquetes/clases) y despues se simplifican los DSD de upgrades manteniendo siempre los UCR completos; S1 y S2 no se recortan. Cualquier recorte de cobertura se negocia antes de cerrar la iteracion.

---

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: E6 cubre 8 UCs (2 nuevos + 6 upgrades), mas que las iteraciones historicas de 3 UCs | Risk | Timebox y saturacion de pasos | Estimacion por tareas de 21,0 h y timebox de 3 dias; los upgrades reutilizan SSD, contratos y Process Views existentes |
| R2: UC04 y UC05 dependen de manifiestos ausentes (EP-005) | Risk | Intentar inventar pasos de construccion/transicion | Mantener TBD explicitos en DSD/UCR y la frontera constructionNotAvailable/transitionNotAvailable |
| R3: UC17/UC18 pueden solapar UC07/UC08/UC09 | Risk | Duplicacion de responsabilidades de consulta | Disenar consultas read-only de estado/evidencia sobre StateDocument/ApprovalRecord/JournalIndex sin duplicar recuperacion ni seleccion de dominio |
| R4: Exportacion SVG de 20 DSD nuevos y 8 UCR | Risk | Imagenes rotas | Reutilizar exportador corregido; verificar 0 imagenes rotas antes de OK 10 |
| R5: Trazabilidad ranking-modelo-plan y postcondiciones de upgrades | Risk | Huecos de trazabilidad con contratos E1-E5 | Conservar refs de postcondiciones originales por UC/escenario y validar enlaces y mapas en cada paso |
| R6: Tailoring de pasos 5, 11, 12, 14A-14D, 15 y 16 | Risk | Precondiciones de manifiesto sin aprobar en gates 13 y 17 | Registrar 13 y 17 con `--allow-any` y justificarlo en journal, como en E1-E5 |
| R7: Doble conteo de UCs en la media acumulada | Risk | Distorsion de la calibracion historica | Marcar los 6 upgrades con `counts_for_average: false`; solo UC17 y UC18 computan en la media de E6 |
| R8: Timebox derivado de horas de tareas | Risk | Cambios de estimacion despues del paso 1 | Mantener la convencion E3 -> E4 y replanificar el timebox antes de cerrar el plan si cambia el desglose |

---

## Iteration Exit Criteria

- S1 UC17 y S2 UC18 full: SSD, Operation Contracts, DSD y UCR persistidos y trazados al ranking.
- S3-S8 upgrades de slices a full: DSD y UCR persistidos sobre SSD/contratos existentes; UC04 y UC05 con TBD explicitos por EP-005.
- Cobertura global al cierre: 18/18 UCs, todos en nivel full (9,9 % restante completado); no quedan UCs diferidos.
- Domain Model/Semantics/Invariants refinados para consulta de estado y evidencia de aprobaciones; Architectural Analysis History, memos y SS actualizados; SW Architecture Document y delta E6 persistidos.
- Pasos 17-18 cerrados con ledger E6 (reliability, dias efectivos), historial y flow audit; el paso 19 queda listo para evaluar el cierre de fase con cobertura 18/18, sujeto a decision explicita del navegador.

---

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | UCs pendientes | Ninguno: E6 cubre los 2 UCs restantes y completa los 6 slices; cobertura objetivo 18/18 |
| D2 | Nuevos UCs fuera del ranking | Todos los UCs del Use Case Model estan cubiertos tras E6 |
| D3 | Pasos 5 (UI), 11 (reviewer pass), 12 (Data Model/JPA), 14A-14D (TDD/ATDD), 15 (ranking rewrite) y 16 (fully dressed) | Tailoring del dominio aprobado en E1: sin UI, sin base de datos y sin codigo nuevo |
| D4 | Implementar EP-001..EP-011 | E6 es recuperacion documental; la deuda se registra y sigue abierta |
| D5 | Manifiestos/contratos de construccion y transicion, gobernanza de release y descriptor CLI | EP-005, EP-010 y EP-011 siguen abiertos; UC04/UC05 mantienen TBD y UC15/UC16 documentan el flujo sin automatizacion |

---

## Notes

- Disponibilidad asumida de 40 h (20 Navigator + 20 Driver) igual que en E1-E5; confirmar si cambia la ventana.
- E6 arranca tras la evaluacion del paso 19 de E5 (cobertura 16/18, fase no cerrada); `start_ref` de E6 es el commit de transicion `cdb1806ec534f3d924cbd9e3c81c649cd5208efb` (cdb1806).
- Confirmacion del navegador: alcance compuesto por los 2 UCs pendientes (UC17, UC18) y por los 6 slices existentes (UC10, UC03, UC01, UC04, UC15, UC05) elevados a full en E6; sin UCs restantes.
- Calibracion E1+E2+E3+E4+E5: 5 iteraciones, 16 UCs, 7 dias efectivos, mediana 0.3333, ponderada 0.4375, rango 0.33-0.67, confianza high. Estimacion calibrada 2.67 dias (mediana) / 3.50 (ponderada); reconciliacion con 21.0 h: -1.6 % sobre la mediana, dentro del 30 %.
- Timebox E6: 3 dias laborables (2026-12-17..2026-12-21) derivado de la estimacion de horas de las tareas calibradas (21.0 h ≈ 2.63 dias de 8 h), aplicando la leccion E3 -> E4.
- No hay codigo nuevo: la validacion de scripts existentes (`test_gates.py`, `test_paths.py`, `check_parity.py`) es evidencia de soporte, no gate de calidad.
- Los UCR de S1-S8 seguiran la misma convencion de imagenes SVG en `.agents/out/...` que E1-E5; verificar 0 imagenes rotas antes de cerrar.
- Los gates 13 y 17 se registran con `--allow-any` por el tailoring de los pasos 11-12 y 14A-16; la justificacion queda en el journal, sin modificar manifiestos.
- Los upgrades S3-S8 no se reabren como iteraciones pasadas: se completan en E6 con DSD/UCR propios y se marcan `counts_for_average: false` en el ledger de E6.
