# Iteration Plan - E3

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for E3: cover the next three pending ranking items (UC04, UC07, UC09) to advance elaboration coverage from 7/18 to 10/18. | js-rom |

## Iteration Context

- **Iteration:** E3
- **Phase:** elaboration
- **Time Box:** 2 semanas
- **Start Date:** 2026-12-17
- **End Date:** 2026-12-30
- **Iteration Goal:** cubrir los tres siguientes casos de uso pendientes del ranking (S1 UC04, S2 UC07, S3 UC09) para avanzar la cobertura de elaboracion de 7/18 a 10/18, con DSD/UCR completos en S2 y S3 y slice de analisis con TBD en S1. Los 8 UCs restantes se difieren a E4+.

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
| S1 | Medium | Use Case | UC04 Ejecutar una iteración de construcción | Ranking 7 (7); flujo v1 pendiente sin manifiestos ni contratos de paso de construccion (EP-005). | Slice: SSD y Operation Contracts con TBD explicitos de manifiestos. |
| S2 | Medium | Use Case | UC07 Recuperar el contexto de trabajo | Ranking 7 (7); recuperacion de posicion con router, state, journal e indice derivado; decide si el trabajo sobrevive a compactacion. | Full: SSD, Operation Contracts, DSD y UCR. |
| S3 | Medium | Use Case | UC09 Resolver el paso actual | Ranking 7 (7); regla de resolucion del paso actual y carga del contrato justo; de ella depende cada paso. | Full: SSD, Operation Contracts, DSD y UCR. |

The `Scope ID` is stable for the iteration. The Test Plan, the Acceptance Test Plan and the Iteration Verification use it as the traceability key.

E1 cubrio 4/18 casos de uso (UC11, UC06, UC10, UC03) y E2 3/18 (UC08, UC02, UC01). E3 selecciona los tres siguientes UC pendientes del ranking confirmados por el navegador: UC04, UC07 y UC09. Los otros 8 UC quedan diferidos a E4+. No se cambian prioridades del ranking.

---

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E3 no produce codigo (tailoring: pasos 14A-14D fuera del alcance de la iteracion).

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
| S1 | UC04 Ejecutar una iteración de construcción | UC04 | slice | Yes |
| S2 | UC07 Recuperar el contexto de trabajo | UC07 | full | Yes |
| S3 | UC09 Resolver el paso actual | UC09 | full | Yes |

---

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations History` + `Elaboration Iterations Ledger`, cutoff `2026-12-17` |
| Sample iterations | `E1`, `E2` |
| Sample UCs | `7` (E1: 4; E2: 3) |
| Effective days per UC | `0.50` E1 (2 dias / 4 UCs); `0.67` E2 (2 dias / 3 UCs); media `0.58` (2 iteraciones) |
| Median days per UC | `0.58` (0.5833) |
| Weighted average days per UC | `0.57` (4 dias efectivos / 7 UCs) |
| Range | `0.50-0.67` |
| Applied to | `S1-S3` (3 UCs: UC04, UC07, UC09) |
| Adjustment | E3 reutiliza Domain Model, Logical View, patrones y arquitectura de E1/E2; S1 UC04 es slice de SSD+contratos con TBD de manifiestos (EP-005); S2 UC07 y S3 UC09 full requieren SSD, contratos, DSD y UCR |
| Calibrated estimate | `1.75 dias efectivos` (3 UCs x 0.5833; ponderado 1.71) |
| Reconciliation with task breakdown | 15.5 h (1.94 dias de 8 h) frente a 1.75 dias efectivos historicos: +11 % (frente al ponderado 1.71: +13 %), dentro del margen del 30 %. La estimacion incluye el coste fijo de la iteracion (pasos 7, 13, 17-18) repartido entre solo 3 UCs. Muestra n=2 con confianza baja: referencia no predictiva. |
| Confidence | Low - dos iteraciones historicas (E1, E2) y 7 UCs; el umbral de confianza media exige al menos 3 iteraciones |

---

## Selected Work Detail

### S1 - UC04 Ejecutar una iteración de construcción

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC04 con TBD explicitos.
- **Description:** Flujo planificado de una iteracion de construccion sobre una arquitectura estabilizada: propuesta de paso, implementacion y verificacion del Agente, aprobacion del Desarrollador y cierre de la iteracion.
- **Questions Resolved:** Ranking 7 (7); es el siguiente UC pendiente del ranking. Su ausencia es un hueco conocido (EP-005): v1 no define manifiestos ni contratos de paso de construccion.
- **Open Questions:** No hay manifiestos de construccion ni contratos de fase; los pasos no definidos quedan TBD y el contrato describe solo el flujo esperado sin inventar comportamiento. No se implementan manifiestos en E3.
- **Expected Result:** SSD y Operation Contracts de UC04 con TBD explicitos y trazados al ranking.

### S2 - UC07 Recuperar el contexto de trabajo

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, contratos, DSD y UCR de UC07 persistidos y trazados al ranking.
- **Description:** Recuperacion tras compactacion o nueva sesion: lectura del router, identificacion del dominio activo, lectura del estado, ultimas notas del journal e indice derivado; devuelve donde se quedo el trabajo y que toca ahora.
- **Questions Resolved:** Ranking 7 (7); la correccion de la recuperacion decide si el trabajo sobrevive a la compactacion.
- **Open Questions:** El indice derivado puede faltar o estar obsoleto; documentar el comportamiento de reconstruccion o fallback y la ambiguedad de dominio sin inventar codigo. EP-003 (validacion estructural del estado) sigue abierta.
- **Expected Result:** SSD, contratos, DSD y UCR de UC07 persistidos y trazados al ranking.

### S3 - UC09 Resolver el paso actual

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, contratos, DSD y UCR de UC09 persistidos y trazados al ranking.
- **Description:** Resolucion del paso actual desde el estado del dominio: si `current_step` sigue pendiente se conserva; si no, se toma el primer paso pendiente; se carga unicamente el contrato del paso escogido.
- **Questions Resolved:** Ranking 7 (7); es una regla transversal de la que depende cada paso y comparte estado con UC06/UC11 y los flujos de fase.
- **Open Questions:** Los estados de transicion, los pasos omitidos por tailoring y los pasos sin gate deben documentarse segun la regla vigente; E3 no cambia el comportamiento.
- **Expected Result:** SSD, contratos, DSD y UCR de UC09 persistidos y trazados al ranking.

---

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | E3 Iteration Plan, revision del ranking y apertura del registro E3 en el ledger | S1-S3 | 1.0 | 1.0 | Driver |  |
| T2 | Domain | Refinamiento del Domain Model/Semantics/Invariants para recuperacion, resolucion del paso actual e iteracion de construccion | S1-S3 | 1.0 | 2.0 | Driver |  |
| T3 | Requirements | 3 SSDs de S1-S3 (UC04, UC07, UC09) | S1-S3 | 1.0 | 3.0 | Driver |  |
| T4 | Requirements | 3 Operation Contracts de S1-S3 y postcondiciones | S1-S3 | 1.5 | 4.5 | Driver |  |
| T5 | Design | Domain-to-Design Transition Map E3 (9A) con asignacion de postcondiciones | S1-S3 | 1.0 | 5.5 | Driver |  |
| T6 | Design | DSD y class diagrams de escenarios para S2 UC07 y S3 UC09 (9B) | S2, S3 | 2.0 | 7.5 | Driver |  |
| T7 | Design | UCR de S2 UC07 y S3 UC09 con SVGs embebidos (10) | S2, S3 | 2.0 | 9.5 | Driver |  |
| T8 | Design | Actualizacion de diagramas de paquetes/clases afectados | S1-S3 | 0.5 | 10.0 | Driver |  |
| T9 | Architecture | Architectural Analysis E3, Decisions/memos/SS refinement e History E3 (7) | S1-S3 | 1.5 | 11.5 | Driver |  |
| T10 | Architecture | SW Architecture Document E3, Process Views y Architecture Delta E3 (13) | S1-S3 | 1.5 | 13.0 | Driver | Design Decisions se actualiza solo si hay decision nueva |
| T11 | Review | Validacion por paso (validate_step, links, PlantUML, design-consistency) | S1-S3 | 1.0 | 14.0 | Navigator |  |
| T12 | Closure | Cycle close 17, history/flow audit 18 y verificacion de cobertura | S1-S3 | 1.5 | 15.5 | Driver |  |

---

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 15.5
- **Planned Buffer:** 10
- **Remaining Capacity:** 14.5
- **Scope Cut Line:** si la estimacion crece, se recorta primero T8 (actualizacion de logical view) y despues S1 UC04 pasa a SSD sin contrato completo; S2 y S3 no se recortan. Cualquier recorte de cobertura se negocia antes de cerrar la iteracion.

---

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: 3 UCs con alcance acotado y 8 diferidos | Risk | Expectativa de cierre de fase | Registrar la cobertura 10/18 al cierre y planificar E4+ para los 8 UCs restantes |
| R2: UC04 depende de manifiestos de construccion inexistentes (EP-005) | Risk | No se puede documentar comportamiento no definido | Dejar TBD explicitos en SSD/contratos y registrar EP-005 como deuda; no crear manifiestos en E3 |
| R3: Calibracion n=2 (confianza baja) | Risk | Estimacion poco fiable | Referencia 1.75 dias; reconciliacion +11 % dentro del margen; recalibrar con E3 |
| R4: Deuda E1/E2 EP-001..EP-006 abierta | Risk | Drift documentacion-implementacion | Mantener como riesgo/deuda; E3 no cambia codigo; EP-005 limita el alcance de UC04 |
| R5: Exportacion SVG de los nuevos DSD/UCR | Risk | Imagenes rotas | Reutilizar exportador corregido; verificar 0 imagenes rotas antes de OK 10 |
| R6: Trazabilidad ranking-modelo-plan | Risk | Huecos de trazabilidad | Cada Scope ID traza a una fila del ranking; validar trace y enlaces en cada paso |
| R7: Tailoring de pasos 5, 11, 12, 14A-14D, 15 y 16 | Risk | Precondiciones de manifiesto sin aprobar en gates 13 y 17 | Registrar 13 y 17 con `--allow-any` y justificarlo en journal, como en E1/E2 |

---

## Iteration Exit Criteria

- S1 UC04 slice: SSD y Operation Contracts con TBD explicitos persistidos y trazados al ranking.
- S2 UC07 y S3 UC09 full: SSD, Operation Contracts, DSD y UCR persistidos y trazados al ranking.
- Cobertura global al cierre: 10/18 UCs (7 de E1+E2 + 3 de E3 = 55,6 %); los 8 UCs restantes quedan diferidos a E4+.
- Domain Model/Semantics/Invariants refinados para recuperacion, resolucion del paso actual e iteracion de construccion; Architectural Analysis History, memos y SS actualizados; SW Architecture Document y delta E3 persistidos.
- Pasos 17-18 cerrados con ledger E3 (reliability, dias efectivos), historial y flow audit; el paso 19 no solicita cierre de fase porque la cobertura < 100 %.

---

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | UCs restantes: UC05, UC12, UC13, UC14, UC15, UC16, UC17, UC18 (8 UCs) | Confirmacion del navegador: E3 solo cubre los 3 siguientes UC pendientes del ranking; el resto se planifica en E4+ |
| D2 | DSD y UCR de S1 UC04 | Solo S2 y S3 son full; el slice de SSD+contratos con TBD es suficiente en esta iteracion |
| D3 | Pasos 5 (UI), 11 (reviewer pass), 12 (Data Model/JPA), 14A-14D (TDD/ATDD), 15 (ranking rewrite) y 16 (fully dressed) | Tailoring del dominio aprobado en E1: sin UI, sin base de datos y sin codigo nuevo |
| D4 | Implementar EP-001..EP-006 | E3 es recuperacion documental; la deuda se registra y sigue abierta |
| D5 | Manifiestos y contratos de construccion/transicion (UC04, UC05) | EP-005: v1 aun no los define; UC04 solo documenta el flujo esperado con TBD y UC05 queda diferido |

---

## Notes

- Disponibilidad asumida de 40 h (20 Navigator + 20 Driver) igual que en E1/E2; confirmar si cambia la ventana.
- E3 arranca tras la decision del navegador de no cerrar la fase con cobertura 7/18; `start_ref` de E3 es el commit de transicion `5464a4a2e9a5ea0ad654475bf068ed8403a16826` (5464a4a).
- Confirmacion del navegador: alcance limitado a los tres siguientes UC pendientes del ranking (UC04, UC07, UC09); los otros 8 se difieren a E4+. La calibracion se recalcula para 3 UCs (1.75 dias de referencia).
- No hay codigo nuevo: la validacion de scripts existentes (`test_gates.py`, `test_paths.py`, `check_parity.py`) es evidencia de soporte, no gate de calidad.
- Los UCR de S2-S3 seguiran la misma convencion de imagenes SVG en `.agents/out/...` que E1/E2; verificar 0 imagenes rotas antes de cerrar.
- Los gates 13 y 17 se registran con `--allow-any` por el tailoring de los pasos 11-12 y 14A-16; la justificacion queda en el journal, sin modificar manifiestos.
