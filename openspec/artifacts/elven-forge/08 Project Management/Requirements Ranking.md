# Requirements Ranking

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Inception draft | 2026-12-09 | Ranking of the 18 use cases and selection of the 10% for detailed analysis. | js-rom |
| Elaboration E1 | 2026-12-15 | Reviewed at E1 planning; priorities unchanged. Scope selected for E1: UC11 and UC06 (full analysis) plus slices of UC10 and UC03. | js-rom |
| Elaboration E2 | 2026-12-16 | Reviewed at E2 planning; priorities unchanged. Initial E2 scope proposed all 14 remaining UCs. | js-rom |
| Elaboration E2 revision 1 | 2026-12-16 | Navigator correction: E2 scope limited to the top three pending use cases (UC08, UC02, UC01); 11 use cases deferred to later iterations. Priorities unchanged. | js-rom |
| Elaboration E3 | 2026-12-17 | Reviewed at E3 planning; priorities unchanged. Scope selected for E3: UC04 (slice), UC07 (full) and UC09 (full); 8 use cases deferred to E4+. | js-rom |
| Elaboration E4 | 2026-12-17 | Reviewed at E4 planning; priorities unchanged. Scope selected for E4: UC12 (full), UC14 (full) and UC15 (slice); 5 use cases deferred to E5+. | js-rom |
| Elaboration E5 | 2026-12-17 | Reviewed at E5 planning; priorities unchanged. Scope selected for E5: UC05 (slice), UC13 (full) and UC16 (full); 2 use cases deferred to E6+. | js-rom |
| Elaboration E6 | 2026-12-17 | Reviewed at E6 planning; priorities unchanged. Scope selected for E6: UC17 (full), UC18 (full) and upgrade to full of existing slices UC10, UC03, UC01, UC04, UC15 and UC05; target coverage 18/18 UCs. | js-rom |
| Elaboration E7 | 2026-12-17 | Reviewed at E7 planning; priorities unchanged. Support/tooling iteration: early SonarQube feedback (Community local + SonarQube for IDE Connected Mode + official MCP analyze_file_list), strict blocking policy, host config; coverage remains 18/18. | js-rom |
| Elaboration E8 | 2026-12-17 | Reviewed at E8 planning; priorities unchanged. Refactor/support iteration: General Model centered on Proceso with inbound/outbound cross-references via package.name aliases, per-subdomain cross-references, new Trazabilidad subdomain and documentation data metamodel (03 Design/Data Model) with .md artifacts; no new UCs, coverage stays 18/18. | js-rom |
| Elaboration E9 | 2026-12-18 | Reviewed at E9 planning; priorities unchanged. Refactor/support documentation: convert 16 brief use cases to fully dressed, align Use Case Model and state/coverage, and audit artifacts per step for all 18 UCs; no new UCs, coverage stays 18/18. | js-rom |

## Ranking Criteria

| Criterion | Scale | What it measures |
| :--- | :--- | :--- |
| Risk | 1-3 | Technical or requirements uncertainty; 3 = mechanism with edge cases |
| Coverage | 1-3 | How much of the system the use case crosses; 3 = all artifacts or steps |
| Criticality | 1-3 | Cost of failure for the business; 3 = silent loss or total blockage |
| Evidence | 0-2 | Defect observed in this project or documented limitation |

Total is the sum of the four criteria (maximum 11).

## Ranked Candidates

| # | Use case | Risk | Coverage | Criticality | Evidence | Total | Rationale |
| --: | :--- | :--: | :--: | :--: | :--: | --: | :--- |
| 1 | UC06 Aprobar un paso del flujo | 3 | 3 | 3 | 2 | 11 | Crosses both phases, its failure blocks all progress, and a defect was observed (duplicate `approvals` key, fixed today) |
| 1 | UC11 Persistir los artefactos aprobados | 3 | 3 | 3 | 2 | 11 | Full coverage per artifact, silent failure (work loss), and a defect was observed (`artifacts_root` ignored by the scripts) |
| 3 | UC10 Validar un artefacto | 3 | 3 | 3 | 1 | 10 | Highest technical uncertainty (check engine, unresolved placeholders), but the limitation is documented rather than open |
| 4 | UC03 Ejecutar una iteración de elaboración | 3 | 3 | 3 | 0 | 9 | High risk from orchestrating 20 steps, but it delegates to UC06/09/10/11 and has no defect of its own |
| 4 | UC08 Gestionar los dominios del repositorio | 2 | 3 | 3 | 1 | 9 | Path resolution and multi-domain ambiguity; corrected during the Plan 0 work, hence the evidence |
| 6 | UC02 Ejecutar la fase de inception | 2 | 3 | 3 | 0 | 8 | Same orchestration shape as UC03 with a single final batch |
| 7 | UC01 Iniciar un proyecto UP | 2 | 2 | 3 | 0 | 7 | Stack detection and seed copy; fails at the start, so the blast radius is large |
| 7 | UC04 Ejecutar una iteración de construcción | 3 | 2 | 2 | 0 | 7 | No manifests exist; uncertainty is in the missing definition, not in the code |
| 7 | UC07 Recuperar el contexto de trabajo | 2 | 2 | 3 | 0 | 7 | Recovery correctness decides whether work survives a session |
| 7 | UC09 Resolver el paso actual | 1 | 3 | 3 | 0 | 7 | Simple rule over the state, but every step depends on it |
| 7 | UC12 Extender el flujo | 2 | 3 | 2 | 0 | 7 | Adding a step touches contracts, manifests and checks |
| 7 | UC14 Verificar la paridad del método | 2 | 2 | 2 | 1 | 7 | Almost no coverage before the fix; now guarded by check_parity |
| 7 | UC15 Instalar y actualizar el framework | 2 | 2 | 3 | 0 | 7 | Adoption path: a broken install stops the whole product |
| 14 | UC05 Ejecutar la transición | 2 | 2 | 2 | 0 | 6 | No manifests yet; less critical than construction for the framework itself |
| 15 | UC13 Portar el flujo a otro CLI | 2 | 2 | 1 | 0 | 5 | Valuable but optional for v1 adoption |
| 15 | UC16 Publicar una versión del framework | 1 | 2 | 2 | 0 | 5 | Process ceremony around an existing tagging flow |
| 15 | UC17 Consultar el estado del proceso | 1 | 2 | 2 | 0 | 5 | Read-only view over the state |
| 18 | UC18 Consultar la evidencia de aprobaciones | 1 | 1 | 3 | 0 | 5 | Read-only, but the audit value is high; criticality raised after the deep investigation |

## Selection for Detailed Analysis

10% of 18 use cases is 2. The two top-ranked use cases are selected:

| Use case | Score | Why it is detailed |
| :--- | :--: | :--- |
| **UC11 Persistir los artefactos aprobados** | 11 | Total coverage (every artifact, every phase), silent failure mode (work loss) and direct evidence: the `artifacts_root` defect appeared exactly here |
| **UC06 Aprobar un paso del flujo** | 11 | The mechanism that differentiates the product, it crosses both phases, and it has direct evidence: `gate.py` duplicated the `approvals` key with the schema template |

Reserve: UC10 Validar un artefacto (10), if a third use case is wanted later.

UC04 and UC05 are ranked and modelled, but not selected: they have no manifests yet, so detailing them would describe a system that does not exist.
