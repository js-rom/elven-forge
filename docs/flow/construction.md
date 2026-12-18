# Construcción

La fase de construcción está implementada como flujo de primera clase:

- [`flows/construction.flow.yaml`](../../flows/construction.flow.yaml): mapa legible de pasos, gates y routing.
- [`flows/construction.checks.json`](../../flows/construction.checks.json): manifiesto de máquina que consumen los scripts.
- [`steps/construction/`](../../steps/construction/): contratos de paso específicos de la fase; los pasos compartidos con elaboración viven en [`steps/shared/`](../../steps/shared/).
- [`skills/up-construction/SKILL.md`](../../skills/up-construction/SKILL.md) y [`skills/deployment-readiness/SKILL.md`](../../skills/deployment-readiness/SKILL.md).
- [`contracts/handoff-elaboration-construction.md`](../../contracts/handoff-elaboration-construction.md) y [`contracts/handoff-construction-transition.md`](../../contracts/handoff-construction-transition.md).

La tabla completa y generada de pasos, contratos, gates y presupuestos está en [`steps-construction.md`](steps-construction.md) y [`gates.md`](gates.md).

## Modelo de iteración

- Iteraciones `C1..Cn`.
- Cada iteración planifica dos ítems de alcance con `Scope ID` estable: `S1`, un caso de uso *fully dressed* (o un slice justificado), y `D1`, una tarea obligatoria de preparación de despliegue/entorno tomada del `Deployment Backlog` (`D-xx`; `N/A` solo con justificación aprobada).
- El caso de uso seleccionado **se diseña dentro de la iteración** (pasos 2–13) como delta *master-only* sobre la arquitectura base de elaboración; no se rediseña todo el sistema ni se congela el diseño en elaboración (UP es iterativo).
- El pipeline de implementación (ATDD → TDD → GREEN → verificación) es el mismo de elaboración. En construcción, `14D` es el incremento de despliegue/entorno y `15` la verificación de iteración, que incluye la tabla `Deployability (15)`.
- La construcción **prepara y ensaya** el despliegue; la ejecución del despliegue, migración, formación y estabilización pertenece a Transición.

## Pasos

| Paso | Nombre | Gate |
|---|---|---|
| 0 | Glossary (on demand) | — |
| 1 | Construction Iteration Plan | `OK 1` |
| 2–4 | Domain Model (delta), SSDs, Operation Contracts | `OK 2`, `OK 3`, `OK 4` |
| 5 | UI Design (o `skipped: no UI scope`) | `OK 5`, subgates `5.*` |
| 6 | Reports Design (TBD) | — |
| 7–8 | Architectural Analysis (delta), Logical View (packages delta) | `OK 7`, `OK 8` |
| 9A–9B | Domain-to-Design Transition, Scenario Design | `OK 9A`, `OK 9B` |
| 10–11 | Use Case Realization, Reviewer Pass | `OK 10`, `OK 11` |
| 12–13 | Data Model + JPA Mapping (delta), SW Architecture Document (delta) | `OK 12`, `OK 13` |
| 14A–14C | Acceptance Tests (ATDD), TDD (code + tests), Acceptance Execution (GREEN) | `OK 14A`, `OK 14B` (+ `14B.IMPL/UI/CASES`), `OK 14C` |
| 14D | Deployment & Environment Increment | `OK 14D` |
| 15 | Iteration Verification (con `Deployability (15)`) | `OK 15` |
| 16–17 | Refine Requirements Ranking, Cycle Close | `OK 16`, `OK 17` |
| 18 | Construction History + Flow Audit | `OK 18` |
| 19 | Phase Close & Handoff a Transición | `OK 19` (decisión explícita) |

## Artefactos nuevos

- `Construction Iterations Ledger` (`08 Project Management/Construction Iterations Ledger.json`) y `Construction Iterations History` (`08 Project Management/Construction Iterations History.md`).
- `Deployment Backlog` (`06 Deployment/deployment-backlog.md`): cola maestra de tareas `D-xx` con estado, evidencia y justificación `n/a`.
- Sección `Deployability (15)` en `Iteration Verification`.

## Invocación

```
/up-construction [step]
```

El orquestador carga solo el contrato del paso actual y aplica los mismos gates, presupuestos, pair programming y persistencia master-only que el resto de fases.
