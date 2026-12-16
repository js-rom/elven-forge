# Iteration Plan - E2

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-16 | First draft for E2. | js-rom |
| Iteration revision 1 | 2026-12-16 | Navigator correction: scope reduced to the top three pending ranking items (UC08, UC02, UC01); 11 use cases deferred. | js-rom |

## Iteration Context

- **Iteration:** E2
- **Phase:** elaboration
- **Time Box:** 2 semanas
- **Start Date:** 2026-12-16
- **End Date:** 2026-12-29
- **Iteration Goal:** cubrir los tres primeros casos de uso pendientes del ranking (S1 UC08, S2 UC02, S3 UC01) para avanzar la cobertura de elaboracion de 4/18 a 7/18, con DSD/UCR completos en S1 y S2 y slice de analisis en S3. Los 11 UCs restantes se difieren a iteraciones posteriores.

---

## Team Availability

| Member | Role | Available Hours | Notes |
| :--- | :--- | ---: | :--- |
| Desarrollador | Navigator | 20 | ~2 h/dia de revision y gates (asuncion de E1) |
| Agente | Driver | 20 | misma ventana de sesion que el navegador |
| **Total** |  | **40** | |

---

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | High | Use Case | UC08 Gestionar los dominios del repositorio | Ranking 4 (9); resolucion por router, config_path, artifacts_root y varios dominios activos. | Full: SSD, Operation Contracts, DSD y UCR. |
| S2 | High | Use Case | UC02 Ejecutar la fase de inception | Ranking 6 (8); flujo de arranque con aprobaciones, persistencia en lote, cierre y handoff. | Full: SSD, Operation Contracts, DSD y UCR. |
| S3 | Medium | Use Case | UC01 Iniciar un proyecto UP | Ranking 7 (7); deteccion de stack, copia del seed, alta en router y estado inicial. | Slice: SSD y Operation Contracts. |

The `Scope ID` is stable for the iteration. The Test Plan, the Acceptance Test Plan and the Iteration Verification use it as the traceability key.

Correccion del navegador sobre el paso 1: E2 selecciona **solo los tres primeros UC pendientes del ranking**: UC08 (puntuacion 9), UC02 (8) y UC01 (7). Los 11 UC restantes quedan diferidos a E3+.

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
| Applied to | `S1-S3` (3 UCs: UC08, UC02, UC01) |
| Adjustment | E2 reutiliza Domain Model, Logical View y arquitectura de E1; solo S1-S2 requieren DSD/UCR y S3 es slice de SSD+contratos |
| Calibrated estimate | `1.5 dias efectivos` (3 UCs x 0.5) |
| Reconciliation with task breakdown | 15.5 h (1.94 dias de 8 h) frente a 1.5 dias efectivos historicos: +29 %, dentro del margen del 30 %. La estimacion incluye el coste fijo de la iteracion (pasos 7, 13, 17-18) repartido entre solo 3 UCs; E1 repartio ese coste entre 4 UCs. Muestra n=1 con confianza baja: referencia no predictiva. |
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
- **Questions Resolved:** Segundo UC pendiente con mayor puntuacion (8); comparte gate y persistencia con E1.
- **Open Questions:** Reparacion historica del bloque approvals (I1) y subgates no desplegados; documentar el flujo vigente sin inventar comportamiento.
- **Expected Result:** SSD, contratos, DSD y UCR de UC02 persistidos y trazados al ranking.

### S3 - UC01 Iniciar un proyecto UP

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC01.
- **Description:** Flujo de inicio de proyecto: deteccion de stack, copia del seed del metodo, alta del dominio en el router y estado inicial.
- **Questions Resolved:** Tercer UC pendiente del ranking (7, 7).
- **Open Questions:** Limites de deteccion de stack por CLI; dejar supuestos explicitos en el SSD.
- **Expected Result:** SSD y Operation Contracts de UC01.

---

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | E2 Iteration Plan (revision de alcance), revision del ranking y actualizacion del registro E2 en el ledger | S1-S3 | 1.0 | 1.0 | Driver |  |
| T2 | Domain | Refinamiento del Domain Model/Semantics/Invariants para Router, SessionBinding y cierre de inception | S1-S3 | 1.0 | 2.0 | Driver |  |
| T3 | Requirements | 3 SSDs de S1-S3 (UC08, UC02, UC01) | S1-S3 | 1.0 | 3.0 | Driver |  |
| T4 | Requirements | 3 Operation Contracts de S1-S3 y postcondiciones | S1-S3 | 1.5 | 4.5 | Driver |  |
| T5 | Design | Domain-to-Design Transition Map E2 (9A) con asignacion de postcondiciones | S1-S3 | 1.0 | 5.5 | Driver |  |
| T6 | Design | DSD y class diagrams de escenarios para S1 UC08 y S2 UC02 (9B) | S1, S2 | 2.0 | 7.5 | Driver |  |
| T7 | Design | UCR de S1 UC08 y S2 UC02 con SVGs embebidos (10) | S1, S2 | 2.0 | 9.5 | Driver |  |
| T8 | Design | Actualizacion de diagramas de paquetes/clases afectados | S1, S2 | 0.5 | 10.0 | Driver |  |
| T9 | Architecture | Architectural Analysis E2, Decisions/memos/SS refinement e History E2 (7) | S1-S3 | 1.5 | 11.5 | Driver |  |
| T10 | Architecture | SW Architecture Document E2, Process Views y Architecture Delta E2 (13) | S1-S3 | 1.5 | 13.0 | Driver | Design Decisions se actualiza solo si hay decision nueva |
| T11 | Review | Validacion por paso (validate_step, links, PlantUML, design-consistency) | S1-S3 | 1.0 | 14.0 | Navigator |  |
| T12 | Closure | Cycle close 17, history/flow audit 18 y verificacion de cobertura | S1-S3 | 1.5 | 15.5 | Driver |  |

---

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 15.5
- **Planned Buffer:** 10
- **Remaining Capacity:** 14.5
- **Scope Cut Line:** si la estimacion crece, se recorta primero T8 (actualizacion de logical view) y despues S3 UC01 pasa a SSD sin contrato completo; S1 y S2 no se recortan. Cualquier recorte de cobertura se negocia antes de cerrar la iteracion.

---

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: 3 UCs con alcance acotado y 11 diferidos | Risk | Expectativa de cierre de fase | Registrar la cobertura 7/18 al cierre y planificar E3+ para los 11 UCs restantes |
| R2: UC08 depende de decision sobre validacion estructural/contencion | Risk | No se implementa codigo en E2 | Registrar EP-001 y EP-003 como deuda/riesgo |
| R3: Calibracion n=1 (confianza baja) | Risk | Estimacion poco fiable | Referencia 1.5 dias; reconciliacion +29 % dentro del margen; recalibrar con E2 |
| R4: Deuda E1 EP-001..EP-006 abierta | Risk | Drift documentacion-implementacion | Mantener como riesgo/deuda; E2 no cambia codigo |
| R5: Exportacion SVG de los nuevos DSD/UCR | Risk | Imagenes rotas | Reutilizar exportador corregido; verificar 0 imagenes rotas antes de OK 10 |
| R6: Trazabilidad ranking-modelo-plan | Risk | Huecos de trazabilidad | Cada Scope ID traza a una fila del ranking; validar trace y enlaces en cada paso |

---

## Iteration Exit Criteria

- S1 UC08 y S2 UC02 full: SSD, Operation Contracts, DSD y UCR persistidos y trazados al ranking.
- S3 UC01 slice: SSD y Operation Contracts persistidos y trazados al ranking.
- Cobertura global al cierre: 7/18 UCs (4 de E1 + 3 de E2 = 38,9 %); los 11 UCs restantes quedan diferidos a E3+.
- Domain Model/Semantics/Invariants refinados para Router, SessionBinding y cierre de inception; Architectural Analysis History, memos y SS actualizados; SW Architecture Document y delta E2 persistidos.
- Pasos 17-18 cerrados con ledger E2 (reliability, dias efectivos), historial y flow audit; el paso 19 no solicita cierre de fase porque la cobertura < 100 %.

---

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | UCs restantes: UC04, UC07, UC09, UC12, UC14, UC15, UC05, UC13, UC16, UC17, UC18 (11 UCs) | Correccion del navegador: E2 solo cubre los 3 primeros pendientes del ranking; el resto se planifica en E3+ |
| D2 | DSD y UCR de S3 UC01 | Solo S1-S2 son full; el slice de SSD+contratos es suficiente en esta iteracion |
| D3 | Pasos 5 (UI), 11 (reviewer pass), 12 (Data Model/JPA), 14A-14D (TDD/ATDD), 15 (ranking rewrite) y 16 (fully dressed) | Tailoring del dominio aprobado en E1: sin UI, sin base de datos y sin codigo nuevo |
| D4 | Implementar EP-001..EP-006 | E2 es recuperacion documental; la deuda se registra y sigue abierta |
| D5 | Manifiestos y contratos de construccion/transicion (UC04, UC05) | EP-005: v1 aun no los define y ambos UCs quedan diferidos |

---

## Notes

- Disponibilidad asumida de 40 h (20 Navigator + 20 Driver) igual que en E1; confirmar si cambia la ventana.
- E2 arranca tras la decision del navegador de no cerrar la fase con cobertura 4/18 (Opcion B); `start_ref` de E2 es el commit de transicion `d14954abf4d703b045f07af602509154c227b8ab` (d14954a).
- Correccion del navegador en PASO 1: el alcance se limita a los tres primeros UC pendientes del ranking (UC08, UC02, UC01); los otros 11 se difieren. La calibracion se recalcula para 3 UCs (1.5 dias de referencia).
- No hay codigo nuevo: la validacion de scripts existentes (`test_gates.py`, `test_paths.py`, `check_parity.py`) es evidencia de soporte, no gate de calidad.
- Los UCR de S1-S2 seguiran la misma convencion de imagenes SVG en `.agents/out/...` que E1; verificar 0 imagenes rotas antes de cerrar.
