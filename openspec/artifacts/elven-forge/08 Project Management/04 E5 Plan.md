# Iteration Plan - E5

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for E5: cover the next three pending ranking items (UC05, UC13, UC16) to advance elaboration coverage from 13/18 to 16/18. | js-rom |

## Iteration Context

- **Iteration:** E5
- **Phase:** elaboration
- **Time Box:** 2 días laborables (15,5 h de tareas ≈ 1,94 días de 8 h)
- **Start Date:** 2026-12-17
- **End Date:** 2026-12-18
- **Iteration Goal:** cubrir los tres siguientes casos de uso pendientes del ranking (S1 UC05, S2 UC13, S3 UC16) para avanzar la cobertura de elaboracion de 13/18 a 16/18, con slice de analisis en S1 y DSD/UCR completos en S2 y S3. Los 2 UCs restantes (UC17, UC18) se difieren a E6+.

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
| S1 | Medium | Use Case | UC05 Ejecutar la transición | Ranking 14 (6); camino de entrega con pasos de despliegue, migracion, formacion y estabilizacion; v1 sin manifiestos (EP-005). | Slice: SSD y Operation Contracts (manifiestos y contratos de transicion TBD). |
| S2 | Medium | Use Case | UC13 Portar el flujo a otro CLI | Ranking 15 (5); adaptar comandos, skills y subagentes a otro CLI manteniendo el mismo contrato de pasos. | Full: SSD, Operation Contracts, DSD y UCR. |
| S3 | Medium | Use Case | UC16 Publicar una versión del framework | Ranking 15 (5); publicar exige paridad verde, cierre de iteracion con historial y revision etiquetada reproducible. | Full: SSD, Operation Contracts, DSD y UCR. |

The `Scope ID` is stable for the iteration. The Test Plan, the Acceptance Test Plan and the Iteration Verification use it as the traceability key.

E4 dejo la cobertura en 13/18 (E1: 4 UCs; E2: 3 UCs; E3: 3 UCs; E4: 3 UCs). E5 selecciona los tres siguientes UC pendientes del ranking confirmados por el navegador: UC05, UC13 y UC16. Los otros 2 UC (UC17, UC18) quedan diferidos a E6+. No se cambian prioridades del ranking.

---

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E5 no produce codigo (tailoring: pasos 14A-14D fuera del alcance de la iteracion).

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
| S1 | UC05 Ejecutar la transición | UC05 | slice | Yes |
| S2 | UC13 Portar el flujo a otro CLI | UC13 | full | Yes |
| S3 | UC16 Publicar una versión del framework | UC16 | full | Yes |

---

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations History` + `Elaboration Iterations Ledger`, cutoff `2026-12-17` |
| Sample iterations | `E1`, `E2`, `E3`, `E4` |
| Sample UCs | `13` (E1: 4; E2: 3; E3: 3; E4: 3) |
| Effective days per UC | `0.50` E1 (2 dias / 4 UCs); `0.67` E2 (2 dias / 3 UCs); `0.33` E3 (1 dia / 3 UCs); `0.33` E4 (1 dia / 3 UCs); media `0.46` (6 / 13) |
| Median days per UC | `0.42` (0.4167) |
| Weighted average days per UC | `0.46` (6 dias efectivos / 13 UCs = 0.4615) |
| Range | `0.33-0.67` |
| Applied to | `S1-S3` (3 UCs: UC05, UC13, UC16) |
| Adjustment | E5 reutiliza Domain Model, Logical View, patrones y arquitectura de E1-E4; S1 UC05 slice con SSD y contratos (manifiestos de transicion TBD, EP-005); S2 UC13 y S3 UC16 full requieren SSD, contratos, DSD y UCR; la estimacion por tareas (15,5 h) fija el timebox de 2 dias laborables |
| Calibrated estimate | `1.25 dias efectivos` (3 UCs x 0.4167 mediana; ponderado 1.38 dias) |
| Reconciliation with task breakdown | 15.5 h (1.94 dias de 8 h) frente a 1.25 dias de mediana: **+55 %** sobre la mediana. Justificacion: el rango historico para 3 UCs es 1.00-2.00 dias y 1.94 cae dentro; el coste fijo de los pasos 7, 13, 17 y 18 se reparte entre solo 3 UCs; muestra n=4 con confianza media y alta varianza (0.33 en E3/E4 frente a 0.67 en E2). Se mantiene el estimado de tareas y el timebox de 2 dias. |
| Confidence | Medium - cuatro iteraciones historicas (E1-E4) y 13 UCs; rango 0.33-0.67 y muestra pequena, no predictiva al dia |

**Convencion de timebox E5 (leccion E3 -> E4):** el Time Box se deriva de la estimacion de horas de las tareas ya calibradas (15,5 h ≈ 1,94 dias de 8 h → 2 dias laborables, 2026-12-17 a 2026-12-18), en lugar de una ventana fija de dos semanas. El buffer de 10 h cubre la diferencia entre el timebox y la capacidad disponible.

---

## Selected Work Detail

### S1 - UC05 Ejecutar la transición

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** slice - SSD y Operation Contracts de UC05; manifiestos, contratos de paso y verificacion de transicion TBD por EP-005; sin DSD/UCR.
- **Description:** El Desarrollador prepara la entrega de lo construido; el sistema conduce los pasos de despliegue, migracion, formacion y estabilizacion, cada uno con su aprobación y su evidencia, y deja constancia de lo entregado. v1 pendiente: sin manifiestos todavia.
- **Questions Resolved:** Ranking 14 (6); es el siguiente UC pendiente del ranking y su definicion v1 depende de manifiestos aun ausentes, como UC04, por lo que se modela como slice de SSD y contratos con TBD explicitos.
- **Open Questions:** Manifiestos y contratos de transicion ausentes (EP-005); alcance exacto de los pasos de despliegue, migracion, formacion y estabilizacion y de la evidencia de entrega.
- **Expected Result:** SSD y Operation Contracts de UC05 persistidos y trazados al ranking, con TBD explicitos donde falte manifiesto.

### S2 - UC13 Portar el flujo a otro CLI

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, contratos, DSD y UCR de UC13 persistidos y trazados al ranking.
- **Description:** Portar el flujo a otro CLI: describir que ofrece ese CLI (comandos, skills, subagentes), mapearlo a un adaptador y comprobar que los pasos se ejecutan con el mismo contrato que en el adaptador de referencia; el metodo deja de depender de una herramienta concreta.
- **Questions Resolved:** Ranking 15 (5); el adaptador de referencia `AdapterSurface` ya existe y el modelo de adaptadores es el siguiente UC pendiente; conviene modelarlo completo.
- **Open Questions:** Perfiles concretos de CLI distintos de OpenCode; comandos, skills y subagentes expuestos por cada uno; mantener la independencia de proveedor sin fijar un CLI obligatorio (Drv-06/D10).
- **Expected Result:** SSD, Operation Contracts, DSD y UCR de UC13 persistidos y trazados al ranking.

### S3 - UC16 Publicar una versión del framework

- **Planning Unit:** Use Case
- **Parent Use Case:** -
- **Scenario Slice:** full - SSD, contratos, DSD y UCR de UC16 persistidos y trazados al ranking.
- **Description:** El Mantenedor decide que el metodo esta listo para terceros; comprueba que la paridad entre lo desarrollado y lo distribuido esta verde, cierra la iteracion con su historial y deja una revision etiquetada de la que los proyectos consumidores puedan partir. Publicar no es copiar ficheros: es declarar una revision coherente y reproducible.
- **Questions Resolved:** Ranking 15 (5); UC pendiente que cierra el ciclo de publicacion y combina paridad, cierre de iteracion e historial con una revision etiquetada.
- **Open Questions:** Gobernanza de versiones y release (EP-010); formato de la revision etiquetada y alcance exacto de la comprobacion de paridad; no duplicar responsabilidades de UC14, UC17 y UC18.
- **Expected Result:** SSD, Operation Contracts, DSD y UCR de UC16 persistidos y trazados al ranking.

---

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | E5 Iteration Plan, revision del ranking y apertura del registro E5 en el ledger | S1-S3 | 1.0 | 1.0 | Driver |  |
| T2 | Domain | Refinamiento del Domain Model/Semantics/Invariants para transicion, portabilidad CLI y publicacion | S1-S3 | 1.0 | 2.0 | Driver |  |
| T3 | Requirements | 3 SSDs de S1-S3 (UC05, UC13, UC16) | S1-S3 | 1.0 | 3.0 | Driver |  |
| T4 | Requirements | 3 Operation Contracts de S1-S3 y postcondiciones | S1-S3 | 1.5 | 4.5 | Driver |  |
| T5 | Design | Domain-to-Design Transition Map E5 (9A) con asignacion de postcondiciones | S1-S3 | 1.0 | 5.5 | Driver |  |
| T6 | Design | DSD y class diagrams de escenarios para S2 UC13 y S3 UC16 (9B) | S2, S3 | 2.0 | 7.5 | Driver |  |
| T7 | Design | UCR de S2 UC13 y S3 UC16 con SVGs embebidos (10) | S2, S3 | 2.0 | 9.5 | Driver |  |
| T8 | Design | Actualizacion de diagramas de paquetes/clases afectados | S1-S3 | 0.5 | 10.0 | Driver |  |
| T9 | Architecture | Architectural Analysis E5, Decisions/memos/SS refinement e History E5 (7) | S1-S3 | 1.5 | 11.5 | Driver |  |
| T10 | Architecture | SW Architecture Document E5, Process Views y Architecture Delta E5 (13) | S1-S3 | 1.5 | 13.0 | Driver | Design Decisions se actualiza solo si hay decision nueva |
| T11 | Review | Validacion por paso (validate_step, links, PlantUML, design-consistency) | S1-S3 | 1.0 | 14.0 | Navigator |  |
| T12 | Closure | Cycle close 17, history/flow audit 18 y verificacion de cobertura | S1-S3 | 1.5 | 15.5 | Driver |  |

---

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 15.5
- **Planned Buffer:** 10
- **Remaining Capacity:** 14.5
- **Time Box:** 2 días laborables (2026-12-17 a 2026-12-18), derivado de las 15,5 h de tareas calibradas (≈ 1,94 días de 8 h); no es una ventana fija de dos semanas.
- **Scope Cut Line:** si la estimacion crece, se recorta primero T8 (actualizacion de logical view) y despues S3 UC16 pasa a slice (SSD y contratos); S1 y S2 no se recortan. Cualquier recorte de cobertura se negocia antes de cerrar la iteracion.

---

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: 3 UCs con alcance acotado y 2 diferidos | Risk | Expectativa de cierre de fase | Registrar la cobertura 16/18 al cierre y planificar E6+ para UC17 y UC18 |
| R2: Calibracion n=4 (confianza media, rango 0.33-0.67) | Risk | Estimacion con rango amplio y +55 % sobre la mediana | Referencia 1.25 dias; reconciliacion justificada dentro del rango de 3 UCs (1.00-2.00 dias); timebox derivado de 15,5 h; recalibrar con E5 |
| R3: Deuda E1-E4 EP-001..EP-010 abierta | Risk | Drift documentacion-implementacion | Mantener como riesgo/deuda; E5 no cambia codigo; EP-005 limita UC05 y EP-010 la gobernanza de publicacion/instalacion |
| R4: Exportacion SVG de los nuevos DSD/UCR | Risk | Imagenes rotas | Reutilizar exportador corregido; verificar 0 imagenes rotas antes de OK 10 |
| R5: Trazabilidad ranking-modelo-plan | Risk | Huecos de trazabilidad | Cada Scope ID traza a una fila del ranking; validar trace y enlaces en cada paso |
| R6: Tailoring de pasos 5, 11, 12, 14A-14D, 15 y 16 | Risk | Precondiciones de manifiesto sin aprobar en gates 13 y 17 | Registrar 13 y 17 con `--allow-any` y justificarlo en journal, como en E1-E4 |
| R7: Timebox derivado de horas de tareas | Risk | Cambios de estimacion despues del paso 1 | Mantener la convencion E3 -> E4 y replanificar el timebox antes de cerrar el plan si cambia el desglose |

---

## Iteration Exit Criteria

- S1 UC05 slice: SSD y Operation Contracts persistidos y trazados al ranking, con TBD explicitos por EP-005.
- S2 UC13 y S3 UC16 full: SSD, Operation Contracts, DSD y UCR persistidos y trazados al ranking.
- Cobertura global al cierre: 16/18 UCs (13 de E1-E4 + 3 de E5 = 88,9 %); UC17 y UC18 quedan diferidos a E6+.
- Domain Model/Semantics/Invariants refinados para transicion, portabilidad CLI y publicacion; Architectural Analysis History, memos y SS actualizados; SW Architecture Document y delta E5 persistidos.
- Pasos 17-18 cerrados con ledger E5 (reliability, dias efectivos), historial y flow audit; el paso 19 no solicita cierre de fase porque la cobertura < 100 %.

---

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | UCs restantes: UC17, UC18 (2 UCs) | Confirmacion del navegador: E5 solo cubre los 3 siguientes UC pendientes del ranking; el resto se planifica en E6+ |
| D2 | DSD y UCR de S1 UC05 | Solo S2 y S3 son full; el slice de SSD+contratos es suficiente porque los manifiestos de transicion siguen en EP-005 |
| D3 | Pasos 5 (UI), 11 (reviewer pass), 12 (Data Model/JPA), 14A-14D (TDD/ATDD), 15 (ranking rewrite) y 16 (fully dressed) | Tailoring del dominio aprobado en E1: sin UI, sin base de datos y sin codigo nuevo |
| D4 | Implementar EP-001..EP-010 | E5 es recuperacion documental; la deuda se registra y sigue abierta |
| D5 | Manifiestos y contratos de transicion (UC05) y gobernanza de publicacion/versiones (UC16) | EP-005 y EP-010: v1 aun no define manifiestos de transicion ni release automatizado; UC05 queda en slice y UC16 documenta el flujo de publicacion |

---

## Notes

- Disponibilidad asumida de 40 h (20 Navigator + 20 Driver) igual que en E1-E4; confirmar si cambia la ventana.
- E5 arranca tras la evaluacion del paso 19 de E4 (cobertura 13/18, fase no cerrada); `start_ref` de E5 es el commit de transicion `5e436a5f435ee53bd962eb2018b6ade141588b56` (5e436a5).
- Confirmacion del navegador: alcance limitado a los tres siguientes UC pendientes del ranking (UC05, UC13, UC16); UC17 y UC18 se difieren a E6+.
- Calibracion E1+E2+E3+E4: 4 iteraciones, 13 UCs, 6 dias efectivos, mediana 0.4167, ponderada 0.4615, rango 0.33-0.67, confianza media. Estimacion calibrada 1.25 dias (mediana) / 1.38 (ponderada); reconciliacion con 15.5 h: +55 % sobre la mediana, justificado por el rango y el coste fijo.
- Timebox E5: 2 dias laborables (2026-12-17..2026-12-18) derivado de la estimacion de horas de las tareas calibradas (15.5 h ≈ 1.94 dias de 8 h), aplicando la leccion E3 -> E4.
- No hay codigo nuevo: la validacion de scripts existentes (`test_gates.py`, `test_paths.py`, `check_parity.py`) es evidencia de soporte, no gate de calidad.
- Los UCR de S2-S3 seguiran la misma convencion de imagenes SVG en `.agents/out/...` que E1-E4; verificar 0 imagenes rotas antes de cerrar.
- Los gates 13 y 17 se registran con `--allow-any` por el tailoring de los pasos 11-12 y 14A-16; la justificacion queda en el journal, sin modificar manifiestos.
