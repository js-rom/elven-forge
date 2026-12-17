# Iteration Plan - E8

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | Propuesta E8: General Model centrado en `Proceso` con cross-references, cross-references en cada subdominio, nuevo subdominio `Trazabilidad` y metamodelo de datos de la documentacion (`03 Design/Data Model`) con artefactos `.md` autorreferentes. | js-rom |

## Iteration Context

- **Iteration:** E8
- **Phase:** elaboration
- **Time Box:** 3 dias laborables (2026-12-17 a 2026-12-21), derivado de la estimacion de tareas (23,0 h ≈ 2,9 dias de 8 h)
- **Start Date:** 2026-12-17
- **End Date:** 2026-12-21
- **Iteration Goal:** refactorizar el Domain Model para que el General Model muestre el modulo `Proceso` con cross-references entrantes y salientes hacia el resto de subdominios mediante alias `paquete.nombre`, anadir esas cross-references en cada subdominio, crear el subdominio `Trazabilidad` que modela la cadena idea → requisitos → diseno → pruebas → codigo y modelar el metamodelo de datos de la documentacion (`03 Design/Data Model`) con los artefactos `.md` como instancias, incluido el propio Data Model.

## Team Availability

| Member | Role | Available Hours | Notes |
| :--- | :--- | ---: | :--- |
| Desarrollador | Navigator | 20 | ~2 h/dia de revision y gates (asuncion de E1) |
| Agente | Driver | 20 | misma ventana de sesion que el navegador |
| **Total** |  | **40** | |

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | High | Feature | General Model centrado en el modulo `Proceso` | Pedido del navegador: el General Model debe mostrar `Proceso` con cross-references entrantes y salientes de/a los demas subdominios mediante alias `paquete.nombre` | Diagrama General Model con clases de `Proceso` y referencias externas cualificadas, distinguiendo entrada y salida |
| S2 | High | Feature | Cross-references en cada subdominio | Pedido del navegador: cada subdominio debe mostrar sus referencias entrantes y salientes a otros subdominios | Diagramas de `Proceso`, `Memoria`, `Validacion`, `Extension` y `Trazabilidad` con cross-references externas mediante alias `paquete.nombre` |
| S3 | High | Feature | Nuevo subdominio `Trazabilidad` | Pedido del navegador: trazabilidad de todos los artefactos desde la idea del problema hasta requisitos, diseno, pruebas y codigo | Subdominio `Trazabilidad` con conceptos, asociaciones e invariantes que enlazan Domain Model, invariantes, rules, tareas del Iteration Plan, contratos, casos de uso, escenarios, pruebas y codigo |
| S4 | High | Feature | Metamodelo de datos de la documentacion (`03 Design/Data Model`) y artefactos `.md` | Aclaracion del navegador: `Data Model` es el metamodelo de la capa de datos de la propia documentacion de Elven-Forge, incluyendo al propio Data Model; los `.md` son artefactos/instancias de esa capa | Metamodelo documental modelado con distincion nivel metamodelo/nivel instancia, autorreferencia del Data Model y todos los `.md` como artefactos trazables |

La iteracion es de **refactor/soporte documental**: no anade casos de uso, no modifica codigo de produccion y no altera la cobertura `18/18 UCs full`.

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E8 no produce codigo ejecutable; la verificacion se realiza con `validate_step --step 2`, comprobacion PlantUML y revision de diagramas.

## Code Quality

| Field | Value |
| :--- | :--- |
| Code quality | off |
| Project key | `registro-horario` (solo referencia; sin ejecucion en E8) |
| Sonar host | `http://localhost:9000` |
| Scope | `new` |
| Target coverage | 80 |
| Max duplication | 3 |
| Policy | `blocking` para futuras iteraciones de implementacion |
| Architecture | ArchUnit |
| Dependencies | Trivy |
| Runtime budget | 0 |

E8 no modifica codigo Java ni scripts de calidad; el gate de Code Quality no aplica a esta iteracion documental.

## History Tracking

| Scope ID | Scope Item | UC ID | Delivery Type | Counts for average |
| :--- | :--- | :--- | :--- | :--- |
| S1 | General Model centrado en `Proceso` con cross-references |  | refactor | No |
| S2 | Cross-references en cada subdominio |  | refactor | No |
| S3 | Nuevo subdominio `Trazabilidad` |  | support | No |
| S4 | Metamodelo de datos documental y artefactos `.md` |  | support | No |

Ningun Scope ID computa en la media acumulada; no hay UCs nuevos y la cobertura global no cambia.

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations History` + `Elaboration Iterations Ledger`, cutoff `2026-12-17` |
| Sample iterations | `E1`, `E2`, `E3`, `E4`, `E5`, `E6` (E7 excluida por soporte) |
| Sample UCs | `18` (4+3+3+3+3+2) |
| Effective days per UC | `0.50` E1; `0.67` E2; `0.33` E3; `0.33` E4; `0.33` E5; `0.50` E6; media `0.44` (8/18) |
| Median days per UC | `0.42` (0.4167) |
| Weighted average days per UC | `0.44` (8 dias efectivos / 18 UCs) |
| Range | `0.33-0.67` |
| Applied to | Ningun Scope ID: E8 es refactor/soporte sin UCs computables |
| Adjustment | No se aplica calibracion historica de UCs; la estimacion se obtiene por tareas |
| Calibrated estimate | No aplica como estimacion vinculante; referencia de una iteracion de 1 UC: 0.42 dias (mediana) / 0.44 (ponderada) |
| Reconciliation with task breakdown | 23,0 h de tareas = 2,9 dias de 8 h; el timebox de 3 dias se deriva de las tareas, no de la media de UCs |
| Confidence | High para la muestra historica E1-E6; Medium para la estimacion de E8 por ser refactor de modelado con criterio de legibilidad, meta-nivel y consistencia |

## Selected Work Detail

### S1 - General Model centrado en el modulo `Proceso`

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** refactor - diagrama general del dominio
- **Description:** el General Model se centra en el modulo `Proceso`; las clases de proceso son las protagonistas y las referencias al resto de subdominios aparecen como cross-references externas mediante alias `paquete.nombre` (por ejemplo `Memoria.Domain`, `Memoria.Artifact`, `Validacion.Contract`, `Extension.Adapter`, `Trazabilidad.TraceLink`, `Trazabilidad.DocumentArtifact`). Las referencias distinguen las que entran al modulo `Proceso` de las que salen hacia otros subdominios.
- **Questions Resolved:** el General Model no es un diagrama plano con todos los paquetes completos; el modulo central es `Proceso`; las referencias externas usan alias cualificados `paquete.nombre`.
- **Open Questions:** se conservaran todas las clases del modulo `Proceso` y solo las referencias externas necesarias; el detalle se refine en PASO 2.
- **Expected Result:** General Model con el modulo `Proceso` completo, cross-references entrantes y salientes con alias `paquete.nombre`, sin ciclos PlantUML ni clases duplicadas.

### S2 - Cross-references entrantes y salientes en cada subdominio

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** refactor - fronteras entre subdominios
- **Description:** anadir en cada diagrama de subdominio (`Proceso`, `Memoria`, `Validacion`, `Extension`, `Trazabilidad`) las cross-references necesarias hacia otros subdominios, entrantes y salientes, usando alias `paquete.nombre`. El diagrama sigue mostrando las clases propias del subdominio y referencia las externas solo con alias, sin duplicar su estructura completa.
- **Questions Resolved:** las cross-references se muestran en ambos extremos; el alias `paquete.nombre` identifica univocamente la clase externa; el General Model conserva el foco en `Proceso`.
- **Open Questions:** la lista exacta de aristas por subdominio se refine en PASO 2 preservando las asociaciones existentes y evitando ciclos de definicion.
- **Expected Result:** todos los diagramas de subdominio con clases propias y cross-references externas entrantes/salientes coherentes con el General Model y el resto de subdominios.

### S3 - Nuevo subdominio `Trazabilidad`

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** support - modelo de trazabilidad extremo a extremo
- **Description:** crear el subdominio `Trazabilidad` en el Domain Model con conceptos y asociaciones que representen la trazabilidad de todos los artefactos: idea del problema; requisitos (Vision, Use Case Model, casos de uso, SSDs, Operation Contracts, Supplementary Specification); dominio (Domain Model, invariantes, rules); gestion (Iteration Plan y sus tareas, Requirements Ranking, verificacion); diseno (DSD, UCR, SW Architecture Document, Design Decisions, Process Views, Architecture Delta); metamodelo documental y artefactos `.md` de `03 Design/Data Model`; pruebas (Test Plan, Acceptance Test Plan, escenarios, test code) y codigo de produccion. Debe permitir responder que origen tiene un artefacto y que elementos lo realizan o verifican.
- **Questions Resolved:** el subdominio es conceptual, no una herramienta ni base de datos; las relaciones se expresan con conceptos de dominio y asociaciones; se integra con los demas subdominios mediante cross-references `paquete.nombre`.
- **Open Questions:** concretar en PASO 2 si la cadena se modela con un concepto de enlace generico mas tipos de nodo o con asociaciones explicitas entre familias de artefactos; se buscara claridad y trazabilidad completa sin sobrecargar el diagrama.
- **Expected Result:** diagrama del subdominio `Trazabilidad`, conceptos y asociaciones que cubren la cadena idea → requisitos → diseno → pruebas → codigo; `Domain Semantics` e `Domain Invariants` actualizados con las reglas de trazabilidad y sin romper los conceptos existentes.

### S4 - Metamodelo de datos de la documentacion (`03 Design/Data Model`) y artefactos `.md`

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** support - metamodelo autorreferente de la capa de datos documental
- **Description:** modelar `03 Design/Data Model` como el metamodelo de la capa de datos de la propia documentacion de Elven-Forge: tipos de artefacto documental, disciplina, formato (`.md`, `.plantuml`, etc.), ruta, metadatos, ciclo de vida y relaciones. Los artefactos `.md` de requisitos, gestion, diseno, pruebas y evidencia son instancias de esa capa; `03 Design/Data Model` se incluye a si mismo como artefacto autorreferente. Distinguir explicitamente nivel metamodelo (definiciones: `ArtifactDefinition`, `Schema`, `Discipline`, conceptos del metamodelo) y nivel instancia (`Artifact`/documento `.md`).
- **Questions Resolved:** `Data Model` no es el esquema de base de datos del producto; es el metamodelo de la documentacion; los `.md` son artefactos/instancias trazables; la autorreferencia se resuelve separando nivel metamodelo y nivel instancia.
- **Open Questions:** en `elven-forge`, `03 Design/Data Model` solo contiene `.gitkeep` actualmente; E8 modela el metamodelo y los `.md` como artefactos trazables, sin crear nuevos `.md` en esa carpeta salvo indicacion expresa. La materializacion de un artefacto `.md` nuevo alli queda diferida.
- **Expected Result:** el Domain Model representa el metamodelo documental y sus instancias `.md`, con `03 Design/Data Model` como artefacto autorreferente trazado a la cadena idea → requisitos → diseno → pruebas → codigo; `Domain Semantics` e `Domain Invariants` recogen las reglas del metamodelo y la trazabilidad de `.md`.

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | Plan E8, revision de ranking y apertura del registro E8 en ledger | S1-S4 | 1.0 | 1.0 | Driver | Sin cambios de prioridades |
| T2 | Domain Model | General Model centrado en `Proceso` con cross-references entrantes/salientes y alias `paquete.nombre` | S1 | 4.0 | 5.0 | Driver | Mantener clases de `Proceso` y referencias externas legibles |
| T3 | Domain Model | Cross-references entrantes/salientes en diagramas de `Proceso`, `Memoria`, `Validacion`, `Extension` | S2 | 4.0 | 9.0 | Driver | Sin duplicar clases externas |
| T4 | Domain Model | Nuevo subdominio `Trazabilidad`: conceptos, asociaciones y cadena completa idea→requisitos→diseno→pruebas→codigo | S3 | 4.0 | 13.0 | Driver | Incluye Domain Model, invariantes, rules, tareas del Iteration Plan, contratos, casos de uso, escenarios, pruebas y codigo |
| T5 | Domain Model | Metamodelo de datos documental `03 Design/Data Model`, artefactos `.md` y autorreferencia | S4 | 4.0 | 17.0 | Driver | Separar nivel metamodelo / instancia y relacionar con `Memoria` |
| T6 | Domain Semantics/Invariants | Delta de semantica e invariantes de trazabilidad y del metamodelo documental; actualizacion de matriz de trazabilidad | S3-S4 | 3.0 | 20.0 | Driver | Sin renumerar ids existentes |
| T7 | Verification | Validacion `validate_step --step 2`, PlantUML, revision de enlaces y consistencia del Domain Model | S1-S4 | 2.0 | 22.0 | Navigator / Driver | 0 errores PlantUML y headings/links OK |
| T8 | Closure | Cycle close 17, history/flow audit 18 y snapshot de cobertura | S1-S4 | 1.0 | 23.0 | Driver | E8 no computa media |

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 23,0
- **Planned Buffer:** 10
- **Remaining Capacity:** 7
- **Time Box:** 3 dias laborables (2026-12-17 a 2026-12-21), derivado de 23,0 h ≈ 2,9 dias de 8 h.
- **Scope Cut Line:** si la estimacion crece, se simplifica primero el detalle de cross-references secundarias en subdominios (T3) manteniendo S1, S3 y S4 completos; no se recorta el subdominio `Trazabilidad` ni el metamodelo documental autorreferente.

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: Alias `paquete.nombre` y referencias externas pueden generar errores de sintaxis o ciclos en PlantUML | Risk | Diagramas invalidos o ilegibles | Validacion PlantUML `-checkonly` y revision de alias unicos por diagrama |
| R2: Duplicar clases externas en lugar de referenciarlas con alias | Risk | Domain Model inflado y contradictorio | En cada subdominio solo se declaran clases propias; las externas se referencian con alias cualificado |
| R3: El subdominio `Trazabilidad` puede crecer demasiado o mezclar estructura con semantica | Risk | Diagrama inmanejable o con reglas dentro del modelo | Separar conceptos/estructura en Domain Model y reglas en Domain Semantics/Invariants; revisar en T4/T6 |
| R4: La trazabilidad solicitada abarca muchos tipos de artefacto | Risk | Cobertura incompleta de la cadena idea→codigo | Lista de comprobacion explicita: idea, requisitos, casos de uso, escenarios, contratos, dominio/invariantes/rules, tareas del plan, diseno, Data Model `.md`, pruebas y codigo |
| R5: Confundir el Data Model del producto con el metamodelo de la documentacion | Risk | Modelo erroneo como esquema de base de datos | Nombrar y describir `03 Design/Data Model` como metamodelo de la documentacion; no modelar tablas/columnas del producto |
| R6: Autorreferencia del Data Model | Risk | Ambiguedad o recursion infinita en el modelo | Separar nivel metamodelo (`ArtifactDefinition`/`Schema`/`Discipline`) y nivel instancia (`Artifact`/documento `.md`); enlace de autorreferencia explicito en un unico nivel |
| R7: La iteracion E8 no tiene UCs ni codigo | Risk | Confusion con cobertura o media historica | Marcar S1/S2 `refactor` y S3/S4 `support`, `counts_for_average: false`; cobertura sigue 18/18 |
| R8: Cambios ajenos preexistentes en `.agents/docs` y host | Risk | Mezclar cambios o arbol sucio | No tocar ficheros ajenos; registrar estado en journal |
| R9: Timebox derivado de estimacion de tareas | Risk | Cambios de estimacion tras el PASO 1 | Replanificar antes de cerrar el plan si cambia el desglose |

## Iteration Exit Criteria

- **S1:** General Model con el modulo `Proceso` como diagrama central, clases de proceso preservadas y cross-references entrantes/salientes usando alias `paquete.nombre`.
- **S2:** cada subdominio (`Proceso`, `Memoria`, `Validacion`, `Extension`, `Trazabilidad`) muestra sus cross-references entrantes/salientes con alias `paquete.nombre`, sin duplicar clases externas.
- **S3:** nuevo subdominio `Trazabilidad` persistido en Domain Model con conceptos y asociaciones que cubren idea → requisitos → diseno → pruebas → codigo; Domain Semantics/Invariants actualizados con reglas de trazabilidad.
- **S4:** metamodelo de datos de la documentacion (`03 Design/Data Model`) representado con nivel metamodelo/instancia diferenciado, artefactos `.md` como instancias trazables y Data Model autorreferente; sin esquema de base de datos del producto.
- **Validacion:** `validate_step --step 2` OK, PlantUML `-checkonly` OK en todos los bloques del Domain Model, enlaces y headings correctos.
- **Cierre:** pasos 17 y 18 cerrados con ledger/history/flow audit; cobertura global 18/18 UCs full sin cambios; E8 marcada `include_in_average: false`; fase elaboration sigue `in_progress` a la espera de decision explicita en paso 19.

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | Nuevos casos de uso o cambios de cobertura | Todos los UCs estan cubiertos; E8 es refactor/soporte documental |
| D2 | Implementacion de herramientas de trazabilidad, scripts o validadores nuevos | El alcance es el modelo conceptual del Domain Model, no tooling ejecutable |
| D3 | Crear nuevos ficheros `.md` en `03 Design/Data Model` | La carpeta solo tiene `.gitkeep` en elven-forge; E8 modela el metamodelo y los `.md` existentes como artefactos trazables |
| D4 | Ejecucion de pasos 3, 4, 7, 8, 9A, 9B, 10, 11, 12, 13, 14A-14D, 15 y 16 | Tailoring de iteracion documental sin nuevos UCs, interfaces, arquitectura ni codigo; se validara con `validate_step` y PlantUML |
| D5 | Modificaciones de codigo Java, frontend, base de datos o configuracion Sonar | E8 solo modifica modelado y artefactos de dominio/semantica/invariantes |
| D6 | Refinar la deuda EP-001..EP-013 | Sigue abierta para iteraciones posteriores |

## Notes

- Iteracion de refactor/soporte sin UCs nuevos; la cobertura global permanece en 18/18 UCs full y no computa en la media historica.
- Alcance confirmado por el navegador: S1 General Model centrado en `Proceso` con cross-references via alias `paquete.nombre`; S2 cross-references entrantes/salientes en cada subdominio; S3 nuevo subdominio `Trazabilidad` de todos los artefactos desde la idea del problema hasta codigo; S4 `03 Design/Data Model` como metamodelo de la capa de datos de la documentacion, incluyendo al propio Data Model y los artefactos `.md` como instancias.
- `start_ref` de E8 es el commit de transicion `3fcc248ed1e4ae2f1df0ba070f0975b65aa69e45`.
- Calibracion E1-E6: 6 iteraciones, 18 UCs, 8 dias efectivos, mediana 0.4167, ponderada 0.4444, rango 0.33-0.67; no aplicada a refactor/soporte; timebox derivado de 23,0 h de tareas.
- Tailoring: pasos 3, 4, 7, 8, 9A, 9B, 10, 11, 12, 13, 14A-14D, 15 y 16 fuera de ejecucion; `pending_steps` queda en `[2, 17, 18, 19]`.
- No se tocan cambios ajenos preexistentes del submodulo ni del host.
