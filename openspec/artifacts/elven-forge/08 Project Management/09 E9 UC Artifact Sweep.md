# E9 UC Artifact Sweep — elaboración (pasos 2-18)

## Alcance y método

- **Dominio:** `elven-forge`; **iteración:** E9 (refactor/soporte documental, `include_in_average: false`).
- **Cobertura:** se mantiene `18/18` casos de uso `full`; E9 no añade UCs ni modifica código, tests, configuración del host o cambios ajenos del subdominio `.agents`.
- **Recorrido:** 18 casos de uso (`UC01`-`UC18`) por los pasos 2-18 del flujo de elaboración. El paso 1 (E9 Plan, S1-S3) es el contrato de alcance y no forma parte de la matriz por UC.
- **Fuentes:** `state.yaml`, `08 Project Management/Requirements Ranking.md`, `02 Requirements/use-cases/`, `02 Requirements/SSDs/`, `02 Requirements/Operation Contracts/`, `03 Design/Logical View/`, `03 Design/Use Case Realization/`, `03 Design/Data Model/`, `03 Design/SW Architecture Document.md`, `journal/E1..E9`, `Elaboration Iterations Ledger.json`, `Elaboration Iterations History.md` y `Flow Audit Report.md`.
- **Criterio:** solo se registra evidencia persistida; lo ausente no se inventa y se marca como tailoring documentado o deuda/deferido con motivo.

### Leyenda de estados

| Código | Significado |
| :--- | :--- |
| `OK` | Artefacto o evidencia presente y trazable para el UC. |
| `OK*` | Presente y trazable; conserva textos históricos `TBD EP-005` (UC04/UC05). |
| `SHARED` | Artefacto maestro compartido que cubre el UC; el esquema no exige fichero por UC. |
| `TAIL` | Paso omitido por tailoring registrado en journal; no es un entregable faltante. |
| `CYCLE` | UC cubierto o promovido en una iteración cerrada del ledger; el cierre de E9 está pendiente. |
| `GAP` | Artefacto ausente sin evidencia de ejecución; diferido con motivo/deuda explícita. |
| `PARTIAL` | Evidencia histórica disponible hasta E8; E9 aún no ejecuta el paso. |

## Matriz 18 UCs × pasos 2-10

| UC | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9A | 9B | 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| UC01 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC02 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC03 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC04 | SHARED | OK | OK* | TAIL | TAIL | SHARED | SHARED | OK | OK | OK* |
| UC05 | SHARED | OK | OK* | TAIL | TAIL | SHARED | SHARED | OK | OK | OK* |
| UC06 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC07 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC08 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC09 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC10 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC11 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC12 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC13 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC14 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC15 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC16 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC17 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |
| UC18 | SHARED | OK | OK | TAIL | TAIL | SHARED | SHARED | OK | OK | OK |

## Matriz 18 UCs × pasos 11-18

| UC | 11 | 12 | 13 | 14A | 14B | 14C | 14D | 15 | 16 | 17 | 18 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| UC01 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC02 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC03 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC04 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC05 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC06 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC07 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC08 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC09 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC10 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC11 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC12 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC13 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC14 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC15 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC16 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC17 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |
| UC18 | TAIL | SHARED | SHARED | GAP | GAP | GAP | GAP | OK | OK | OK | PARTIAL |

**Notas de la matriz:** `OK*` aplica a UC04 y UC05 en contratos/UCR por los textos históricos `TBD EP-005`; `TAIL` en pasos 5, 6 y 11 está registrado en las notas de E1-E7 y en el tailoring de E8/E9; `GAP` en 14A-14D refleja la ausencia total de artefactos de test/verificación en `05 Test`; `PARTIAL` en paso 18 refleja el historial y flow audit cerrados hasta E8 y E9 aún abierta.

## Evidencia por UC

| UC | SSD escenarios | OC escenarios / contratos | TBD | 9A mapas (E#) | 9B DSD | UCR | Rank | Iteraciones cerradas | Process View |
| :--- | ---: | ---: | :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| UC01 | 3 | 3 / 3 | - | E2, E6 | 3 | 1 | 7 | E2 (slice), E6 (full) | Project Bootstrap |
| UC02 | 4 | 4 / 4 | - | E2 | 4 | 1 | 6 | E2 (full) | Inception Execution |
| UC03 | 1 | 1 / 2 | - | E1, E6 | 1 | 1 | 4 | E1 (slice), E6 (full) | Iteration Execution |
| UC04 | 2 | 2 / 4 | TBD EP-005 | E3, E6 | 2 | 1 | 7 | E3 (slice), E6 (full) | Construction Iteration |
| UC05 | 2 | 2 / 4 | TBD EP-005 | E5, E6 | 2 | 1 | 14 | E5 (slice), E6 (full) | Transition Execution |
| UC06 | 4 | 4 / 4 | - | E1, E2, E3, E5, E6 | 4 | 1 | 1 | E1 (full) | Gate Approval |
| UC07 | 4 | 4 / 4 | - | E3 | 4 | 1 | 7 | E3 (full) | Context Recovery |
| UC08 | 5 | 5 / 6 | - | E2 | 5 | 1 | 4 | E2 (full) | Domain Management |
| UC09 | 3 | 3 / 3 | - | E3 | 3 | 1 | 7 | E3 (full) | Active Step Resolution |
| UC10 | 2 | 2 / 2 | - | E1, E2, E6 | 2 | 1 | 3 | E1 (slice), E6 (full) | Artifact Validation |
| UC11 | 4 | 4 / 5 | - | E1, E6 | 4 | 1 | 1 | E1 (full) | Artifact Persistence |
| UC12 | 4 | 4 / 4 | - | E4 | 4 | 1 | 7 | E4 (full) | Flow Extension |
| UC13 | 3 | 3 / 3 | - | E5, E6 | 3 | 1 | 15 | E5 (full) | CLI Porting |
| UC14 | 3 | 3 / 3 | - | E4 | 3 | 1 | 7 | E4 (full) | Method Parity |
| UC15 | 4 | 4 / 4 | - | E4, E6 | 4 | 1 | 7 | E4 (slice), E6 (full) | Installation and Update |
| UC16 | 4 | 4 / 4 | - | E5, E6 | 4 | 1 | 15 | E5 (full) | Version Publication |
| UC17 | 3 | 3 / 3 | - | E6 | 3 | 1 | 15 | E6 (full) | Process Status Query |
| UC18 | 3 | 3 / 3 | - | E6 | 3 | 1 | 18 | E6 (full) | Approval Evidence Query |

Totales verificados: **18 SSDs**, **58 escenarios de SSD**, **65 secciones de contrato** (incluyendo operaciones reutilizadas), **58 DSD**, **18 UCR** y **19 Process Views** (18 UC + 1 soporte E7). Los **7 mapas de transición** son `E1`-`E6` (UC) más `E7` (soporte, sin UCs 01-18).

## Evidencia y hallazgos por paso

### Paso 2 — Domain Model, Domain Semantics, Domain Invariants

- **Estado:** `SHARED` para 18/18 UCs.
- **Evidencia:** `01 Business Modeling/Domain Model.md` incluye una fila de `Trace to Use Cases` para cada UC; `Domain Semantics.md` y `Domain Invariants.md` son maestros compartidos. `Domain Invariants.md` registra C1 (I31 retirado, I56 añadido); los UCs fully dressed citan solo invariantes activos.
- **Hallazgo:** sin gaps por UC; el inventario de invariantes trazado en la tabla del Domain Model cubre los 18 UCs.

### Paso 3 — System Sequence Diagrams

- **Estado:** `OK` para 18/18 UCs.
- **Evidencia:** 18 ficheros `02 Requirements/SSDs/SSD UCxx ...md`, 1 por UC, con **58 escenarios** y sección `Traceability`; los 4 SSD de soporte E7 no computan como UCs.
- **Hallazgo:** el número de escenarios de cada SSD coincide con sus DSD de paso 9B; sin gaps de presencia.

### Paso 4 — Operation Contracts

- **Estado:** `OK` para 16 UCs; `OK*` para UC04 y UC05.
- **Evidencia:** 18 ficheros `02 Requirements/Operation Contracts/UCxx ... - Operation Contracts.md`, **65 secciones de contrato**; todos enlazan su UC y SSD.
- **Hallazgo:** UC04 y UC05 conservan textos `TBD (EP-005)` en precondiciones/postcondiciones y checklist; no se reescriben (ver `DEBT-E9-05`). El resto no contiene TBD. No hay secciones de contrato faltantes respecto a sus SSDs.

### Paso 5 — UI Design

- **Estado:** `TAIL` para 18/18 UCs.
- **Evidencia:** `03 Design/UI/` contiene solo `.gitkeep`; las notas de E1-E7 registran pasos 5 y 6 omitidos por tailoring al no tener Elven-Forge alcance UI.
- **Hallazgo:** tailoring justificado; no se crean Design System, Visual Specs, Interaction Spec ni UI Technology Mapping artificiales.

### Paso 6 — Reports Design (TBD)

- **Estado:** `TAIL` para 18/18 UCs.
- **Evidencia:** el flujo declara el paso 6 como `TBD` sin artefacto; E1-E7 lo omitieron por tailoring.
- **Hallazgo:** sin alcance de informes; no hay artefacto que persistir.

### Paso 7 — Architectural Analysis

- **Estado:** `SHARED` para 18/18 UCs.
- **Evidencia:** `02 Requirements/Architectural Analysis/Architectural Analysis.md`, `Architectural Decisions.md`, `History/E1..E7 Architectural Analysis.md` y 24 Technical Memos; la trazabilidad de UCs se completa en la History y en la matriz del SW Architecture Document. El historial contiene referencias a los 18 UCs.
- **Hallazgo:** los memos individuales no cubren todos los UCs, pero el análisis arquitectónico es compartido por drivers/decisiones y no exige memo por UC; sin gap documental.

### Paso 8 — Logical View (packages)

- **Estado:** `SHARED` para 18/18 UCs.
- **Evidencia:** 6 diagramas maestros `*.packageDiagram.plantuml` en `03 Design/Logical View/`; los paquetes se trazan a escenarios en los mapas 9A y en los DSD 9B.
- **Hallazgo:** no hay diagrama de paquetes por UC porque el artefacto es maestro; los cambios de cada iteración se reflejan en los diagramas compartidos.

### Paso 9A — Domain-to-Design Transition

- **Estado:** `OK` para 18/18 UCs.
- **Evidencia:** 7 mapas `03 Design/Logical View/NN E# domain-to-design-transition.md` (E1-E7); cada UC aparece en 1-5 mapas (columna `9A mapas`). E7 es soporte y no referencia UCs 01-18.
- **Hallazgo:** UC04 y UC05 conservan TBD EP-005 en sus mapas históricos; el resto está trazado sin TBD.

### Paso 9B — Scenario Design (sequence + class)

- **Estado:** `OK` para 18/18 UCs.
- **Evidencia:** **58 DSD** `DSD UCxx ... - S#.sequenceDiagram.plantuml`, 1 por escenario, y 52 diagramas de clase; el número de DSD coincide con los escenarios del SSD en los 18 UCs. El chequeo `design-consistency.ps1` del baseline actual devuelve `DESIGN_CONSISTENCY errors=0 warnings=0 dcds=608 dsds=65 source=no`.
- **Hallazgo:** UC04 y UC05 conservan TBD EP-005 en el diseño histórico; sin errores de consistencia en el baseline actual.

### Paso 10 — Use Case Realization

- **Estado:** `OK` para 16 UCs; `OK*` para UC04 y UC05.
- **Evidencia:** 18 UCR en `03 Design/Use Case Realization/UCR UCxx ...md`, uno por UC, con escenarios, postcondiciones y SVG embebidos; UC06/UC11 y los upgrades E6 conservan la trazabilidad existente. Las 4 UCR de soporte E7 no son UCs 01-18.
- **Hallazgo:** UC04 y UC05 conservan TBD EP-005; el resto está completo. No hay UC sin UCR.

### Paso 11 — Reviewer Pass (Logical View)

- **Estado:** `TAIL` para 18/18 UCs (sin artefacto persistido por diseño).
- **Evidencia:** E1-E7 registran los pasos 11 y 12 omitidos por tailoring; E8 reabrió 12 con `--allow-any` porque 11 seguía tailoring-out; E9 no incluye 11 en sus pasos activos. En E9 se ejecutó `design-consistency.ps1` sobre el baseline actual: `errors=0 warnings=0 dcds=608 dsds=65 source=no`.
- **Hallazgo/deuda:** no existe un artefacto formal de veredicto del reviewer por UC/iteración; se registra como `DEBT-E9-01` (proceso histórico), mitigado por la validación de consistencia verde actual.

### Paso 12 — Data Model + JPA Mapping

- **Estado:** `SHARED` para 18/18 UCs.
- **Evidencia:** `03 Design/Data Model/` contiene 9 diagramas PlantUML (metamodelo documental, proceso, documentación, trazabilidad y 5 dominios de artefactos) y `jpa-mapping.md`; E1-E7 no ejecutaron el paso (tailored) y E8 lo reabrió para el metamodelo documental.
- **Hallazgo/deuda:** no existe mapeo JPA runtime por UC porque Elven-Forge no tiene runtime Spring Data JPA/base de datos; `jpa-mapping.md` documenta el skip rationale y el mapeo lógico de la documentación versionada. Se registra el alcance compartido/no-por-UC como `DEBT-E9-04`.

### Paso 13 — SW Architecture Document

- **Estado:** `SHARED` para 18/18 UCs.
- **Evidencia:** `03 Design/SW Architecture Document.md` con matriz de trazabilidad que referencia los 18 UCs; 19 Process Views (uno por UC más E7 support), `Design Decisions`, y 7 Architecture Deltas E1-E7. Cada UC tiene su Process View: ver columna `Process View` en la tabla por UC.
- **Hallazgo:** UC04 y UC05 reflejan sus TBD EP-005 históricos y la frontera vigente de UC05; sin UC ausente en la trazabilidad de arquitectura.

### Paso 14A — Acceptance Tests (ATDD)

- **Estado:** `GAP` para 18/18 UCs.
- **Evidencia:** `05 Test/` solo contiene `.gitkeep`; no existe `00 E9 Acceptance plan.md` ni ningún Acceptance Test Plan/feature de aceptación por UC. Las notas de E1-E7 declaran los pasos 14A-14D fuera de alcance por tailoring.
- **Hallazgo/deuda:** ausencia total de evidencia de aceptación en el dominio `elven-forge`; se registra como `DEBT-E9-02` (no se inventan planes ni features en E9).

### Paso 14B — TDD (code + tests) / Test Plan

- **Estado:** `GAP` para 18/18 UCs.
- **Evidencia:** `05 Test/` solo `.gitkeep`; no existe Test Plan por iteración/UC ni evidencia TDD asociada en el dominio.
- **Hallazgo/deuda:** mismo `DEBT-E9-02`; los scripts de test del framework no sustituyen el Test Plan trazado a UCs exigido por el flujo.

### Paso 14C — Acceptance Execution (GREEN)

- **Estado:** `GAP` para 18/18 UCs.
- **Evidencia:** sin `Scenario Reconciliation (14C)`, `Execution Evidence (14C)` ni `UI Evidence`/`UI Visual Review` en `05 Test/` (UI sin alcance).
- **Hallazgo/deuda:** mismo `DEBT-E9-02`; no hay ejecución de aceptación trazable a UCs en el dominio.

### Paso 14D — Iteration Verification

- **Estado:** `GAP` para 18/18 UCs.
- **Evidencia:** no existe `00 E? Iteration Verification.md` ni artefacto de verificación de iteración en `05 Test/` / `08 Project Management/`; `05 Test` solo `.gitkeep`.
- **Hallazgo/deuda:** mismo `DEBT-E9-02`; no se afirma READY ni cobertura de aceptación no evidenciada. (La cobertura 18/18 es cobertura de elaboración/ranking, no verificación de tests.)

### Paso 15 — Refine Requirements Ranking

- **Estado:** `OK` para 18/18 UCs.
- **Evidencia:** `08 Project Management/Requirements Ranking.md` revisión E9 (2026-12-18), con fila para los 18 UCs y referencias a todos en `Use Case Model`; prioridades sin cambios y cobertura global 18/18 full.
- **Hallazgo:** sin candidatos ausentes ni cambios de prioridad; E9 es refactor/soporte y no añade UCs.

### Paso 16 — Use Case fully dressed

- **Estado:** `OK` para 18/18 UCs.
- **Evidencia:** `02 Requirements/use-cases/UC01..UC18` contienen las 13 secciones required (`Goal`, `Scope`, `Level`, `Primary actor`, `Stakeholders and Interests`, `Preconditions`, `Success guarantee`, `Main Success Scenario`, `Extensions (or Alternate flows)`, `Special requirements`, `Technology and Data Variations List`, `Frequency of Occurrence`, `Miscellaneous`) y el diagrama de estado PlantUML entre `Goal` y `Scope` (18/18). E9 convirtió los 16 UCs que estaban en formato breve; UC06 y UC11 ya estaban fully dressed. `Use Case Model.md` enlaza los 18 UCs con SSD y Operation Contracts y separa cobertura de formato documental.
- **Hallazgo/corrección:** UC04 se alineó con el flujo de construcción implementado (AD-029, I56) y ya no conserva la anotación v1 obsoleta; UC05 conserva su frontera v1 `transitionNotAvailable` (EP-005). Sin UCs en brief.

### Paso 17 — Cycle Close

- **Estado:** `CYCLE` para 18/18 UCs (cada UC está en al menos una iteración cerrada E1-E6; E9 sigue `in_progress`).
- **Evidencia:** `Elaboration Iterations Ledger.json` tiene E1-E8 cerradas y E9 abierta; la columna `Iteraciones cerradas` muestra la cobertura/promoción de cada UC. No existe `openspec/iterations/` ni delta-merge; el cierre de E9 (paso 17) queda pendiente de `OK 16` y decisión posterior.
- **Hallazgo:** sin UC huérfano de ciclo cerrado; el cierre de ciclo de E9 no se anticipa en este barrido.

### Paso 18 — Elaboration History + Flow Audit

- **Estado:** `PARTIAL` para 18/18 UCs.
- **Evidencia:** `Elaboration Iterations History.md` renderiza E1-E8 cerradas y `Flow Audit Report.md` / `Flow Audit Ledger.json` cubren E1-E8 (`sources=8`); E9 está abierta en el ledger y excluida de la media (`include_in_average: false`). La media histórica se mantiene en 0,44 días/UC (8 días / 18 UCs).
- **Hallazgo:** no hay evidencia de E9 en history/audit porque el paso 18 se ejecutará tras `OK 17`; se registrará al cierre E9 sin tocar la media.

## Correcciones aplicadas en E9

- Conversión de los 16 UCs breves a fully dressed con todas las secciones obligatorias; UC04 corregido para describir el flujo de construcción implementado; UC05 conserva la frontera v1 y `TBD EP-005`.
- `Use Case Model.md`: enlaces reales a los 18 SSDs y Operation Contracts; estado documental 18/18 fully dressed; retirada la anotación obsoleta de UC04 y conservada la frontera de UC05; nota explícita que separa cobertura de formato documental.
- `state.yaml`, ledger, journal y estado de artefactos actualizados para el paso 16 de E9 (sin modificar código ni tests).
- No se reabrieron artefactos aprobados de pasos 2-15: el barrido no encontró errores de consistencia que exijan revisión; los hallazgos históricos se registran como deuda.

## Deuda y diferidos

| ID | Ámbito / pasos | Hallazgo | Motivo y disposición | Owner |
| :--- | :--- | :--- | :--- | :--- |
| `DEBT-E9-01` | Paso 11 (todos los UCs) | No hay artefacto persistido de Reviewer Pass; pasos 11-12 fueron tailoring-out en E1-E7 y 11 sigue fuera en E8/E9. | Proceso histórico; `design-consistency.ps1` actual da 0 errores/0 warnings. Deferido; no se simula veredicto en E9. | Mantenedor |
| `DEBT-E9-02` | Pasos 14A-14D (todos los UCs) | `05 Test` solo tiene `.gitkeep`; no hay Acceptance Test Plan, Test Plan, evidencia 14C ni Iteration Verification. | Elaboración de Elven-Forge no produjo tests/verificación por UC y E1-E7 tailoring-out 14A-14D; E9 es refactor documental y no inventa evidencia. Requiere trabajo de test/verificación posterior. | Mantenedor / Desarrollador |
| `DEBT-E9-03` | Pasos 5-6 (todos los UCs) | Sin Design System, Visual Specs, Interaction Spec, UI Mapping ni Reports Design. | Sin alcance UI/informes en el framework; tailoring registrado en E1-E7 y `03 Design/UI` solo `.gitkeep`. No es un gap funcional de esta iteración. | Mantenedor |
| `DEBT-E9-04` | Paso 12 (todos los UCs) | Data Model/JPA es un metamodelo documental compartido, no un mapeo por UC; E1-E7 lo omitieron por tailoring. | Elven-Forge no tiene runtime Spring Data JPA/base de datos; `jpa-mapping.md` documenta el skip rationale. Deferido como alcance compartido. | Mantenedor |
| `DEBT-E9-05` | Pasos 3, 4, 9A, 9B, 10, 13 (UC04/UC05) | UC04 y UC05 conservan `TBD EP-005` en artefactos históricos E3/E5/E6; UC05 mantiene `transitionNotAvailable`. | UC04 ya tiene flujo de construcción implementado en `flows/construction.*` (AD-029, I56; I31 retirado), pero sus artefactos previos no se reescriben (AD-025). UC05 sigue en frontera v1 hasta manifiestos de transición. Deferido con textos TBD explícitos. | Mantenedor |
| `DEBT-E9-06` | Deployment/CM/Environment (fuera de pasos 2-18) | `06 Deployment`, `07 Configuration & CM` y `09 Enviroment` solo contienen `.gitkeep`; faltan Deployment View, Release Plan, Data Migration Plan, Deployment Plan, Configuration Management Plan, Change Control y Environment Setup. | La elaboración no produce estos artefactos y E9 no los crea; se registran explícitamente como ausencia/deuda para fases posteriores. | Mantenedor / Desarrollador |

## Validación del barrido

- Checks compartidos `Use Case fully dressed`: 18/18 ficheros con las 13 secciones requeridas y `Main Success Scenario`; plantilla de caso de uso: 18/18 con diagrama de estado PlantUML entre `Goal` y `Scope` y `-checkonly` exit 0. `validate_step.py --step 16 --phase elaboration` no declara checks de paso y se sustituyó por la comprobación del check compartido y de la plantilla.
- `design-consistency.ps1 -DesignRoot ".agents/openspec/artifacts/elven-forge/03 Design/Logical View"`: `errors=0 warnings=0 dcds=608 dsds=65 source=no`.
- `validate-iteration-history.ps1`: `OK: iterations=9 average_days=0.44 total_days=8 total_ucs=18`; E9 permanece `in_progress` y fuera de la media.
- `Use Case Model.md`: 56 enlaces resueltos (18 UC + 18 SSD + 18 OC + ranking + sweep), 18 entradas primarias de UC, sin `pending`/`Brief`/`v1 pendiente`; PlantUML `-checkonly` exit 0.
- `git diff --check` en `.agents`: sin errores de whitespace; solo artefactos documentales de `elven-forge` modificados/añadidos en el borrador de E9.
