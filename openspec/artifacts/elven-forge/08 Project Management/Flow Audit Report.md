# Auditoria de Flujo de Elaboracion

<!-- BEGIN GENERATED:flow-audit -->

## Metodologia

- **Fuente:** `Flow Audit Ledger.json` y commits de git.
- **Unidad:** dias con al menos un commit asignado a un paso.
- **Clasificacion:** mensaje del commit, rutas cambiadas y evidencia de `state.yaml`.
- **Exclusiones:** frontend generado, `out/`, `todo/`, schemas y submodulo `.agents` se registran como tooling.
- **Limite retrospectivo:** no hay timestamps de aprobacion; no se calculan esperas ni latencia de revision.
- **Corte:** 2026-12-17T13:05:29+01:00.

## Cobertura

| Iteracion | Estado | Dias con commits | Pasos detectados | Dias con solape |
| :--- | :--- | ---: | ---: | ---: |
| E1 | Cerrada | 2 | 11 | 2 |
| E2 | Cerrada | 2 | 10 | 2 |
| E3 | Cerrada | 1 | 10 | 1 |

## Resumen por iteracion

### E1

- Dias con commits: **2**.
- Pasos detectados: **11**.
- Dias con solape entre pasos: **2**.
- Pasos con mas actividad: 10 Use Case Realization (1d/2c); 13 SW Architecture (1d/1c); 7 Architectural Analysis (1d/1c)

### E2

- Dias con commits: **2**.
- Pasos detectados: **10**.
- Dias con solape entre pasos: **2**.
- Pasos con mas actividad: 1 Iteration Plan (1d/2c); 2 Domain Model (1d/1c); 3 SSDs (1d/1c)

### E3

- Dias con commits: **1**.
- Pasos detectados: **10**.
- Dias con solape entre pasos: **1**.
- Pasos con mas actividad: 9B Scenario design (1d/1c); 13 SW Architecture (1d/1c); 4 Operation Contracts (1d/1c)

## Top pasos por actividad

| Iteracion | Paso | Nombre | Dias con commits | Commits | Span | Confianza |
| :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| E1 | 10 | Use Case Realization | 1 | 2 | 1 | Alta |
| E2 | 1 | Iteration Plan | 1 | 2 | 1 | Alta |
| E3 | 9B | Scenario design | 1 | 1 | 1 | Alta |
| E1 | 2 | Domain Model | 1 | 1 | 1 | Alta |
| E2 | 3 | SSDs | 1 | 1 | 1 | Media |
| E1 | 13 | SW Architecture | 1 | 1 | 1 | Alta |
| E1 | 7 | Architectural Analysis | 1 | 1 | 1 | Media |
| E2 | 9B | Scenario design | 1 | 1 | 1 | Alta |

## Mapa de calor por fecha

| Iteracion | Paso | 12-15 | 12-16 | 12-17 |
| :--- | :--- | --- | --- | --- |
| E1 | 1 | X |  |  |
| E1 | 10 |  | X |  |
| E1 | 13 |  | X |  |
| E1 | 15 | X |  |  |
| E1 | 2 | X |  |  |
| E1 | 3 | X |  |  |
| E1 | 4 | X |  |  |
| E1 | 7 | X |  |  |
| E1 | 8 |  | X |  |
| E1 | 9A |  | X |  |
| E1 | 9B |  | X |  |
| E2 | 1 |  | X |  |
| E2 | 10 |  |  | X |
| E2 | 13 |  |  | X |
| E2 | 2 |  | X |  |
| E2 | 3 |  |  | X |
| E2 | 4 |  |  | X |
| E2 | 7 |  |  | X |
| E2 | 8 |  |  | X |
| E2 | 9A |  |  | X |
| E2 | 9B |  |  | X |
| E3 | 1 |  |  | X |
| E3 | 10 |  |  | X |
| E3 | 13 |  |  | X |
| E3 | 2 |  |  | X |
| E3 | 3 |  |  | X |
| E3 | 4 |  |  | X |
| E3 | 7 |  |  | X |
| E3 | 8 |  |  | X |
| E3 | 9A |  |  | X |
| E3 | 9B |  |  | X |

## Metricas de agente

- Gate rechazados: **2**.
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
- Bytes de state: **15381**.
- Eventos registrados: **29**.

| Paso | Gate rechazados | Errores de validador | Rutas atras | Cambios test | Cambios feature | Reopens | Mut score | Quality | Crit |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 9A | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 9B | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 13 | 1 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
| 17 | 1 | 0 | 0 | 0 | 0 | 0 | - | - | 0 |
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

## Tooling y no clasificado

- Commits de tooling: **1**.
- Commits no clasificados: **7**.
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

_Actualizado: 2026-12-17T13:05:29+01:00._
