# Iteration Plan - E4

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for E4: cover the next three pending ranking items (UC12, UC14, UC15) to advance elaboration coverage from 10/18 to 13/18. | js-rom |

## Iteration Context

- **Iteration:** E4
- **Phase:** elaboration
- **Time Box:** 2 días laborables (15,5 h de tareas calibradas ≈ 1,94 días de 8 h)
- **Start Date:** 2026-12-17
- **End Date:** 2026-12-18
- **Iteration Goal:** cubrir los tres siguientes casos de uso pendientes del ranking (S1 UC12, S2 UC14, S3 UC15) para avanzar la cobertura de elaboracion de 10/18 a 13/18, con DSD/UCR completos en S1 y S2 y slice de analisis en S3. Los 5 UCs restantes se difieren a E5+.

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
| S1 | Medium | Use Case | UC12 Extender el flujo | Ranking 7 (7); anadir un paso, skill o rubrica toca contrato, manifiesto, gates y paridad. | Full: SSD, Operation Contracts, DSD y UCR. |
| S2 | Medium | Use Case | UC14 Verificar la paridad del método | Ranking 7 (7); separa diferencias de contenido de las de formato y protege la distribucion del metodo. | Full: SSD, Operation Contracts, DSD y UCR. |
| S3 | Medium | Use Case | UC15 Instalar y actualizar el framework | Ranking 7 (7); camino de adopcion como submodulo git y comprobacion de lo instalado frente a lo declarado. | Slice: SSD y Operation Contracts. |

The `Scope ID` is stable for the iteration. The Test Plan, the Acceptance Test Plan and the Iteration Verification use it as the traceability key.

E3 dejo la cobertura en 10/18 (E1: 4 UCs; E2: 3 UCs; E3: 3 UCs). E4 selecciona los tres siguientes UC pendientes del ranking confirmados por el navegador: UC12, UC14 y UC15. Los otros 5 UC quedan diferidos a E5+. No se cambian prioridades del ranking.

---

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E4 no produce codigo (tailoring: pasos 14A-14D fuera del alcance de la iteracion).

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
| S1 | UC12 Extender el flujo | UC12 | full | Yes |
| S2 | UC14 Verificar la paridad del método | UC14 | full | Yes |
| S3 | UC15 Instalar y actualizar el framework | UC15 | slice | Yes |

---

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations History` + `Elaboration Iterations Ledger`, cutoff `2026-12-17` |
| Sample iterations | `E1`, `E2`, `E3` |
| Sample UCs | `10` (E1: 4; E2: 3; E3: 3) |
| Effective days per UC | `0.50` E1 (2 dias / 4 UCs); `0.67` E2 (2 dias / 3 UCs); `0.33` E3 (1 dia / 3 UCs); media `0.50` |
| Median days per UC | `0.50` |
| Weighted average days per UC | `0.50` (5 dias efectivos / 10 UCs) |
| Range | `0.33-0.67` |
| Applied to | `S1-S3` (3 UCs: UC12, UC14, UC15) |
| Adjustment | E4 reutiliza Domain Model, Logical View, patrones y arquitectura de E1-E3; S1 UC12 y S2 UC14 full requieren SSD, contratos, DSD y UCR; S3 UC15 slice con SSD y contratos; la estimacion por tareas (15,5 h) fija el timebox de 2 dias laborables |
| Calibrated estimate | `1.50 dias efectivos` (3 UCs x 0.50; ponderado 1.50) |
| Reconciliation with task breakdown | 15.5 h (1.94 dias de 8 h) frente a 1.50 dias efectivos historicos: **+29 %**, dentro del margen del 30 %. La estimacion incluye el coste fijo de la iteracion (pasos 7, 13, 17-18) repartido entre solo 3 UCs. Muestra n=3 con confianza media: referencia razonable pero rango amplio. |
| Confidence | Medium - tres iteraciones historicas (E1, E2, E3) y 10 UCs; rango 0.33-0.67 y muestra pequena, no predictiva al dia |

**Convencion de timebox E4 (leccion E3 -> E4):** el Time Box se deriva de la estimacion de horas de las tareas ya calibradas (15,5 h ≈ 1,94 dias de 8 h → 2 dias laborables, 2026-12-17 a 2026-12-18), en lugar de una ventana fija de dos semanas. El buffer de 10 h cubre la diferencia entre el timebox y la capacidad disponible.

---

## Selected Work Detail

### S1 - UC12 Extender el flujo

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, contratos, DSD y UCR de UC12 persistidos y trazados al ranking.
- **Description:** Extension declarativa del metodo: anadir un paso con su contrato, o una skill o rubrica, ajustar el manifiesto de maquina y los gates y comprobar que los identificadores cuadran entre el mapa legible y el manifiesto; el metodo sigue siendo coherente y ejecutable.
- **Questions Resolved:** Ranking 7 (7); es el siguiente UC pendiente del ranking y toca contratos, manifiestos y checks, por lo que conviene modelarlo completo.
- **Open Questions:** El alta de pasos no debe requerir cambios de codigo; confirmar el reparto entre contrato de paso, skill y rubrica y el alcance exacto del manifiesto legible frente al de maquina.
- **Expected Result:** SSD, Operation Contracts, DSD y UCR de UC12 persistidos y trazados al ranking.

### S2 - UC14 Verificar la paridad del método

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, contratos, DSD y UCR de UC14 persistidos y trazados al ranking.
- **Description:** Comparacion de la copia del proyecto con la que viaja en el submodulo; se senalan ficheros ausentes o distintos y se separan las diferencias de contenido de las de formato; sin paridad verde el cambio no se da por terminado.
- **Questions Resolved:** Ranking 7 (7); hay evidencia de defecto previo corregido y `check_parity` ya lo protege.
- **Open Questions:** Confirmar que BOM/EOL solo avisan y que la comparacion no se limita a `schema.yaml`; documentar el alcance de ficheros comparados sin inventar perfiles nuevos.
- **Expected Result:** SSD, Operation Contracts, DSD y UCR de UC14 persistidos y trazados al ranking.

### S3 - UC15 Instalar y actualizar el framework

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC15.
- **Description:** El proyecto consumidor incorpora el metodo como submodulo versionado; al instalar hereda metodo y ejecucion en la misma revision; al actualizar recibe cambios sin reescribir sus artefactos y puede comprobar que lo instalado coincide con lo declarado.
- **Questions Resolved:** Ranking 7 (7); es la via de adopcion del framework y un fallo de instalacion detiene el producto.
- **Open Questions:** El modelo de gobernanza de versiones no esta decidido; no existe script de instalacion; dejar supuestos explicitos en el SSD y limitar el alcance a slice.
- **Expected Result:** SSD y Operation Contracts de UC15 persistidos y trazados al ranking.

---

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | E4 Iteration Plan, revision del ranking y apertura del registro E4 en el ledger | S1-S3 | 1.0 | 1.0 | Driver |  |
| T2 | Domain | Refinamiento del Domain Model/Semantics/Invariants para extension del flujo, paridad e instalacion/actualizacion | S1-S3 | 1.0 | 2.0 | Driver |  |
| T3 | Requirements | 3 SSDs de S1-S3 (UC12, UC14, UC15) | S1-S3 | 1.0 | 3.0 | Driver |  |
| T4 | Requirements | 3 Operation Contracts de S1-S3 y postcondiciones | S1-S3 | 1.5 | 4.5 | Driver |  |
| T5 | Design | Domain-to-Design Transition Map E4 (9A) con asignacion de postcondiciones | S1-S3 | 1.0 | 5.5 | Driver |  |
| T6 | Design | DSD y class diagrams de escenarios para S1 UC12 y S2 UC14 (9B) | S1, S2 | 2.0 | 7.5 | Driver |  |
| T7 | Design | UCR de S1 UC12 y S2 UC14 con SVGs embebidos (10) | S1, S2 | 2.0 | 9.5 | Driver |  |
| T8 | Design | Actualizacion de diagramas de paquetes/clases afectados | S1-S3 | 0.5 | 10.0 | Driver |  |
| T9 | Architecture | Architectural Analysis E4, Decisions/memos/SS refinement e History E4 (7) | S1-S3 | 1.5 | 11.5 | Driver |  |
| T10 | Architecture | SW Architecture Document E4, Process Views y Architecture Delta E4 (13) | S1-S3 | 1.5 | 13.0 | Driver | Design Decisions se actualiza solo si hay decision nueva |
| T11 | Review | Validacion por paso (validate_step, links, PlantUML, design-consistency) | S1-S3 | 1.0 | 14.0 | Navigator |  |
| T12 | Closure | Cycle close 17, history/flow audit 18 y verificacion de cobertura | S1-S3 | 1.5 | 15.5 | Driver |  |

---

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 15.5
- **Planned Buffer:** 10
- **Remaining Capacity:** 14.5
- **Time Box:** 2 días laborables (2026-12-17 a 2026-12-18), derivado de las 15,5 h de tareas calibradas (≈ 1,94 días de 8 h); no es una ventana fija de dos semanas.
- **Scope Cut Line:** si la estimacion crece, se recorta primero T8 (actualizacion de logical view) y despues S3 UC15 pasa a SSD sin contrato completo; S1 y S2 no se recortan. Cualquier recorte de cobertura se negocia antes de cerrar la iteracion.

---

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: 3 UCs con alcance acotado y 5 diferidos | Risk | Expectativa de cierre de fase | Registrar la cobertura 13/18 al cierre y planificar E5+ para los 5 UCs restantes |
| R2: Calibracion n=3 (confianza media, rango 0.33-0.67) | Risk | Estimacion con rango amplio | Referencia 1.50 dias; reconciliacion +29 % dentro del margen; timebox derivado de 15,5 h de tareas; recalibrar con E4 |
| R3: Deuda E1-E3 EP-001..EP-009 abierta | Risk | Drift documentacion-implementacion | Mantener como riesgo/deuda; E4 no cambia codigo; EP-005 limita construccion/transicion |
| R4: Exportacion SVG de los nuevos DSD/UCR | Risk | Imagenes rotas | Reutilizar exportador corregido; verificar 0 imagenes rotas antes de OK 10 |
| R5: Trazabilidad ranking-modelo-plan | Risk | Huecos de trazabilidad | Cada Scope ID traza a una fila del ranking; validar trace y enlaces en cada paso |
| R6: Tailoring de pasos 5, 11, 12, 14A-14D, 15 y 16 | Risk | Precondiciones de manifiesto sin aprobar en gates 13 y 17 | Registrar 13 y 17 con `--allow-any` y justificarlo en journal, como en E1-E3 |
| R7: Timebox derivado de horas de tareas | Risk | Cambios de estimacion despues del paso 1 | Mantener la convencion E3 -> E4 y replanificar el timebox antes de cerrar el plan si cambia el desglose |

---

## Iteration Exit Criteria

- S1 UC12 y S2 UC14 full: SSD, Operation Contracts, DSD y UCR persistidos y trazados al ranking.
- S3 UC15 slice: SSD y Operation Contracts persistidos y trazados al ranking.
- Cobertura global al cierre: 13/18 UCs (10 de E1-E3 + 3 de E4 = 72,2 %); los 5 UCs restantes quedan diferidos a E5+.
- Domain Model/Semantics/Invariants refinados para extension del flujo, paridad e instalacion/actualizacion; Architectural Analysis History, memos y SS actualizados; SW Architecture Document y delta E4 persistidos.
- Pasos 17-18 cerrados con ledger E4 (reliability, dias efectivos), historial y flow audit; el paso 19 no solicita cierre de fase porque la cobertura < 100 %.

---

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | UCs restantes: UC05, UC13, UC16, UC17, UC18 (5 UCs) | Confirmacion del navegador: E4 solo cubre los 3 siguientes UC pendientes del ranking; el resto se planifica en E5+ |
| D2 | DSD y UCR de S3 UC15 | Solo S1 y S2 son full; el slice de SSD+contratos es suficiente en esta iteracion |
| D3 | Pasos 5 (UI), 11 (reviewer pass), 12 (Data Model/JPA), 14A-14D (TDD/ATDD), 15 (ranking rewrite) y 16 (fully dressed) | Tailoring del dominio aprobado en E1: sin UI, sin base de datos y sin codigo nuevo |
| D4 | Implementar EP-001..EP-009 | E4 es recuperacion documental; la deuda se registra y sigue abierta |
| D5 | Manifiestos y contratos de construccion/transicion (UC04, UC05) | EP-005: v1 aun no los define; UC05 queda diferido a E5+ y UC04 ya tiene slice en E3 |

---

## Notes

- Disponibilidad asumida de 40 h (20 Navigator + 20 Driver) igual que en E1-E3; confirmar si cambia la ventana.
- E4 arranca tras la decision del navegador de no cerrar la fase con cobertura 10/18; `start_ref` de E4 es el commit de transicion `b5e69c90f08c70ac483e1b74c9d44ab40a9ec809` (b5e69c9).
- Confirmacion del navegador: alcance limitado a los tres siguientes UC pendientes del ranking (UC12, UC14, UC15); los otros 5 se difieren a E5+.
- Calibracion E1+E2+E3: 3 iteraciones, 10 UCs, 5 dias efectivos, mediana 0.50, ponderada 0.50, rango 0.33-0.67, confianza media. Estimacion calibrada 1.50 dias; reconciliacion con 15.5 h: +29 %.
- Timebox E4: 2 dias laborables (2026-12-17..2026-12-18) derivado de la estimacion de horas de las tareas calibradas (15.5 h ≈ 1.94 dias de 8 h), aplicando la leccion E3 -> E4.
- No hay codigo nuevo: la validacion de scripts existentes (`test_gates.py`, `test_paths.py`, `check_parity.py`) es evidencia de soporte, no gate de calidad.
- Los UCR de S1-S2 seguiran la misma convencion de imagenes SVG en `.agents/out/...` que E1-E3; verificar 0 imagenes rotas antes de cerrar.
- Los gates 13 y 17 se registran con `--allow-any` por el tailoring de los pasos 11-12 y 14A-16; la justificacion queda en el journal, sin modificar manifiestos.
