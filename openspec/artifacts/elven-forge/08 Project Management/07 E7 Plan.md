# Iteration Plan - E7

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | Primera propuesta para E7: integrar feedback temprano de calidad con SonarQube Community local, SonarQube for IDE en Connected Mode, SonarQube MCP Server oficial y politica estricta de bloqueo, conservando el gate final de 14B/14D. | js-rom |

## Iteration Context

- **Iteration:** E7
- **Phase:** elaboration
- **Time Box:** 3 dias laborables (2026-12-17 a 2026-12-21), derivado de la estimacion de tareas (20,0 h ≈ 2,5 dias de 8 h)
- **Start Date:** 2026-12-17
- **End Date:** 2026-12-21
- **Iteration Goal:** incorporar al metodo y al host la calidad temprana con SonarQube: feedback local al agente mediante SonarQube for IDE + SonarQube MCP Server oficial en cada microciclo de 14B/14C, bloqueo estricto de hallazgos nuevos, y conservacion del analisis de servidor como gate de cierre en 14B y confirmacion read-only en 14D. La cobertura de casos de uso permanece en 18/18 full.

## Team Availability

| Member | Role | Available Hours | Notes |
| :--- | :--- | ---: | :--- |
| Desarrollador | Navigator | 20 | ~2 h/dia de revision y gates (asuncion de E1) |
| Agente | Driver | 20 | misma ventana de sesion que el navegador |
| **Total** |  | **40** | |

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | High | Feature | Flujo de feedback temprano de calidad en 14A-14D | Plan aprobado por el navegador; necesidad transversal de corregir hallazgos durante la implementacion y no esperar a 14D | Contrato `quality.md`, pasos 14A-14D y rubrica actualizados con loop temprano, alcance por lineas cambiadas, politica de bloqueo y fallback. |
| S2 | High | Feature | Puente SonarQube MCP Server + SonarQube for IDE Connected Mode | Opcion A aprobada; permite al agente recibir hallazgos locales estructurados sin leer el panel Problems de VS Code | Servidor MCP oficial en stdio con `analyze_file_list`, binding Connected Mode contra SonarQube Community local, toolsets minimos y verificacion sobre ficheros de test y produccion. |
| S3 | High | Feature | Politica estricta de calidad y pruebas de regresion | Decision aprobada: bloquean todos los hallazgos nuevos de `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` y `CODE_SMELL`, con independencia de severidad | `quality_report.py` aplica la politica estricta; `test_gates.py` cubre bloqueo, allowlist, legacy y regresiones; se conserva el gate de servidor. |
| S4 | Medium | Feature | Configuracion del host y verificacion end-to-end | El alcance aprobado incluye framework y configuracion local del host; el proyecto `registro-horario` ya existe en SonarQube Community | Binding/MCP configurados en local, scanner del host preparado, smoke tests del puente y del gate, token fuera de git y evidencia de cierre. |

La iteracion es de **soporte/tooling**: no anade casos de uso nuevos ni modifica la cobertura 18/18. Los Scope IDs S1-S4 se usaran como claves de trazabilidad en las tareas y en la evidencia de cierre.

## Test Quality

| Field | Value |
| :--- | :--- |
| Mutation testing | off |
| Policy | advisory |
| Runtime budget | 0 |

E7 modifica contratos, scripts Python y configuracion; la verificacion se realiza con `test_gates.py`, `check_parity.py` y smoke tests locales, sin mutacion PIT.

## Code Quality

| Field | Value |
| :--- | :--- |
| Code quality | off |
| Project key | `registro-horario` (proyecto existente en SonarQube local; binding del host) |
| Sonar host | `http://localhost:9000` |
| Scope | `new` |
| Target coverage | 80 |
| Max duplication | 3 |
| Policy | `blocking` para futuras iteraciones de implementacion |
| Architecture | ArchUnit |
| Dependencies | Trivy |
| Runtime budget | 0 |

En E7 el gate de Code Quality queda **off** como gate de la propia iteracion porque no se modifica codigo Java de produccion y la iteracion construye la integracion; la politica estricta se valida con tests y snapshots en `test_gates.py`. El gate quedara listo para activarse con `on` en la siguiente iteracion de implementacion del host. La extension `SonarQube for IDE`, SonarQube Community `26.11.0` y el MCP oficial se verifican mediante smoke tests en S2/S4.

## History Tracking

| Scope ID | Scope Item | UC ID | Delivery Type | Counts for average |
| :--- | :--- | :--- | :--- | :--- |
| S1 | Flujo de feedback temprano de calidad |  | support | No |
| S2 | Puente SonarQube MCP + IDE Connected Mode |  | support | No |
| S3 | Politica estricta de calidad y pruebas |  | support | No |
| S4 | Configuracion del host y verificacion end-to-end |  | support | No |

Ningun Scope ID computa en la media acumulada: E7 no entrega UCs nuevos y la cobertura global permanece en 18/18 full. En el ledger E7 se abrira con `include_in_average: false`.

## Historical Calibration

| Item | Value |
| :--- | :--- |
| Source | `Elaboration Iterations History` + `Elaboration Iterations Ledger`, cutoff `2026-12-17` |
| Sample iterations | `E1`, `E2`, `E3`, `E4`, `E5`, `E6` |
| Sample UCs | `18` (4+3+3+3+3+2) |
| Effective days per UC | `0.50` E1; `0.67` E2; `0.33` E3; `0.33` E4; `0.33` E5; `0.50` E6; media `0.44` (8/18) |
| Median days per UC | `0.42` (0.4167) |
| Weighted average days per UC | `0.44` (8 dias efectivos / 18 UCs) |
| Range | `0.33-0.67` |
| Applied to | Ningun Scope ID: E7 es una iteracion de soporte/tooling no comparable con UCs full/slice |
| Adjustment | No se aplica calibracion historica a trabajo de soporte; la estimacion se obtiene por tareas y se contrasta solo como referencia |
| Calibrated estimate | No aplica como estimacion vinculante; referencia de una iteracion de 1 UC: 0.42 dias (mediana) / 0.44 (ponderada) |
| Reconciliation with task breakdown | 20,0 h de tareas = 2,5 dias de 8 h. No se exige reconciliacion con la media de UCs por ser soporte; se documenta el margen de incertidumbre por dependencias de IDE/MCP/scanner |
| Confidence | High para la muestra historica E1-E6; Medium para la estimacion de E7 por ser una integracion nueva con dependencias externas locales |

## Selected Work Detail

### S1 - Flujo de feedback temprano de calidad en 14A-14D

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** support - calidad temprana dentro del ciclo de elaboracion
- **Description:** actualizar el contrato de calidad, los pasos 14A-14D, la declaracion del paso 1 y la rubrica para incorporar el loop temprano con SonarQube for IDE en Connected Mode y el MCP oficial. En cada microciclo de 14B y en 14C, el agente analizara los ficheros cambiados de test y produccion, filtrara por lineas nuevas o modificadas, clasificara las reglas y bloqueara cualquier hallazgo nuevo de `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` o `CODE_SMELL`, con independencia de la severidad, hasta corregirlo o allowlistarlo con evidencia.
- **Questions Resolved:** la opcion de puente es el MCP oficial con `analyze_file_list`; se mantiene el analisis completo de servidor como gate de cierre de 14B y confirmacion read-only de 14D; las averias de IDE/MCP no se registran como `PASS`; el agente no marca hotspots como safe sin evidencia.
- **Open Questions:** ninguna funcional; el detalle de redaccion final de cada contrato se refina en los pasos correspondientes.
- **Expected Result:** contrato, pasos 14A-14D, paso 1 y rubrica actualizados y coherentes con el flujo 14B/14C/14D, con politica estricta y allowlist documentada.

### S2 - Puente SonarQube MCP Server + SonarQube for IDE Connected Mode

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** support - integracion local del agente con hallazgos de SonarQube
- **Description:** configurar SonarQube for IDE `6.5.0` en Connected Mode contra SonarQube Community local `http://localhost:9000` y conectar el SonarQube MCP Server oficial en modo stdio. El MCP se arrancara con `SONARQUBE_URL`, `SONARQUBE_PROJECT_KEY`, `SONARQUBE_TOKEN` desde entorno local, `SONARQUBE_IDE_PORT`, `SONARQUBE_TOOLSETS=ide,rules` y `SONARQUBE_READ_ONLY=true`. Se usara la herramienta `analyze_file_list` con rutas absolutas de ficheros cambiados; se verificara con ficheros de test y produccion.
- **Questions Resolved:** destino Community local; puente MCP oficial; `analyze_file_list` en stdio es la via soportada; `analyze_code_snippet` esta deprecado y no sera la via principal; se prefiere el JAR oficial con Java 21 en Windows para evitar problemas de conectividad al puerto local de la extension, dejando Docker como alternativa verificada.
- **Open Questions:** valor exacto de `SONARQUBE_IDE_PORT` y forma local de exponerlo a OpenCode; se resolvera durante la configuracion y se documentara como refrescarlo.
- **Expected Result:** agente OpenCode consulta hallazgos locales de SonarQube for IDE mediante `analyze_file_list`; configuracion local sin secretos en git y con toolsets minimos.

### S3 - Politica estricta de calidad y pruebas de regresion

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** support - endurecimiento de la politica de gate
- **Description:** modificar `quality_report.py` y su contrato para que, bajo la politica `blocking`, cualquier hallazgo nuevo no allowlistado de tipo `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` o `CODE_SMELL` bloquee con independencia de su severidad. Mantener el alcance de new code, la exclusion de deuda legacy en lineas no tocadas, el triage y la allowlist con evidencia y responsable. Extender `test_gates.py` con casos para los cuatro tipos, severidades bajas, allowlist, legacy y regresion.
- **Questions Resolved:** todos los nuevos hallazgos de los cuatro tipos bloquean; los code smells tambien; el gate final debe compartir la misma politica para no dejar escapes entre 14B y 14D.
- **Open Questions:** ninguno funcional; se mantiene la compatibilidad con los modos `advisory`/`blocking` existentes.
- **Expected Result:** `quality_report.py` aplica la politica estricta y `test_gates.py` demuestra bloqueo, allowlist, legacy y no regresion.

### S4 - Configuracion del host y verificacion end-to-end

- **Planning Unit:** Feature
- **Parent Use Case:** -
- **Scenario Slice:** support - habilitacion local del proyecto host y smoke verification
- **Description:** configurar en el host la conexion local con el proyecto existente `registro-horario`, el arranque del MCP en OpenCode, el scanner Sonar (Maven/properties) y la ruta de cobertura JaCoCo ya declarada en `registro-horario/pom.xml`. Verificar que `.env.sonar`, `.vscode` y `opencode.json` siguen fuera de git, documentar la configuracion local y ejecutar smoke tests del puente temprano y del gate de servidor.
- **Questions Resolved:** el proyecto Sonar `registro-horario` ya existe; no se crea un proyecto nuevo; la configuracion del host es local por estar ignorada por git y se documenta en la iteracion.
- **Open Questions:** si se desea compartir una plantilla de configuracion versionada o un `.sonarlint/connectedMode.json` sin secretos; se decidira durante S4 sin bloquear la integracion local.
- **Expected Result:** host preparado para usar el puente temprano y el gate completo en la siguiente iteracion de implementacion; evidencia de smoke tests y configuracion segura.

## Work Breakdown and Estimates

| ID | Area | Task | Related Scope Item | Estimate (h) | Running Total (h) | Owner | Notes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| T1 | Planning | Plan E7, revision de ranking y apertura del registro E7 en ledger | S1-S4 | 1.0 | 1.0 | Driver | Ranking sin cambios de prioridades |
| T2 | Domain | Delta de Domain Model/Semantics/Invariants para politica de calidad temprana | S1, S3 | 2.5 | 3.5 | Driver | Sin nuevos UCs |
| T3 | Architecture | Architectural Analysis E7, decisiones/memos, SS y SW Architecture Delta | S1-S4 | 2.0 | 5.5 | Driver | AD de puente MCP, politica estricta y fallback |
| T4 | Contracts | Actualizar `contracts/quality.md` con Early Feedback Mode y politica estricta | S1, S3 | 2.0 | 7.5 | Driver | Loop temprano + gate final |
| T5 | Contracts | Actualizar `14a`-`14d`, `01-iteration-plan` y `rubrics/code-quality.md` | S1 | 2.0 | 9.5 | Driver | Incluye declaracion en paso 1 |
| T6 | Implementation | Adaptar `quality_report.py` a la politica de bloqueo estricta | S3 | 2.0 | 11.5 | Driver | Todos los tipos y severidades |
| T7 | Test | Extender `test_gates.py` para la nueva politica y regresiones | S3 | 2.0 | 13.5 | Driver | Snapshots y allowlist |
| T8 | Tooling | Configurar binding Connected Mode, MCP Server stdio y smoke `analyze_file_list` | S2 | 2.5 | 16.0 | Driver | JAR preferente en Windows; user token local |
| T9 | Tooling | Configurar scanner del host y verificar ruta JaCoCo/token/ignore | S4 | 1.5 | 17.5 | Driver | Proyecto `registro-horario` |
| T10 | Verification | Documentar setup local, ejecutar `test_gates.py`, `check_parity.py` y smoke tests | S1-S4 | 1.5 | 19.0 | Navigator / Driver | Evidencia de comandos |
| T11 | Closure | Cycle close 17 y cierre de ledger/history/flow audit 18 | S1-S4 | 1.0 | 20.0 | Driver | E7 no computa media |

## Capacity Check

- **Total Available Hours:** 40
- **Total Estimated Hours:** 20,0
- **Planned Buffer:** 10
- **Remaining Capacity:** 10
- **Time Box:** 3 dias laborables (2026-12-17 a 2026-12-21), derivado de 20,0 h ≈ 2,5 dias de 8 h.
- **Scope Cut Line:** si la estimacion crece, se recorta primero la documentacion ampliada de setup (T10) y se simplifica la configuracion Docker alternativa; no se recortan la politica estricta (S3), el puente MCP (S2) ni el gate final de 14B/14D.

## Risks and Dependencies

| Item | Type | Impact | Mitigation / Follow-up |
| :--- | :--- | :--- | :--- |
| R1: El puerto `SONARQUBE_IDE_PORT` cambia o VS Code no esta abierto | Risk | El agente no puede invocar `analyze_file_list` | Documentar refresco del puerto, detectar disponibilidad, registrar `SKIPPED`/warning y mantener el gate de servidor obligatorio |
| R2: Conectividad Docker -> localhost de la extension en Windows | Risk | El bridge MCP no conecta con SonarQube for IDE | Preferir JAR oficial con Java 21; si se usa Docker, verificar red y documentar la alternativa |
| R3: Token de proyecto/global en lugar de User Token | Risk | Connected Mode/MCP fallan o permisos incorrectos | Crear/verificar User Token en Sonar; guardarlo solo en `.env.sonar` ignorado; no imprimir ni versionar |
| R4: Dependencia de version de MCP/IDE/Community | Risk | Herramientas ausentes o comportamiento distinto | Fijar version del MCP y verificar Community `26.11.0` + IDE `6.5.0`; no usar `analyze_code_snippet` deprecado |
| R5: La politica estricta bloquea tambien smells y severidades bajas | Risk | Mas ciclos de correccion o allowlists | Mantener allowlist solo con evidencia y responsable; no debilitar reglas para pasar el gate |
| R6: `.vscode`, `opencode.json` y `.env.sonar` estan ignorados | Risk | La configuracion no es reproducible desde git | Documentar setup local y plantilla sin secretos; opcionalmente compartir binding sin token si procede |
| R7: Iteracion de soporte sin UCs | Risk | Distorsion de la media historica | Marcar E7 con `include_in_average: false`; la cobertura permanece 18/18; calibrar solo por tareas |
| R8: Cambios locales ajenos en el host | Risk | Mezclar trabajo no relacionado | No tocar ficheros ya modificados del host; limitar los cambios a la configuracion acordada |

## Iteration Exit Criteria

- **S1:** `contracts/quality.md`, pasos 14A-14D, paso 1 y rubrica actualizados con feedback temprano, alcance por lineas cambiadas, politica estricta, allowlist y fallback; gate final 14B/14D preservado.
- **S2:** SonarQube MCP Server oficial en stdio y SonarQube for IDE en Connected Mode operativos en local; smoke test de `analyze_file_list` sobre ficheros de test y produccion; toolsets `ide,rules` y `SONARQUBE_READ_ONLY=true`.
- **S3:** `quality_report.py` bloquea todos los hallazgos nuevos de `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` y `CODE_SMELL` con independencia de severidad; allowlist tipica y legacy en lineas no tocadas no bloquean; `test_gates.py` en verde.
- **S4:** configuracion local del host y del proyecto `registro-horario` verificada; scanner y ruta JaCoCo preparados; `.env.sonar`, `.vscode` y `opencode.json` siguen fuera de git; evidencia de smoke tests y comandos.
- **Cierre:** pasos 17 y 18 cerrados con ledger/history/flow audit; cobertura global 18/18 full; E7 marcada `include_in_average: false`; fase elaboration sigue `in_progress` sujeta a decision explicita posterior.

## Deferred or Out-of-Scope Items

| Scope ID | Item | Reason |
| :--- | :--- | :--- |
| D1 | Activar Code Quality `on` como gate real de una iteracion de implementacion del host | E7 construye y verifica la integracion; no modifica codigo Java de produccion |
| D2 | SonarQube Cloud/SonarCloud y SonarQube CLI/Vortex | Decision aprobada: Community local; Vortex requiere plan comercial y no es necesario para el objetivo |
| D3 | Plugin/hook automatico de OpenCode tras cada edicion | Se empieza con invocacion gobernada por contrato en 14B/14C; se evaluara si las metricas muestran omisiones |
| D4 | Nuevos UCs o cambios de cobertura | Todos los UCs del Use Case Model estan cubiertos; E7 es soporte/tooling |
| D5 | Pasos 5, 6, 11, 12, 14A-14D como ejecucion de dominio, 15 y 16 | Tailoring heredado para Elven-Forge; los cambios en contratos de 14A-14D son documentacion de soporte y se validan con `test_gates.py` |
| D6 | Automatizacion de instalacion/publicacion y demas deuda EP-001..EP-012 | Sigue abierta en el backlog del framework; fuera de este alcance |

## Notes

- Iteracion de soporte/tooling sin UCs nuevos; la cobertura global se mantiene en 18/18 full y no computa en la media historica.
- Decisiones confirmadas por el navegador: SonarQube Community local; Opcion A para el puente (`SonarQube MCP Server` oficial + `SonarQube for IDE` Connected Mode con `analyze_file_list`); bloqueo de todos los hallazgos nuevos de `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` y `CODE_SMELL` con independencia de severidad; framework `.agents` y configuracion local del host.
- El gate de cierre de 14B y la confirmacion read-only de 14D se conservan; el feedback temprano no los sustituye.
- La configuracion local del host permanece fuera de git por `.gitignore`; el token se mantiene en `.env.sonar` y nunca se imprime ni se versiona.
- La calibracion historica E1-E6 se incluye como referencia, pero no se aplica una media de UCs a una iteracion de soporte; el timebox se deriva de las 20,0 h de tareas.
- El paso 1 de E7 no reabre ni modifica los artefactos de requisitos/diseno ya persistidos de E1-E6 salvo los deltas que se aprueben en los pasos correspondientes.
