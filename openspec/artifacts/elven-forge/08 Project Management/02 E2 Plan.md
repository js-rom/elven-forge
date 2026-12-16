# Iteration Plan - E2

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-16 | First draft for E2: cover the 14 remaining use cases to reach 18/18 elaboration coverage. | js-rom |

## Iteration Context

- **Iteration:** E2
- **Phase:** elaboration
- **Time Box:** 2 semanas
- **Start Date:** 2026-12-16
- **End Date:** 2026-12-29
- **Iteration Goal:** cubrir los 14 casos de uso restantes del Use Case Model para alcanzar el 100 % de cobertura de requisitos en elaboracion (18/18), con SSD y Operation Contracts en los 14 y DSD/UCR completos en los dos de mayor riesgo (UC08 y UC02), dejando la fase lista para su cierre.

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
| S1 | High | Use Case | UC08 Gestionar los dominios del repositorio | Ranking 4 (9); resolucion por router, artifacts_root y varios dominios activos. | Full: SSD, Operation Contracts, DSD y UCR. |
| S2 | High | Use Case | UC02 Ejecutar la fase de inception | Ranking 6 (8); flujo completo de arranque con aprobaciones, persistencia en lote y handoff. | Full: SSD, Operation Contracts, DSD y UCR. |
| S3 | Medium | Use Case | UC01 Iniciar un proyecto UP | Ranking 7 (7); deteccion de stack, copia del seed y registro del dominio. | Slice: SSD y Operation Contracts. |
| S4 | Medium | Use Case | UC04 Ejecutar una iteracion de construccion | Ranking 7 (7); flujo planificado v1; los manifiestos de construccion aun no existen (EP-005). | Slice: SSD y Operation Contracts con TBD de manifiestos. |
| S5 | Medium | Use Case | UC07 Recuperar el contexto de trabajo | Ranking 7 (7); recuperacion de posicion con router, state, journal e indice derivado. | Slice: SSD y Operation Contracts. |
| S6 | Medium | Use Case | UC09 Resolver el paso actual | Ranking 7 (7); regla de paso actual pendiente y carga del contrato justo. | Slice: SSD y Operation Contracts. |
| S7 | Medium | Use Case | UC12 Extender el flujo | Ranking 7 (7); extension coherente de pasos, skills, rubricas y manifiestos. | Slice: SSD y Operation Contracts. |
| S8 | Medium | Use Case | UC14 Verificar la paridad del metodo | Ranking 7 (7); paridad seed-host separando contenido de formato. | Slice: SSD y Operation Contracts. |
| S9 | Medium | Use Case | UC15 Instalar y actualizar el framework | Ranking 7 (7); distribucion como submodulo versionado e instalacion/actualizacion. | Slice: SSD y Operation Contracts. |
| S10 | Medium | Use Case | UC05 Ejecutar la transicion | Ranking 14 (6); flujo planificado v1; sin manifiestos todavia (EP-005). | Slice: SSD y Operation Contracts con TBD de manifiestos. |
| S11 | Low | Use Case | UC13 Portar el flujo a otro CLI | Ranking 15 (5); superficie de adaptador y ejecucion del mismo contrato. | Slice: SSD y Operation Contracts. |
| S12 | Low | Use Case | UC16 Publicar una version del framework | Ranking 15 (5); paridad verde, historial y revision etiquetada. | Slice: SSD y Operation Contracts. |
| S13 | Low | Use Case | UC17 Consultar el estado del proceso | Ranking 15 (5); vista de dominio activo, fase, iteracion y pasos. | Slice: SSD y Operation Contracts. |
| S14 | Low | Use Case | UC18 Consultar la evidencia de aprobaciones | Ranking 18 (5); evidencia consultable de aprobaciones y journal. | Slice: SSD y Operation Contracts. |

The `Scope ID` is stable for the iteration. The Test Plan, the Acceptance Test Plan and the Iteration Verification use it as the traceability key.

E1 cubrio 4/18 casos de uso (UC11, UC06, UC10, UC03). E2 selecciona los 14 restantes (S1-S14) para cerrar la cobertura de la fase: dos full (UC08 y UC02) segun el 10 % de analisis detallado y doce slices de analisis (SSD + Operation Contracts). No se cambian prioridades del ranking.

---

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E2 no produce codigo (tailoring: pasos 14A-14D fuera del alcance de la iteracion).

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
| S1 | UC08 Gestionar los dominios del repositorio | UC08 | full | Yes |
| S2 | UC02 Ejecutar la fase de inception | UC02 | full | Yes |
| S3 | UC01 Iniciar un proyecto UP | UC01 | slice | Yes |
| S4 | UC04 Ejecutar una iteracion de construccion | UC04 | slice | Yes |
| S5 | UC07 Recuperar el contexto de trabajo | UC07 | slice | Yes |
| S6 | UC09 Resolver el paso actual | UC09 | slice | Yes |
| S7 | UC12 Extender el flujo | UC12 | slice | Yes |
| S8 | UC14 Verificar la paridad del metodo | UC14 | slice | Yes |
| S9 | UC15 Instalar y actualizar el framework | UC15 | slice | Yes |
| S10 | UC05 Ejecutar la transicion | UC05 | slice | Yes |
| S11 | UC13 Portar el flujo a otro CLI | UC13 | slice | Yes |
| S12 | UC16 Publicar una version del framework | UC16 | slice | Yes |
| S13 | UC17 Consultar el estado del proceso | UC17 | slice | Yes |
| S14 | UC18 Consultar la evidencia de aprobaciones | UC18 | slice | Yes |

---

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations History` + `Elaboration Iterations Ledger`, cutoff `2026-12-16` |
| Sample iterations | `E1` |
| Sample UCs | `4` |
| Effective days per UC | `0.5` (E1: 2 dias efectivos / 4 UCs) |
| Median days per UC | `0.5` |
| Weighted average days per UC | `0.5` |
| Range | `0.5-0.5` |
| Applied to | `S1-S14` (14 UCs) |
| Adjustment | E2 reutiliza Domain Model, Logical View y arquitectura de E1; solo S1-S2 requieren DSD/UCR y S3-S14 son slices de SSD+contratos |
| Calibrated estimate | `7 dias efectivos` (14 UCs x 0.5) |
| Reconciliation with task breakdown | 28 h (3.5 dias de 8 h) frente a 7 dias efectivos historicos: -50 %, fuera del 30 %. **Justificacion:** E1 incluyo por primera vez Domain Model, Architectural Analysis, Logical View y SW Architecture Document; E2 hereda esos artefactos y solo anade 14 SSDs/contratos, 2 UCR/DSD y deltas de arquitectura. La muestra n=1 tiene confianza baja y el rango 0.5-0.5 es solo una referencia, no una prediccion; se acepta la estimacion por tareas de 28 h. |
| Confidence | Low - una sola iteracion historica (E1) y 4 UCs; no hay baseline solido |

---

## Selected Work Detail

### S1 - UC08 Gestionar los dominios del repositorio

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, contratos, DSD y UCR de UC08 persistidos y trazados al ranking.
- **Description:** Recuperacion completa del flujo de gestion de dominios: alta/cambio/consulta, router, config_path, artifacts_root y ambiguedad multi-dominio.
- **Questions Resolved:** El ranking lo situa como el siguiente UC de mayor riesgo no cubierto (9).
- **Open Questions:** Validacion estructural del estado (EP-003) y contencion de rutas (EP-001) siguen abiertas; se registran como riesgo, no se implementan en E2.
- **Expected Result:** SSD, contratos, DSD y UCR de UC08 persistidos y trazados al ranking.

### S2 - UC02 Ejecutar la fase de inception

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, contratos, DSD y UCR de UC02 persistidos y trazados al ranking.
- **Description:** Recorrido de la fase de inception: propuesta, aprobacion por step gate, persistencia en lote, cierre y handoff a elaboracion.
- **Questions Resolved:** Segundo UC no cubierto con mayor puntuacion (8); comparte mecanismos de gate y persistencia con E1 y sirve de contraste al flujo de elaboracion.
- **Open Questions:** Reparacion historica del bloque approvals (I1) y subgates no desplegados; documentar el flujo vigente sin inventar comportamiento.
- **Expected Result:** SSD, contratos, DSD y UCR de UC02 persistidos y trazados al ranking.

### S3 - UC01 Iniciar un proyecto UP

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC01.
- **Description:** Flujo de inicio de proyecto: deteccion de stack, copia del seed del metodo, alta del dominio en el router y estado inicial.
- **Questions Resolved:** Ranking 7 (7) entre los UC aun no elaborados.
- **Open Questions:** Limites de deteccion de stack por CLI; dejar supuestos explicitos en el SSD.
- **Expected Result:** SSD y Operation Contracts de UC01.

### S4 - UC04 Ejecutar una iteracion de construccion

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC04 con TBD explicitos.
- **Description:** Flujo planificado de una iteracion de construccion; los manifiestos y contratos de fase aun no existen en v1.
- **Questions Resolved:** Ranking 7 (7); es la siguiente fase logica del framework y su ausencia es un hueco conocido (EP-005).
- **Open Questions:** No hay manifiestos de construccion: los pasos no definidos se marcan TBD y el contrato describe solo el flujo esperado.
- **Expected Result:** SSD y Operation Contracts de UC04 con TBD explicitos.

### S5 - UC07 Recuperar el contexto de trabajo

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC07.
- **Description:** Recuperacion tras compactacion o nueva sesion: router, dominio activo, state, ultimas notas del journal e indice de artefactos.
- **Questions Resolved:** Ranking 7 (7); la recuperacion decide si el trabajo sobrevive a la compactacion.
- **Open Questions:** El indice derivado puede faltar o estar obsoleto; documentar comportamiento de reconstruccion.
- **Expected Result:** SSD y Operation Contracts de UC07.

### S6 - UC09 Resolver el paso actual

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC09.
- **Description:** Resolucion del paso actual: current_step si sigue pendiente; si no, primer paso pendiente; carga del contrato escogido.
- **Questions Resolved:** Ranking 7 (7); regla transversal de la que depende todo paso.
- **Open Questions:** Estados de transicion y pasos omitidos por tailoring; registrar la regla vigente.
- **Expected Result:** SSD y Operation Contracts de UC09.

### S7 - UC12 Extender el flujo

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC12.
- **Description:** Extension del flujo: nuevo paso con contrato/rubrica/skill, ajuste de manifiestos y gates, y comprobacion de coherencia mapa-manifiesto.
- **Questions Resolved:** Ranking 7 (7); la extensibilidad es un driver de arquitectura de E1.
- **Open Questions:** Cambios de codigo fuera de alcance; documentar el procedimiento declarativo.
- **Expected Result:** SSD y Operation Contracts de UC12.

### S8 - UC14 Verificar la paridad del metodo

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC14.
- **Description:** Verificacion de paridad entre copia host y seed del esquema, separando diferencias de contenido de las de formato.
- **Questions Resolved:** Ranking 7 (7); el metodo se distribuye como submodulo y la paridad es critica.
- **Open Questions:** BOM/fin de linea solo avisan; confirmar alcance de la comparacion.
- **Expected Result:** SSD y Operation Contracts de UC14.

### S9 - UC15 Instalar y actualizar el framework

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC15.
- **Description:** Instalacion y actualizacion del framework como submodulo versionado, con verificacion de lo instalado frente a lo declarado.
- **Questions Resolved:** Ranking 7 (7); es la via de adopcion del framework por proyectos consumidores.
- **Open Questions:** Falta definir el modelo de gobernanza de versiones; registrar como cuestion abierta.
- **Expected Result:** SSD y Operation Contracts de UC15.

### S10 - UC05 Ejecutar la transicion

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC05 con TBD explicitos.
- **Description:** Flujo planificado de transicion: despliegue, migracion, formacion y estabilizacion con aprobaciones y evidencia; sin manifiestos en v1.
- **Questions Resolved:** Ranking 14 (6); cierra el mapa de fases planificadas.
- **Open Questions:** No hay manifiestos de transicion: pasos no definidos quedan TBD (EP-005).
- **Expected Result:** SSD y Operation Contracts de UC05 con TBD explicitos.

### S11 - UC13 Portar el flujo a otro CLI

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC13.
- **Description:** Portabilidad del flujo a otro CLI: descripcion de comandos, skills y subagentes, adaptador y mismo contrato de paso.
- **Questions Resolved:** Ranking 15 (5); driver de portabilidad de E1.
- **Open Questions:** El contrato de adaptador no esta documentado; describir la superficie minima sin fijar un CLI concreto.
- **Expected Result:** SSD y Operation Contracts de UC13.

### S12 - UC16 Publicar una version del framework

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC16.
- **Description:** Publicacion de una revision del framework: paridad verde, cierre de iteracion con historial y etiqueta de revision consumible.
- **Questions Resolved:** Ranking 15 (5); completa el ciclo de vida del framework.
- **Open Questions:** El modelo de gobernanza open-source sigue sin decidir; dejarlo como supuesto.
- **Expected Result:** SSD y Operation Contracts de UC16.

### S13 - UC17 Consultar el estado del proceso

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC17.
- **Description:** Consulta del estado del proceso: dominio activo, fase, iteracion, paso actual y artefactos pendientes; distincion con varios dominios.
- **Questions Resolved:** Ranking 15 (5); lectura necesaria para supervision sin interrumpir el flujo.
- **Open Questions:** Ambiguedad de dominio en sesiones concurrentes; referenciar pin de sesion.
- **Expected Result:** SSD y Operation Contracts de UC17.

### S14 - UC18 Consultar la evidencia de aprobaciones

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC18.
- **Description:** Consulta de evidencia de aprobaciones: pasos aprobados, token, fecha y decisiones registradas en journal.
- **Questions Resolved:** Ranking 18 (5); valor de auditoria del metodo.
- **Open Questions:** La consulta es de solo lectura; no define persistencia nueva.
- **Expected Result:** SSD y Operation Contracts de UC18.

---

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | E2 Iteration Plan, revision del ranking y apertura del registro E2 en el ledger | S1-S14 | 1.0 | 1.0 | Driver |  |
| T2 | Domain | Refinamiento del Domain Model/Semantics/Invariants para conceptos nuevos de S1-S14 | S1-S14 | 2.0 | 3.0 | Driver |  |
| T3 | Requirements | 14 SSDs de S1-S14 | S1-S14 | 4.0 | 7.0 | Driver |  |
| T4 | Requirements | Operation Contracts de S1-S14 y postcondiciones | S1-S14 | 5.0 | 12.0 | Driver |  |
| T5 | Design | Domain-to-Design Transition Map E2 (9A) con asignacion de postcondiciones | S1-S2 | 1.5 | 13.5 | Driver |  |
| T6 | Design | DSD y class diagrams de escenarios para S1 UC08 y S2 UC02 (9B) | S1, S2 | 2.5 | 16.0 | Driver |  |
| T7 | Design | UCR de S1 UC08 y S2 UC02 con SVGs embebidos (10) | S1, S2 | 2.0 | 18.0 | Driver |  |
| T8 | Design | Actualizacion de diagramas de paquetes/clases afectados | S1-S2 | 1.5 | 19.5 | Driver |  |
| T9 | Architecture | Architectural Analysis E2, Decisions/memos/SS refinement e History E2 (7) | S1-S14 | 2.5 | 22.0 | Driver |  |
| T10 | Architecture | SW Architecture Document E2, Process Views y Architecture Delta E2 (13) | S1-S14 | 2.5 | 24.5 | Driver | Design Decisions ya cubre D01-D12; anadir solo si hay decision nueva |
| T11 | Review | Validacion por paso (validate_step, links, PlantUML, design-consistency) | S1-S14 | 2.0 | 26.5 | Navigator |  |
| T12 | Closure | Cycle close 17, history/flow audit 18 y verificacion de cobertura para 19 | S1-S14 | 1.5 | 28.0 | Driver |  |

---

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 28
- **Planned Buffer:** 12
- **Remaining Capacity:** 12
- **Scope Cut Line:** si la estimacion crece, primero se recortan S11-S14 (UC13, UC16, UC17, UC18) y despues S10/S4 se dejan en TBD; nunca se recorta S1-S2 full. Cualquier recorte de cobertura se negocia antes de intentar cerrar la fase.

---

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: 14 UCs en una sola time box | Risk | Sobrecarga y cobertura incompleta | S1-S2 full; S3-S14 slices de SSD+contratos; cut line explicita |
| R2: UC04 y UC05 v1 pendientes sin manifiestos | Risk | Contratos especulativos | Documentar flujo intencional con TBD y referencia a EP-005 |
| R3: Calibracion con n=1 y confianza baja | Risk | Estimacion poco fiable | Usar rango 0.5-0.5 solo como referencia; recalibrar con ledger E2 |
| R4: Deuda E1 EP-001..EP-006 abierta | Risk | Drift entre documentacion e implementacion | Mantener como riesgo/deuda; E2 no cambia codigo |
| R5: Cobertura 18/18 depende de 14 SSDs+contratos | Risk | No poder cerrar fase | Trazabilidad por Scope ID/UC ID; verificar en cierre |
| R6: Exportacion SVG de los nuevos DSD/UCR | Risk | Imagenes rotas | Reutilizar exportador corregido; verificar 0 imagenes rotas antes de OK 10 |
| R7: Deriva ranking-modelo-plan | Risk | Trazabilidad rota | Revision del ranking en T1; validar trace y enlaces en cada paso |

---

## Iteration Exit Criteria

- Los 14 UCs de S1-S14 con SSD y Operation Contracts persistidos y trazados a su fila del ranking.
- S1 UC08 y S2 UC02 con DSD y UCR persistidos y trazados; 18/18 UCs con cobertura de elaboracion (SSD+contratos) -> 100 % del Use Case Model.
- Domain Model/Semantics/Invariants refinados si aparecen conceptos nuevos; Architectural Analysis, History, memos y Supplementary Specification actualizados.
- SW Architecture Document actualizado con delta E2 y Logic View/Transition Map E2 persistidos; validaciones de paso, enlaces y PlantUML en verde.
- Pasos 17-18 cerrados con ledger E2 (reliability, dias efectivos), historial y flow audit; verificar cobertura antes de solicitar cierre de fase (paso 19).

---

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | DSD y UCR de S3-S14 (UC01, UC04, UC05, UC07, UC09, UC12, UC13, UC14, UC15, UC16, UC17, UC18) | Solo S1-S2 son full por el 10 % de analisis detallado; los slices de SSD+contratos cubren la cobertura de requisitos |
| D2 | Pasos 5 (UI), 11 (reviewer pass), 12 (Data Model/JPA), 14A-14D (TDD/ATDD), 15 (ranking rewrite) y 16 (fully dressed) | Tailoring del dominio aprobado en E1: sin UI, sin base de datos y sin codigo nuevo |
| D3 | Implementar EP-001..EP-006 (contencion, placeholders, validacion estructural, hash agregado, manifiestos de construccion/transicion, atomicidad estricta) | E2 es recuperacion documental; la deuda se registra y sigue abierta |
| D4 | Manifiestos y contratos de construccion/transicion (UC04, UC05) | EP-005: v1 aun no los define; los slices los dejan en TBD |

---

## Notes

- Disponibilidad asumida de 40 h (20 Navigator + 20 Driver) igual que en E1; confirmar si cambia la ventana.
- E2 arranca tras la decision del navegador de no cerrar la fase con cobertura 4/18 (Opcion B); `start_ref` de E2 es el commit de transicion `d14954abf4d703b045f07af602509154c227b8ab` (d14954a).
- No hay codigo nuevo: la validacion de scripts existentes (`test_gates.py`, `test_paths.py`, `check_parity.py`) es evidencia de soporte, no gate de calidad.
- Los UCR de S1-S2 seguiran la misma convencion de imagenes SVG en `.agents/out/...` que E1; verificar 46+ imagenes antes de cerrar.
