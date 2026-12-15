# Iteration Plan — E1

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-15 | First draft for the current iteration plan. Approved with OK 1. | js-rom |

---

## Iteration Context

- **Iteration:** E1
- **Phase:** elaboration
- **Time Box:** 2 semanas
- **Start Date:** 2026-12-15
- **End Date:** 2026-12-28
- **Iteration Goal:** recuperar de la implementación la arquitectura de Elven-Forge como documentación UP verificable: modelo de dominio y sus invariantes, realización de los casos núcleo (SSD, contratos, diseño de escenarios, UCR) y SW Architecture Document con vistas 4+1, cerrando con ledger, historial y auditoría de flujo.

---

## Team Availability

| Member | Role | Available Hours | Notes |
| :--- | :--- | ---: | :--- |
| Desarrollador | Navigator | 20 | ~2 h/día de revisión y gates (asunción) |
| Agente | Driver | 20 | misma ventana de sesión que el navegador |
| **Total** |  | **40** | |

---

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | High | Use Case | UC11 Persistir los artefactos aprobados | Top 1 del ranking (11): cobertura total y fallo silencioso; defecto `artifacts_root` observado | Fully dressed heredado + SSD, contratos, DSD, UCR y modelo/invariantes de su ámbito |
| S2 | High | Use Case | UC06 Aprobar un paso del flujo | Top 1 del ranking (11): mecanismo diferenciador; defecto `approvals` duplicado observado | Fully dressed heredado + SSD, contratos, DSD, UCR |
| S3 | Medium | Use Case | UC10 Validar un artefacto | Ranking 3 (10), mejor suplente del 10% | Slice de análisis: SSD y contratos; DSD/UCR solo si hay margen |
| S4 | Medium | Use Case | UC03 Ejecutar una iteración de elaboración | Ranking 4 (9): orquestador de 20 pasos, cobertura máxima | Slice de análisis: SSD y contratos |

The `Scope ID` is stable for the iteration. The Test Plan, the Acceptance Test Plan and the Iteration Verification use it as the traceability key.

Desviación consciente del apunte del Plan 1 («UC 1, 2, 3, 6»): el ranking aprobado selecciona UC11 y UC06 y sitúa UC10 y UC03 en cabeza de los no seleccionados. El contrato exige que cada ítem trace a una fila del ranking.

---

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E1 no produce código (tailoring: pasos 14A-14D fuera del alcance de la iteración).

---

## Code Quality

| Field | Value |
| :--- | :--- |
| Code quality | off |
| Policy | advisory |
| Runtime budget | 0 |

Sin código nuevo. `test_gates`, `test_paths` y `check_parity` se ejecutan como verificación de la documentación, no como gate de calidad de código.

---

## History Tracking

| Scope ID | Scope Item | UC ID | Delivery Type | Counts for average |
| :--- | :--- | :--- | :--- | :--- |
| S1 | UC11 Persistir los artefactos aprobados | UC11 | full | Yes |
| S2 | UC06 Aprobar un paso del flujo | UC06 | full | Yes |
| S3 | UC10 Validar un artefacto | UC10 | slice | Yes |
| S4 | UC03 Ejecutar una iteración de elaboración | UC03 | slice | Yes |

---

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations Ledger` / `History` — no existen todavía en el dominio |
| Sample iterations | none |
| Sample UCs | 0 |
| Effective days per UC | — |
| Median days per UC | — |
| Weighted average days per UC | — |
| Range | — |
| Applied to | — |
| Adjustment | — |
| Calibrated estimate | `no historical baseline` |
| Reconciliation with task breakdown | No aplica la regla del 30 %: no hay rango histórico; la estimación es por descomposición de tareas y queda sin calibrar |
| Confidence | Low — primera iteración del dominio; sin histórico |

---

## Selected Work Detail

### S1 — UC11 Persistir los artefactos aprobados

- **Planning Unit:** Use Case
- **Parent Use Case:** —
- **Scenario Slice:** caso completo (sub-function)
- **Description:** persistencia de un lote de artefactos aprobados; resolución de dominio (router, config, `artifacts_root`, path del esquema, placeholders), escritura determinista, journal y estado.
- **Questions Resolved:** el caso es sub-function; se trata como unidad de análisis completa por ser top del ranking.
- **Open Questions:** contención de rutas (R1), placeholders por instancia (R2), atomicidad del lote (R4), vínculo aprobación-artefacto en lote (R5).
- **Expected Result:** modelo de dominio con invariantes de persistencia, SSD, contratos de operación, DSD, UCR y sección correspondiente del SW Arch Doc.

### S2 — UC06 Aprobar un paso del flujo

- **Planning Unit:** Use Case
- **Parent Use Case:** —
- **Scenario Slice:** caso completo
- **Description:** normalización del token, comprobación de orden y registro de la aprobación; mutación de `approved_steps`, `last_approved_step`, `current_step` y `approvals`.
- **Questions Resolved:** —
- **Open Questions:** validación estructural del estado; subgates no desplegados en el brief.
- **Expected Result:** SSD, contratos, DSD, UCR y decisiones de integridad del estado.

### S3 — UC10 Validar un artefacto

- **Planning Unit:** Use Case
- **Parent Use Case:** —
- **Scenario Slice:** slice — análisis principal
- **Description:** localización del artefacto desde el estado, aplicación de checks declarados y separación de errores y avisos.
- **Questions Resolved:** —
- **Open Questions:** gramática de placeholders; resolución de artefactos por instancia.
- **Expected Result:** SSD y contratos; DSD/UCR solo si la capacidad lo permite (primera línea de recorte).

### S4 — UC03 Ejecutar una iteración de elaboración

- **Planning Unit:** Use Case
- **Parent Use Case:** —
- **Scenario Slice:** slice — flujo principal
- **Description:** flujo por pasos de elaboración: propuesta, validación, gate y persistencia por paso; cierre con historial y auditoría.
- **Questions Resolved:** —
- **Open Questions:** qué pasos del flujo se documentan como plantilla y cuáles como instancia.
- **Expected Result:** SSD y contratos del flujo; sin DSD/UCR.

---

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Domain | Domain Model + Semantics + Invariants desde el código (paso 2) | S1-S4 | 3.0 | 3.0 | Driver | |
| T2 | Requirements | SSD de S1-S4 (paso 3) | S1-S4 | 2.0 | 5.0 | Driver | |
| T3 | Requirements | Operation Contracts (paso 4) | S1-S4 | 2.0 | 7.0 | Driver | |
| T4 | Architecture | Architectural Analysis FURPS+, memos y refinado de Supp. Spec (paso 7) | S1-S4 | 4.0 | 11.0 | Driver | |
| T5 | Design | Logical View: diagrama de paquetes y de clases por capa (paso 8) | S1-S4 | 2.0 | 13.0 | Driver | |
| T6 | Design | Domain-to-Design Transition Map (paso 9A) | S1-S4 | 1.5 | 14.5 | Driver | |
| T7 | Design | Scenario design: DSD + diagrama de clases (paso 9B) | S1, S2 | 2.5 | 17.0 | Driver | |
| T8 | Design | Use Case Realization (paso 10) | S1, S2 | 2.0 | 19.0 | Driver | |
| T9 | Architecture | SW Architecture Document 4+1 + tailoring + deudas (paso 13) | S1-S4 | 3.0 | 22.0 | Driver | |
| T10 | Review | Validación por paso (`validate_step`, links, PlantUML) y rúbricas | S1-S4 | 1.5 | 23.5 | Navigator | |
| T11 | Closure | Cycle close + ledger/history/flow audit + phase close (17-19) | — | 1.5 | 25.0 | Driver | |

---

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 25
- **Planned Buffer:** 10
- **Remaining Capacity:** 5
- **Scope Cut Line:** si la estimación crece, primero S4 (UC03) fuera de los SSD; después S3 (UC10) reducido a escenarios principales; los pasos 9A/9B/10 se limitan a S1-S2.

---

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1 Contención de rutas no implementada | Risk | Decisión arquitectónica abierta en S1 | Se resuelve como requisito/decisión en pasos 7 y 13, no como código |
| R2 Placeholders por instancia | Risk | Afecta a S1 y a la validación por instancia | Documentar la limitación y su decisión en memos |
| R4 Lote no atómico | Risk | S1 | Modelar idempotencia como decisión, no como promesa |
| R5 `draft_hash: null` en lote | Risk | Auditoría en inception | Deuda explícita en SW Arch Doc |
| Sin histórico de calibración | Risk | Estimación sin calibrar | Cierre con máximo buffer; revisar al cerrar E1 |
| Deriva documentación-código | Risk | Documentar intención en vez de realidad | Regla de evidencia: cada afirmación traza a path o commit |

---

## Iteration Exit Criteria

- Modelo de dominio con semántica e invariantes persistido y aprobado.
- SSD y contratos de operación de S1-S4; DSD y UCR de S1-S2.
- Análisis arquitectónico con memos y vista lógica; SW Arch Doc con 4+1, tailoring y deudas.
- Todo artefacto aprobado validado con `validate_step` y persistido en master-only.
- Pasos 17-19 cerrados con ledger, historial y auditoría de flujo registrados.

---

## Notes

- Fase de elaboración sobre un producto ya implementado: el contenido se deriva por ingeniería inversa con evidencia (`path:línea` / commit), no de diseño nuevo.
- El ledger E1 se abre como `in_progress` en este mismo paso; el cierre real es en 17-18.
