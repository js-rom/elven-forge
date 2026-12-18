# Iteration Plan - E9 (Casos de uso fully dressed y barrido de artefactos por paso)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-18 | E9 propuesta: convertir los 16 briefs restantes a fully dressed, alinear Use Case Model y estado, y barrer por pasos los artefactos ligados a los 18 casos de uso. | opencode + User |
| E9 OK 1 | 2026-12-18 | `OK 1` aprobado: alcance S1-S3, 35 h estimadas, timebox 5 dias laborables y tailoring 1/16/17/18/19. | opencode + User |

---

## Iteration Context

- **Iteration:** E9
- **Phase:** Elaboration
- **Time Box:** 5 dias laborables (2026-12-18 a 2026-12-24)
- **Start Date:** 2026-12-18
- **End Date:** 2026-12-24
- **Iteration Goal:** eliminar la deuda documental de los casos de uso de Elven-Forge: convertir los 16 briefs restantes a fully dressed, alinear `Use Case Model` y `state.yaml` con la realidad de los artefactos y ejecutar un barrido de trazabilidad por cada UC y cada paso de elaboracion.

> La iteracion es de **refactor/soporte documental**: no anade casos de uso, no modifica requisitos de producto, no toca codigo de produccion y mantiene la cobertura global en `18/18 UCs full`.

---

## Team Availability

| Member | Role | Available Hours | Notes |
| :--- | :--- | ---: | :--- |
| Desarrollador | Navigator | 20 | ~2 h/dia de revision y gates |
| Agente | Driver | 20 | misma ventana de sesion que el navegador |
| **Total** |  | **40** | |

---

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | High | Feature | Convertir a fully dressed los 16 briefs (`UC01`-`UC05`, `UC07`-`UC10`, `UC12`-`UC18`) y corregir la anotacion erronea de `UC04` | Solo `UC06` y `UC11` estan fully dressed; 16/18 siguen en brief pese a la cobertura 18/18 | Los 18 casos de uso con formato fully dressed completo y trazados a los artefactos existentes |
| S2 | High | Feature | Actualizar `Use Case Model.md` y `state.yaml`/cobertura para reflejar formato real, enlaces SSD/OC y artefactos existentes | El Use Case Model mantiene `pending` y anotaciones de formato incorrectas (`UC04`, `Brief`, etc.) | Use Case Model y estado sin anotaciones falsas u obsoletas; cobertura y formato separados con claridad |
| S3 | High | Feature | Barrido por pasos y UCs de todos los artefactos relacionados (`SSD`, `OC`, transiciones, `DSD`, `UCR`, datos/JPA, arquitectura, tests/verificacion) | Verificar que cada UC tiene los artefactos de cada paso correctamente ejecutados y trazados | Matriz de barrido 18 UCs x pasos 2-18 con hallazgos corregidos o diferidos con motivo |

El `Scope ID` es estable para la iteracion. E9 es refactor/soporte: ningun `Scope ID` computa en la media historica.

---

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E9 no produce codigo ejecutable; la verificacion se realiza con revision de plantillas, enlaces, `validate_step`, PlantUML y design-consistency.

---

## Code Quality

| Field | Value |
| :--- | :--- |
| Code quality | off |
| Project key | `registro-horario` (solo referencia; sin ejecucion en E9) |
| Sonar host | `http://localhost:9000` |
| Scope | `new` |
| Target coverage | 80 |
| Max duplication | 3 |
| Policy | `blocking` para futuras iteraciones de implementacion |
| Architecture | ArchUnit |
| Dependencies | Trivy |
| Runtime budget | 0 |

E9 solo modifica artefactos documentales; no toca codigo Java, frontend, scripts de calidad ni configuracion del host.

---

## History Tracking

| Scope ID | Scope Item | UC ID | Delivery Type | Counts for average |
| :--- | :--- | :--- | :--- | :--- |
| S1 | Fully dressed conversion of 16 brief use cases |  | refactor | No |
| S2 | Use Case Model and state/coverage alignment |  | support | No |
| S3 | Per-step artifact sweep for all 18 use cases |  | support | No |

Ningun Scope ID computa en la media acumulada; no hay UCs nuevos y la cobertura global no cambia.

---

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations History` + `Elaboration Iterations Ledger`, cutoff `2026-12-18` |
| Sample iterations | `E1`, `E2`, `E3`, `E4`, `E5`, `E6` |
| Sample UCs | `18` |
| Effective days per UC | `0.50` E1; `0.67` E2; `0.33` E3; `0.33` E4; `0.33` E5; `0.50` E6 |
| Median days per UC | `0.42` (0.4167) |
| Weighted average days per UC | `0.44` (8 dias efectivos / 18 UCs) |
| Range | `0.33-0.67` |
| Applied to | Ningun Scope ID: E9 es refactor/soporte sin UCs computables |
| Adjustment | No se aplica calibracion historica de UCs; estimacion por tareas documentales |
| Calibrated estimate | No aplica como estimacion vinculante; referencia de 1 UC: 0.42 mediana / 0.44 ponderada |
| Reconciliation with task breakdown | 35,0 h de tareas ~ 4,375 dias de 8 h; timebox de 5 dias laborables |
| Confidence | Alta para la muestra E1-E6; media para la estimacion documental de E9 |

---

## Selected Work Detail

### S1 - Fully dressed conversion of 16 brief use cases

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** refactor documental de 16 casos de uso ya implementados

- **Description:** convertir a fully dressed los archivos brief de `UC01`-`UC05`, `UC07`-`UC10` y `UC12`-`UC18`, preservando el comportamiento y los requisitos ya existentes en `Use Case Model`, SSDs, Operation Contracts, DSDs y UCRs. Corregir la anotacion `fully dressed` de `UC04`.
- **Questions Resolved:** E9 no inventa alcance funcional; el contenido fully dressed se deriva de los artefactos existentes y de la implementacion documentada. `UC06` y `UC11` se conservan como referencia.
- **Open Questions:** si algun UC brief no tiene evidencia suficiente para una seccion fully dressed, se marca `TBD` con motivo y se registra como hallazgo del barrido.
- **Expected Result:** 18/18 archivos de caso de uso con formato fully dressed completo y coherente con los artefactos existentes.

### S2 - Use Case Model and state/coverage alignment

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** soporte documental de modelo, enlaces y estado

- **Description:** actualizar `02 Requirements/Use Case Model.md` para eliminar anotaciones `pending`/`Brief`/formato obsoletas, enlazar los artefactos existentes (SSD, Operation Contracts y casos fully dressed) y separar cobertura de implementacion de formato documental. Actualizar `state.yaml` y estados de artefactos afectados.
- **Questions Resolved:** `18/18 UCs full` expresa cobertura de implementacion/elaboracion, no que los 18 archivos esten fully dressed; E9 corrige la representacion documental sin cambiar la cobertura.
- **Open Questions:** si el barrido encuentra estados de artefactos incoherentes, se corrigen en S2/S3 o se documentan como deuda con ID.
- **Expected Result:** `Use Case Model` y `state.yaml` reflejan el formato y los artefactos reales sin afirmaciones falsas ni pendientes obsoletos.

### S3 - Per-step artifact sweep for all 18 use cases

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** auditoria documental de trazabilidad por UC y paso

- **Description:** recorrer los pasos 2-18 para cada uno de los 18 UCs y verificar la presencia, formato y trazabilidad de los artefactos relacionados: dominio/invariantes, SSD, Operation Contracts, transiciones 9A, DSD 9B, UCR 10, revision 11, Data Model/JPA 12, SW Architecture 13, test/acceptance/verification 14A-14D, Requirements Ranking 15, Use Case fully dressed 16 y evidencias de cierre 17-18. Corregir inconsistencias documentales o registrar deuda/deferidos.
- **Questions Resolved:** el barrido es documental y no modifica codigo de produccion; los artefactos faltantes que requieran nuevo trabajo funcional se registran como deuda/deferidos con motivo.
- **Open Questions:** el alcance de correcciones documentales derivadas del barrido se limita a enlaces, anotaciones, referencias y consistencia de estado; cambios de contenido funcional se difieren.
- **Expected Result:** matriz completa 18 UCs x pasos 2-18, con estado por artefacto, hallazgos, correcciones aplicadas y deuda/deferidos explicitos.

---

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | Plan E9, revision de ranking, calibracion y apertura del ledger | S1-S3 | 1.0 | 1.0 | Driver | Sin cambios de prioridades |
| T2 | Requirements | Fully dressed de UC01-UC05 | S1 | 5.0 | 6.0 | Driver | Derivado de artefactos existentes |
| T3 | Requirements | Fully dressed de UC07-UC10 | S1 | 4.0 | 10.0 | Driver | Incluye UC04 corregido |
| T4 | Requirements | Fully dressed de UC12-UC18 | S1 | 7.0 | 17.0 | Driver | Sin nuevos requisitos |
| T5 | Requirements | Actualizar Use Case Model: enlaces, anotaciones y estado | S2 | 2.0 | 19.0 | Driver | Eliminar pending/Brief obsoletos |
| T6 | State | Reconciliar state.yaml, cobertura y estados documentales | S2 | 1.0 | 20.0 | Driver | Separar cobertura de formato |
| T7 | Verification | Matriz de barrido 18 UCs x pasos 2-18 | S3 | 8.0 | 28.0 | Navigator / Driver | Evidencia de artefactos y trazabilidad |
| T8 | Corrections | Corregir inconsistencias documentales o registrar deferidos | S3 | 4.0 | 32.0 | Driver | Solo cambios documentales |
| T9 | Verification | Validacion final: headings, enlaces, PlantUML, design-consistency | S1-S3 | 2.0 | 34.0 | Navigator / Driver | 0 errores |
| T10 | Closure | Ledger, history, flow audit y cierre E9 | S1-S3 | 1.0 | 35.0 | Driver | Cierre 17-18 |

---

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 35,0
- **Planned Buffer:** 5
- **Remaining Capacity:** 0
- **Time Box:** 5 dias laborables (2026-12-18 a 2026-12-24); 35,0 h ~ 4,375 dias de 8 h.
- **Scope Cut Line:** si la estimacion crece, se recorta primero T8 (correcciones documentales secundarias) y se registran como deuda/deferidos; no se recorta S1 ni la actualizacion de Use Case Model/estado (S2).

---

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: Reconstruir fully dressed sin inventar comportamiento | Risk | Documentos inconsistentes con la implementacion | Derivar de Use Case Model, SSD, Operation Contracts, DSD/UCR y evidencia existente; marcar TBD si falta evidencia |
| R2: El barrido descubre artefactos faltantes o pasos incompletos | Risk | Crecimiento de alcance | Registrar matriz de hallazgos; corregir solo documentacion; diferir trabajo funcional con motivo |
| R3: Confundir 18/18 cobertura con 18/18 documentos fully dressed | Risk | Estado falso y decisiones erroneas | S2 separa implementacion/cobertura de formato documental; corregir state.yaml y Use Case Model |
| R4: Correcciones sobre artefactos ya aprobados de pasos 2-15 | Risk | Ruptura de trazabilidad de gates | Aplicar solo correcciones documentales; si cambia un artefacto aprobado, reabrirlo con `--revision --reason` |
| R5: Cambios ajenos en el host o submodulo | Risk | Ruido en commits/cierre | No tocar cambios ajenos; registrar solo artefactos E9 en `.agents` |

---

## Iteration Exit Criteria

- Los 16 briefs (`UC01`-`UC05`, `UC07`-`UC10`, `UC12`-`UC18`) estan en formato fully dressed con secciones completas y trazados a los artefactos existentes; `UC06` y `UC11` se conservan.
- `Use Case Model.md` y `state.yaml` reflejan el formato real, enlaces SSD/OC existentes y ausencia de anotaciones `pending`/`Brief`/`fully dressed` incorrectas.
- Matriz de barrido completa para 18 UCs y pasos 2-18, con hallazgos corregidos o diferidos con motivo y responsable.
- Cobertura global 18/18 UCs full sin cambios; E9 es refactor/soporte (`include_in_average: false`).
- Validacion documental: headings, enlaces, PlantUML y design-consistency sin errores introducidos.
- Cierre de pasos 17 y 18 con ledger, historial y flow audit actualizados; la fase de Elaboracion no se cierra sin decision explicita del navegador.

---

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | Nuevos casos de uso, cambios funcionales o modificacion de codigo de produccion/tests | E9 es refactor/soporte documental; no se anade alcance |
| D2 | Crear desde cero artefactos historicos faltantes que exijan nuevo trabajo funcional | El barrido los registra como deuda/deferidos con motivo y responsable |
| D3 | Cambios en el host `registro-horario` o en cambios ajenos del submodulo | Fuera del alcance de E9; no se tocan |
| D4 | Cierre de la fase de Elaboracion o inicio de Construccion/Transicion | Requiere decision explicita posterior del navegador |
| D5 | Ejecucion de calidad global Sonar o mutation testing | E9 no modifica codigo ejecutable |

---

## Notes

- E9 se abre tras la decision explicita del navegador de mantener la fase de Elaboracion abierta tras cerrar E8 (PASO 19: opcion 2). E8 permanece cerrada en ledger, history y flow audit.
- Alcance confirmado por el navegador: convertir los 16 briefs de Elven-Forge a fully dressed, actualizar `Use Case Model` y estado, y realizar el barrido por pasos de artefactos relacionados con cada UC.
- `start_ref` de E9 es el commit de transicion `68869711881bcdd723a0465b9ea1653757580b8b`.
- Tailoring E9: se ejecutan los pasos 1, 16, 17, 18 y 19. El barrido de artefactos de los pasos 2-15 se registra como evidencia de S3; si el barrido exige corregir un artefacto aprobado de otro paso, se reabre ese paso con `--revision --reason`.
- No se tocan cambios ajenos preexistentes del submodulo ni del host.
