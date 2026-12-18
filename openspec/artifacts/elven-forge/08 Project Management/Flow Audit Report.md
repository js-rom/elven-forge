# Auditoria de Flujo de Elaboracion

<!-- BEGIN GENERATED:flow-audit -->

## Metodologia

- **Fuente:** `Flow Audit Ledger.json` y commits de git.
- **Unidad:** dias con al menos un commit asignado a un paso.
- **Clasificacion:** mensaje del commit, rutas cambiadas y evidencia de `state.yaml`.
- **Exclusiones:** frontend generado, `out/`, `todo/`, schemas y submodulo `.agents` se registran como tooling.
- **Limite retrospectivo:** no hay timestamps de aprobacion; no se calculan esperas ni latencia de revision.
- **Corte:** 2026-12-18T21:57:08+01:00.

## Cobertura

| Iteracion | Estado | Dias con commits | Pasos detectados | Dias con solape |
| :--- | :--- | ---: | ---: | ---: |
| E1 | Cerrada | 2 | 11 | 2 |
| E2 | Cerrada | 2 | 10 | 2 |
| E3 | Cerrada | 1 | 10 | 1 |
| E4 | Cerrada | 1 | 11 | 1 |
| E5 | Cerrada | 1 | 11 | 1 |
| E6 | Cerrada | 1 | 11 | 1 |
| E7 | Cerrada | 1 | 11 | 1 |
| E8 | Cerrada | 2 | 9 | 2 |
| E9 | Cerrada | 1 | 3 | 1 |

## Resumen por iteracion

### E1

- Dias con commits: **2**.
- Pasos detectados: **11**.
- Dias con solape entre pasos: **2**.
- Pasos con mas actividad: 10 Use Case Realization (1d/2c); 8 Logical View packages (1d/1c); 7 Architectural Analysis (1d/1c)

### E2

- Dias con commits: **2**.
- Pasos detectados: **10**.
- Dias con solape entre pasos: **2**.
- Pasos con mas actividad: 1 Iteration Plan (1d/2c); 7 Architectural Analysis (1d/1c); 9B Scenario design (1d/1c)

### E3

- Dias con commits: **1**.
- Pasos detectados: **10**.
- Dias con solape entre pasos: **1**.
- Pasos con mas actividad: 8 Logical View packages (1d/1c); 3 SSDs (1d/1c); 9A Domain-to-Design (1d/1c)

### E4

- Dias con commits: **1**.
- Pasos detectados: **11**.
- Dias con solape entre pasos: **1**.
- Pasos con mas actividad: 10 Use Case Realization (1d/1c); 4 Operation Contracts (1d/1c); 9B Scenario design (1d/1c)

### E5

- Dias con commits: **1**.
- Pasos detectados: **11**.
- Dias con solape entre pasos: **1**.
- Pasos con mas actividad: 1 Iteration Plan (1d/1c); 3 SSDs (1d/1c); 2 Domain Model (1d/1c)

### E6

- Dias con commits: **1**.
- Pasos detectados: **11**.
- Dias con solape entre pasos: **1**.
- Pasos con mas actividad: 17 Cycle close (1d/1c); 10 Use Case Realization (1d/1c); 2 Domain Model (1d/1c)

### E7

- Dias con commits: **1**.
- Pasos detectados: **11**.
- Dias con solape entre pasos: **1**.
- Pasos con mas actividad: 17 Cycle close (1d/1c); 13 SW Architecture (1d/1c); 9A Domain-to-Design (1d/1c)

### E8

- Dias con commits: **2**.
- Pasos detectados: **9**.
- Dias con solape entre pasos: **2**.
- Pasos con mas actividad: 12 Data Model (1d/2c); 2 Domain Model (1d/1c); 1 Iteration Plan (1d/1c)

### E9

- Dias con commits: **1**.
- Pasos detectados: **3**.
- Dias con solape entre pasos: **1**.
- Pasos con mas actividad: 17 Cycle close (1d/1c); 16 Fully dressed UC (1d/1c); 1 Iteration Plan (1d/1c)

## Top pasos por actividad

| Iteracion | Paso | Nombre | Dias con commits | Commits | Span | Confianza |
| :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| E8 | 12 | Data Model | 1 | 2 | 1 | Alta |
| E2 | 1 | Iteration Plan | 1 | 2 | 1 | Alta |
| E1 | 10 | Use Case Realization | 1 | 2 | 1 | Alta |
| E3 | 9A | Domain-to-Design | 1 | 1 | 1 | Alta |
| E7 | 9A | Domain-to-Design | 1 | 1 | 1 | Alta |
| E6 | 9B | Scenario design | 1 | 1 | 1 | Alta |
| E6 | 10 | Use Case Realization | 1 | 1 | 1 | Alta |
| E6 | 17 | Cycle close | 1 | 1 | 1 | Alta |

## Mapa de calor por fecha

| Iteracion | Paso | 12-15 | 12-16 | 12-17 | 12-18 |
| :--- | :--- | --- | --- | --- | --- |
| E1 | 1 | X |  |  |  |
| E1 | 10 |  | X |  |  |
| E1 | 13 |  | X |  |  |
| E1 | 15 | X |  |  |  |
| E1 | 2 | X |  |  |  |
| E1 | 3 | X |  |  |  |
| E1 | 4 | X |  |  |  |
| E1 | 7 | X |  |  |  |
| E1 | 8 |  | X |  |  |
| E1 | 9A |  | X |  |  |
| E1 | 9B |  | X |  |  |
| E2 | 1 |  | X |  |  |
| E2 | 10 |  |  | X |  |
| E2 | 13 |  |  | X |  |
| E2 | 2 |  | X |  |  |
| E2 | 3 |  |  | X |  |
| E2 | 4 |  |  | X |  |
| E2 | 7 |  |  | X |  |
| E2 | 8 |  |  | X |  |
| E2 | 9A |  |  | X |  |
| E2 | 9B |  |  | X |  |
| E3 | 1 |  |  | X |  |
| E3 | 10 |  |  | X |  |
| E3 | 13 |  |  | X |  |
| E3 | 2 |  |  | X |  |
| E3 | 3 |  |  | X |  |
| E3 | 4 |  |  | X |  |
| E3 | 7 |  |  | X |  |
| E3 | 8 |  |  | X |  |
| E3 | 9A |  |  | X |  |
| E3 | 9B |  |  | X |  |
| E4 | 1 |  |  | X |  |
| E4 | 10 |  |  | X |  |
| E4 | 13 |  |  | X |  |
| E4 | 18 |  |  | X |  |
| E4 | 2 |  |  | X |  |
| E4 | 3 |  |  | X |  |
| E4 | 4 |  |  | X |  |
| E4 | 7 |  |  | X |  |
| E4 | 8 |  |  | X |  |
| E4 | 9A |  |  | X |  |
| E4 | 9B |  |  | X |  |
| E5 | 1 |  |  | X |  |
| E5 | 10 |  |  | X |  |
| E5 | 13 |  |  | X |  |
| E5 | 17 |  |  | X |  |
| E5 | 2 |  |  | X |  |
| E5 | 3 |  |  | X |  |
| E5 | 4 |  |  | X |  |
| E5 | 7 |  |  | X |  |
| E5 | 8 |  |  | X |  |
| E5 | 9A |  |  | X |  |
| E5 | 9B |  |  | X |  |
| E6 | 1 |  |  | X |  |
| E6 | 10 |  |  | X |  |
| E6 | 13 |  |  | X |  |
| E6 | 17 |  |  | X |  |
| E6 | 2 |  |  | X |  |
| E6 | 3 |  |  | X |  |
| E6 | 4 |  |  | X |  |
| E6 | 7 |  |  | X |  |
| E6 | 8 |  |  | X |  |
| E6 | 9A |  |  | X |  |
| E6 | 9B |  |  | X |  |
| E7 | 1 |  |  | X |  |
| E7 | 10 |  |  | X |  |
| E7 | 13 |  |  | X |  |
| E7 | 17 |  |  | X |  |
| E7 | 2 |  |  | X |  |
| E7 | 3 |  |  | X |  |
| E7 | 4 |  |  | X |  |
| E7 | 7 |  |  | X |  |
| E7 | 8 |  |  | X |  |
| E7 | 9A |  |  | X |  |
| E7 | 9B |  |  | X |  |
| E8 | 1 |  |  | X |  |
| E8 | 12 |  |  | X |  |
| E8 | 14B |  |  |  | X |
| E8 | 14D |  |  |  | X |
| E8 | 15 |  |  | X |  |
| E8 | 16 |  |  |  | X |
| E8 | 17 |  |  |  | X |
| E8 | 18 |  |  |  | X |
| E8 | 2 |  |  | X |  |
| E9 | 1 |  |  |  | X |
| E9 | 16 |  |  |  | X |
| E9 | 17 |  |  |  | X |

## Metricas de agente

- Gate rechazados: **1**.
- Errores de validador: **0**.
- Rutas atras: **0**.
- Cambios de test tras aprobacion: **0**.
- Cambios de feature tras aprobacion: **0**.
- Reaperturas de test: **0**.
- Mutation score: **-**.
- Supervivientes de mutacion: **0**.
- Mutantes sin cobertura: **0**.
- Quality gate: **-**.
- Quality verdict: **-**.
- Hallazgos criticos: **0**.
- Cobertura: **-**.
- Duplicacion: **-**.
- Bytes de state: **15928**.
- Eventos registrados: **6**.

| Paso | Gate rechazados | Errores de validador | Rutas atras | Cambios test | Cambios feature | Reopens | Mut score | Quality | Crit |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 16 | 1 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 17 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 18 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |

## Hallazgos manuales

| Iteracion | Paso | Hallazgo | Impacto |
| :--- | :--- | :--- | :--- |
| E1 | 10 | Correccion posterior de la ruta de exportacion SVG en los UCR (commits a026695, fd39ca3; 22 SVG movidos a .agents/out y 46 referencias reescritas). | rework |
| E1 | 13/17 | Los pasos 11, 12 y 14A-16 estan fuera del alcance por tailoring; el manifest generico exige approved.12 y approved.16 y los gates 13 y 17 se registraron con --allow-any. | process_gap |
| E1 | 8/9A/9B | Los pasos 8, 9A y 9B no tienen checks declarados en step-checks.json y se validaron manualmente (con design-consistency.ps1 para clases/DSD). | process_gap |
| E1 | 1/15 | El rango incluye commits de documentacion de uso (Plan 2: fd8419e, c167c4a, 30301ef, aac2d92) y el parche de framework ea005f1 (E23 Step 15), que la regla de mensaje clasifica como paso 15 de E1; son ruido de rango, no trabajo de E1. | range_noise |
| E2 | 1 | Correccion de alcance del navegador en PASO 1: de 14 UCs propuestos a los 3 primeros pendientes del ranking (UC08, UC02, UC01); 11 UCs diferidos a E3+. | scope_churn |
| E2 | 9B/13 | Se anadio la clase nueva CheckEngine y execution.validation.classDiagram en 9B; los gates 13 y 17 se registraron con --allow-any por tailoring de approved.12 y approved.16. | process_gap |
| E2 | 10 | Exportacion de 32 SVG en .agents/out y UCR UC08/UC02 con 44 imagenes embebidas; sin fallos de exportacion ni enlaces rotos. | evidence_ok |
| E3 | 1 | PASO 1 sin correccion de alcance: el navegador confirmo los 3 siguientes UC pendientes del ranking (UC04 slice, UC07 y UC09 full) y 8 UCs diferidos a E4+. | scope_decision |
| E3 | 9B/13/17 | Tailoring de E3: gates 13 y 17 registrados con --allow-any (approved.12/approved.16 no aplicables); 9B anadio la arista orchestration.phases -> execution.indexing sin paquetes ni clases nuevas. | process_gap |
| E3 | 9B/10 | Exportacion de 39 SVG en .agents/out; UCR UC07/UC09 con 33 imagenes embebidas y 21/21 postcondiciones; design-consistency 0 errores/0 avisos (21 clasificadores, 24 DSD). | evidence_ok |
| E3 | 17 | El commit de cycle close E3 (c636a0c) queda unclassified en el flow audit porque su asunto no contiene PASO/STEP ni patron de paso, igual que E2; mejorar la convencion de mensajes de cierre. | process_gap |
| E3 | 1/18 | Leccion para E4: fijar el timebox del Iteration Plan desde la estimacion de horas de las tareas ya calibradas (15.5 h en E3) en lugar de una ventana fija de 2 semanas; E3 planifico hasta 2026-12-30 y cerro en 1 dia (-13 dias). | estimation_convention |
| E4 | 1 | PASO 1 sin correccion de alcance: el navegador confirmo los 3 siguientes UC pendientes del ranking (UC12 full, UC14 full, UC15 slice) y 5 UCs diferidos a E5+ (UC05, UC13, UC16, UC17, UC18). | scope_decision |
| E4 | 9B/13/17 | Tailoring de E4: gates 13 y 17 registrados con --allow-any (approved.12/approved.16 no aplicables); 9B anadio las clases FlowMap, ParityChecker (execution.parity) e Installation y las aristas orchestration.phases -> execution.parity y -> storage.schema sin paquetes nuevos. | process_gap |
| E4 | 9B/10/13 | Exportacion de 47/47 SVG en .agents/out (0 fallos); UCR UC12/UC14 con 39 imagenes embebidas y 22/22 postcondiciones; design-consistency 0 errores/0 avisos (24 clasificadores, 31 DSD); validate_step --step 13 OK (10 checks). | evidence_ok |
| E4 | 1/18 | Timebox E4 derivado de la estimacion calibrada (15.5 h -> 2 dias laborables: 2026-12-17..2026-12-18); cierre en 1 dia efectivo (-1 dia). | estimation_convention |
| E4 | 17 | El commit de cycle close E4 (598912e) incluye 'advance to step 18' en el asunto y la regla de mensaje lo clasifica como paso 18 dentro del rango E4; la convencion de mensajes de cierre sigue pendiente. | process_gap |
| E4 | 13 | Tres invocaciones transitorias de validate_step --file en 13 (patron de artefacto no aplicable al archivo indicado) registraron 20 errores de telemetria (12+4+4) y 0 errores en la validacion final de 13; Agent Metrics los computa como validator_errors. | telemetry_noise |
| E5 | 1 | PASO 1 sin correccion de alcance: el navegador confirmo los 3 siguientes UC pendientes del ranking (UC05 slice, UC13 full, UC16 full) y 2 UCs diferidos a E6+ (UC17, UC18). | scope_decision |
| E5 | 9B/13/17 | Tailoring de E5: gates 13 y 17 registrados con --allow-any (approved.12/approved.16 no aplicables); 9B anadio el class diagram elvenforge.adapters con AdapterSurface y 7 DSD; PhaseDriver anadio 7 operaciones E5 y las aristas adapters -> method.contracts/method.flows. | process_gap |
| E5 | 9B/10/13 | Exportacion de 55/55 SVG en .agents/out (0 fallos); UCR UC13/UC16 con 33 imagenes embebidas y 21/21 postcondiciones; design-consistency 0 errores/0 avisos (25 clasificadores, 38 DSD); validate_step --step 13 OK (10 checks). | evidence_ok |
| E5 | 1/18 | Timebox E5 derivado de la estimacion calibrada (15.5 h -> 2 dias laborables: 2026-12-17..2026-12-18); cierre en 1 dia efectivo (-1 dia). | estimation_convention |
| E5 | 17 | El commit de cycle close E5 (47791d4) incluye PASO 17 en el asunto y la regla de mensaje lo clasifica como paso 17 en el flow audit (mejora respecto a E3/E4). | process_improvement |
| E6 | 0/1 | Ampliacion de alcance E6 antes del PASO 1: ademas de UC17/UC18 (full), el navegador anadio los 6 slices existentes UC10/UC03/UC01/UC04/UC15/UC05 para elevarlos a full; objetivo 18/18 UCs full. | scope_decision |
| E6 | 9B/13/17 | Tailoring de E6: gates 13 y 17 con --allow-any (approved.12/approved.16 no aplicables); 20 DSD nuevos (14 upgrades + 6 UC17/UC18) y 10 operaciones E6 en PhaseDriver sin clases/paquetes nuevos; 6 package diagrams E6 sin aristas; 2 Process Views nuevos (18 total). | process_gap |
| E6 | 9B/10/13 | Exportacion de 75/75 SVG en .agents/out (0 fallos); 8 UCR E6 con 103 imagenes embebidas y 78/78 postcondiciones; design-consistency 0 errores/0 avisos (25 clasificadores, 58 DSD); validate_step --step 13 OK (10 checks); PlantUML 18/18 process views. | evidence_ok |
| E6 | 1/18 | Timebox E6 de 3 dias laborables derivado de 21.0 h de tareas calibradas (2026-12-17..2026-12-21); cierre real en 1 dia efectivo (-4 dias planificados, -2 dias laborables). | estimation_convention |
| E6 | 17 | El commit de cycle close E6 (4a3ad1a) incluye PASO 17 en el asunto y se clasifica como paso 17; el commit de ampliacion de alcance (a9b32fb) queda unclassified en el flow audit. | process_improvement |
| E6 | 18 | Cobertura cerrada 18/18 UCs full con 18 UCR y 206/206 postcondiciones verificadas; 6 slices elevados a full sin reabrir iteraciones cerradas y sin doble conteo en la media (counts_for_average false). | scope_completion |
| E6 | 10 | La primera generacion de 8 UCR escribio enlaces de class diagram/SVG con prefijo duplicado (elvenforge.elvenforge...); validate_step registro 107 errores de telemetria antes de corregir el generador. Validacion final de los 8 UCR: 0 errores/0 avisos; las UCR persistidas resuelven 103/103 SVG y 78/78 postcondiciones. | telemetry_noise |
| E7 | 1 | Iteracion de soporte/tooling S1-S4 sin UCs nuevos: feedback temprano SonarQube (Community local + SonarQube for IDE Connected Mode + SonarQube MCP Server oficial), politica estricta de bloqueo de los cuatro tipos y configuracion local del host; cobertura global 18/18 full sin cambios y E7 no computa en la media (include_in_average false). | scope_decision |
| E7 | 9B/13/17 | Tailoring E7: gates 13 y 17 con --allow-any por pasos 11-12, 14A-14D y 15-16 fuera de ejecucion; se anadieron 4 SSDs, 4 Operation Contracts, 7 DSDs y 4 UCRs de soporte E7-S1..S4 (21 postcondiciones) y QualityGateEngine en execution.validation (26 clasificadores, 65 DSDs, 19 process views). | process_gap |
| E7 | 13 | Validacion E7: validate_step --step 13 OK; design-consistency 0 errores/0 avisos dcds=26 dsds=65; PlantUML 19/19 process views; export 82/82 SVG; test_gates.py, test_paths.py, check_parity.py y build_docs --check OK; validate_step --step 10 OK en 4 UCR. | evidence_ok |
| E7 | 13/17 | Smoke local Sonar: opencode mcp list muestra sonarqube connected; MCP oficial expone analyze_file_list via SonarQube for IDE Connected Mode (puerto 64120, status disponible), pero la llamada real devolvio HTTP 500 en /sonarlint/api/analysis/files; registrado como bridge skip/warning, nunca PASS, con gate de servidor obligatorio. | tooling_observation |
| E7 | 17 | Cierre E7 con 11 commits y 1 dia efectivo (5f82655..50cd7e3); el arbol .agents tiene cambios ajenos preexistentes en README.md y docs/ no tocados por E7, por lo que working_tree_clean_at_close=false queda documentado en ledger. Config host local ignorada (.vscode/opencode/.env) y pom.xml del host modificado fuera del submodulo. | process_observation |
| E8 | 1 | E8 es una iteracion de refactor/soporte sin UCs nuevos; el alcance se amplio con Trazabilidad generica y TrazabilidadArtefactos (40 tipos de artefacto, 269 dependencias), 41 diagramas de clases Logical View por artefacto y Data Model de artefactos (202 tablas de detalle + 9 comunes). Cobertura global 18/18 full sin cambios; ningun Scope ID computa en la media (include_in_average false). | scope_decision |
| E8 | 2/12 | Refinamiento Domain Model: Trazabilidad generica separada de TrazabilidadArtefactos (ArtifactType, ArtifactDependency, DependencyEvidence, ProblemIdea, PlanTask), invariantes I57-I62, 40 subpaquetes/archivos por artefacto y 269 relaciones de dependencia con cross-references package.name; Data Model de artefactos generado desde Logical View con 202 tablas de detalle y tablas comunes de revision/checklist/referencias/dependencias. | evidence_ok |
| E8 | 17/18 | Validacion de cierre E8: validate_step --phase elaboration --step 2 --domain elven-forge OK; PlantUML checkonly 41/41 Logical View y 9/9 Data Model; design-consistency errors=0 warnings=0 dcds=608; jpa-mapping links 0 roteros; git diff --check OK; historial y flow audit validados. | evidence_ok |
| E8 | 17/18 | El rango git 3fcc248..6ef240d incluye commits concurrentes no-E8 (efcfd5f docs README y 52343c1 construction phase flow E24) y los commits ddfd696, bb1e1bf y dfb5e7b usan prefijo E25 heredado del estado activo del host aunque corresponden a refinamientos E8; se documenta como caveat de clasificacion retrospectiva. | process_observation |
| E8 | 17/18 | E8 cerrada con 10 commits y 2 dias efectivos (3fcc248..6ef240d), arbol .agents limpio; la fase elaboration permanece in_progress en paso 19 a la espera de decision explicita de cierre de fase. | process_observation |
| E9 | 1 | E9 es refactor/soporte documental sin UCs nuevos: convierte los 16 briefs (UC01-UC05, UC07-UC10, UC12-UC18) a fully dressed con 13 secciones y diagrama de estado PlantUML entre Goal y Scope, alinea UC04 al flujo de construccion implementado (AD-029, I56) y conserva la frontera v1 transitionNotAvailable y TBD EP-005 en UC05; actualiza Use Case Model (18/18 fully dressed, 56 enlaces a UC/SSD/OC) y anade la matriz 09 E9 UC Artifact Sweep (18 UCs x pasos 2-18) con deuda DEBT-E9-01..06. Cobertura global 18/18 full sin cambios; include_in_average false. | scope_decision |
| E9 | 16/18 | Validacion E9: 18/18 casos con 13 secciones y diagrama de estado PlantUML checkonly 0 errores; Use Case Model 56 enlaces resueltos sin pending/Brief; design-consistency errors=0 warnings=0 dcds=608 dsds=65; validate-iteration-history OK iterations=9 average_days=0.44 total_days=8 total_ucs=18; git diff --check OK. | evidence_ok |
| E9 | 16 | El barrido registra deuda diferida sin inventar evidencia: DEBT-E9-01 Reviewer Pass sin artefacto (mitigado por design-consistency verde), DEBT-E9-02 sin Acceptance Test Plan/Test Plan/14C/Iteration Verification (05 Test solo .gitkeep; E1-E7 tailoring-out 14A-14D), DEBT-E9-03 UI/Reports tailoring, DEBT-E9-04 Data Model compartido sin JPA runtime por UC, DEBT-E9-05 TBD EP-005 historicos UC04/UC05 y DEBT-E9-06 Deployment/CM/Environment ausentes. | process_gap |
| E9 | 17/18 | E9 cerrada con 3 commits y 1 dia efectivo (6886971..2ca4308: plan 4da7ce5, step 16 e1f6c54, step 17 2ca4308); el rango no contiene commits concurrentes ajenos, el arbol .agents queda limpio al cierre y no se tocaron codigo, tests, configuracion del host ni cambios ajenos; sin openspec/iterations ni delta-merge. | process_observation |
| E9 | 1/16/18 | La validacion de gate OK 16 con check-order fallo por precondition approved.15 no aplicable al tailoring E9 [1,16,17,18,19] y se autorizo con --allow-any documentado; validate_step no declara checks para el paso 16 y se aplico manualmente el check compartido Use Case fully dressed mas la plantilla (diagrama de estado). Mejora: declarar checks de paso 16 y precondiciones de tailoring en el manifiesto para evitar --allow-any en futuras iteraciones. | process_improvement |

## Tooling y no clasificado

- Commits de tooling: **1**.
- Commits no clasificados: **8**.
- Los commits de tooling no se usan para diagnosticar cuellos de botella de desarrollo.

## Hipotesis de mejora

1. **Reducir retrabajo tardio:** si 14B-14D y los reajustes de UI/diseno concentran actividad, adelantar validaciones automaticas de conformidad y enlaces.
2. **Congelar alcance tras PASO 15:** si 15-16 acumulan cambios, introducir control de cambios para UCs y ranking.
3. **Reducir trabajo en paralelo:** si hay muchos dias con solape, limitar WIP y cerrar un paso antes de abrir el siguiente.
4. **Automatizar trabajo repetitivo:** state, schemas, espejos y exportacion de diagramas no deberian consumir dias de desarrollo.
5. **Instrumentar tiempos por paso:** anadir timestamps de inicio/aprobacion para medir espera y flow efficiency.

## Experimentos recomendados

| Experimento | Metrica | Esfuerzo |
| :--- | :--- | :--- |
| Preflight automatico antes de 14B/14D | Dias de 14D y defectos de conformidad | Medio |
| Congelacion de alcance tras PASO 15 | Dias de 16 y reaperturas | Bajo |
| Limite WIP: un paso activo | Dias con solape | Medio |
| Automatizar diagramas/estado/schemas | Dias de tooling | Bajo |
| Registrar timestamps por paso | Lead time y espera | Bajo |

## Siguiente medicion

Repetir la auditoria tras la siguiente iteracion cerrada y comparar mediana de dias por paso, dias con solape y reaperturas.

<!-- END GENERATED:flow-audit -->

_Actualizado: 2026-12-18T21:57:08+01:00._
