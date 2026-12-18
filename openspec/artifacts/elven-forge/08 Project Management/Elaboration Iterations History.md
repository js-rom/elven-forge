# Historico de Iteraciones de Elaboracion

<!-- BEGIN GENERATED:iteration-history -->

## Metodologia

- **Fuente de verdad:** `Elaboration Iterations Ledger.json`.
- **Dias transcurridos:** dias naturales inclusivos entre inicio y fin reales.
- **Dias efectivos:** fechas unicas con al menos un commit dentro de `start_ref..end_ref`, usando fecha de autor.
- **Rango de commits:** solo commits alcanzables desde `end_ref`; no se usa `git log --all`.
- **Media por UC:** solo iteraciones de confianza alta y UCs `full` o `slice`; se excluyen refactors y soporte.
- **Zona horaria:** Europe/Madrid.

## Iteraciones

| Iteracion | Inicio | Fin | Dias | Dias efectivos | Casos de uso | Estado | Confianza | Computa media? |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| E1 | 2026-12-15 | 2026-12-16 | 2 | 2 | UC11 Persistir los artefactos aprobados (full); UC06 Aprobar un paso del flujo (full); UC10 Validar un artefacto (slice); UC03 Ejecutar una iteración de elaboración (slice) | Cerrada | Alta | Si |
| E2 | 2026-12-16 | 2026-12-17 | 2 | 2 | UC08 Gestionar los dominios del repositorio (full); UC02 Ejecutar la fase de inception (full); UC01 Iniciar un proyecto UP (slice) | Cerrada | Alta | Si |
| E3 | 2026-12-17 | 2026-12-17 | 1 | 1 | UC04 Ejecutar una iteracion de construccion (slice); UC07 Recuperar el contexto de trabajo (full); UC09 Resolver el paso actual (full) | Cerrada | Alta | Si |
| E4 | 2026-12-17 | 2026-12-17 | 1 | 1 | UC12 Extender el flujo (full); UC14 Verificar la paridad del metodo (full); UC15 Instalar y actualizar el framework (slice) | Cerrada | Alta | Si |
| E5 | 2026-12-17 | 2026-12-17 | 1 | 1 | UC05 Ejecutar la transición (slice); UC13 Portar el flujo a otro CLI (full); UC16 Publicar una versión del framework (full) | Cerrada | Alta | Si |
| E6 | 2026-12-17 | 2026-12-17 | 1 | 1 | UC17 Consultar el estado del proceso (full); UC18 Consultar la evidencia de aprobaciones (full); UC10 Validar un artefacto (full); UC03 Ejecutar una iteración de elaboración (full); UC01 Iniciar un proyecto UP (full); UC04 Ejecutar una iteración de construcción (full); UC15 Instalar y actualizar el framework (full); UC05 Ejecutar la transición (full) | Cerrada | Alta | Si |
| E7 | 2026-12-17 | 2026-12-17 | 1 | 1 | Flujo de feedback temprano de calidad (support); Puente SonarQube MCP + IDE Connected Mode (support); Politica estricta de calidad y pruebas (support); Configuracion del host y verificacion end-to-end (support) | Cerrada | Alta | No |
| E8 | 2026-12-17 | 2026-12-18 | 2 | 2 | General Model centrado en Proceso con cross-references (refactor); Cross-references en cada subdominio (refactor); Nuevo subdominio Trazabilidad (support); Metamodelo de datos documental y artefactos .md (support) | Cerrada | Alta | No |
| E9 | 2026-12-18 | 2026-12-18 | 1 | 1 | Fully dressed conversion of 16 brief use cases (refactor); Use Case Model and state/coverage alignment (support); Per-step artifact sweep for all 18 use cases (support) | Cerrada | Alta | No |

## Planificado frente a real

| Iteracion | Fin planificado | Fin real | Desviacion |
| :--- | :--- | :--- | :--- |
| E1 | 2026-12-28 | 2026-12-16 | -12 dias |
| E2 | 2026-12-29 | 2026-12-17 | -12 dias |
| E3 | 2026-12-30 | 2026-12-17 | -13 dias |
| E4 | 2026-12-18 | 2026-12-17 | -1 dias |
| E5 | 2026-12-18 | 2026-12-17 | -1 dias |
| E6 | 2026-12-21 | 2026-12-17 | -4 dias |
| E7 | 2026-12-21 | 2026-12-17 | -4 dias |
| E8 | 2026-12-21 | 2026-12-18 | -3 dias |
| E9 | 2026-12-24 | 2026-12-18 | -6 dias |

## Evidencia git

| Iteracion | start_ref | end_ref | Commits | Dias efectivos | Fechas con commit |
| :--- | :--- | :--- | ---: | ---: | :--- |
| E1 | 7988a282cc8740ededd0d5a4c276fc2350907ac0 | 3d9c34904dadb92afa80d3888d9487b4f45b44f7 | 18 | 2 | 2026-12-15, 2026-12-16 |
| E2 | d14954abf4d703b045f07af602509154c227b8ab | 56a3c9b5409471ff223928208a796847c906d72b | 12 | 2 | 2026-12-16, 2026-12-17 |
| E3 | 5464a4a2e9a5ea0ad654475bf068ed8403a16826 | c636a0ca2057b0d628e07dfaf36409c35b32212e | 11 | 1 | 2026-12-17 |
| E4 | b5e69c90f08c70ac483e1b74c9d44ab40a9ec809 | 598912e0abcdc90dacf165b7fc932d87bcbb0e65 | 11 | 1 | 2026-12-17 |
| E5 | 5e436a5f435ee53bd962eb2018b6ade141588b56 | 47791d4cb16728b4ef7433475e91ea2860417a47 | 11 | 1 | 2026-12-17 |
| E6 | cdb1806ec534f3d924cbd9e3c81c649cd5208efb | 4a3ad1ac3895393911335d23eac39d6226f4c071 | 12 | 1 | 2026-12-17 |
| E7 | 5f82655bd14dc0c8632dde93bfca03bdbf54e35d | 50cd7e3320da0e2b56e9bd4a4595a5b16f9c4e0f | 11 | 1 | 2026-12-17 |
| E8 | 3fcc248ed1e4ae2f1df0ba070f0975b65aa69e45 | 6ef240d279033d6e1deef137a377fad28c9d2e04 | 10 | 2 | 2026-12-17, 2026-12-18 |
| E9 | 68869711881bcdd723a0465b9ea1653757580b8b | 2ca43080c058edf3e727d466490d5e2f59dd027b | 3 | 1 | 2026-12-18 |

## Media de dias efectivos por caso de uso

Solo se incluyen iteraciones cerradas, con alcance de casos de uso identificable, referencias git validas y arbol limpio al cierre.

| Iteracion | Dias efectivos | UCs computados | Dias efectivos / UC |
| :--- | ---: | :--- | ---: |
| E1 | 2 | UC11 Persistir los artefactos aprobados (full); UC06 Aprobar un paso del flujo (full); UC10 Validar un artefacto (slice); UC03 Ejecutar una iteración de elaboración (slice) | 0,5 |
| E2 | 2 | UC08 Gestionar los dominios del repositorio (full); UC02 Ejecutar la fase de inception (full); UC01 Iniciar un proyecto UP (slice) | 0,7 |
| E3 | 1 | UC04 Ejecutar una iteracion de construccion (slice); UC07 Recuperar el contexto de trabajo (full); UC09 Resolver el paso actual (full) | 0,3 |
| E4 | 1 | UC12 Extender el flujo (full); UC14 Verificar la paridad del metodo (full); UC15 Instalar y actualizar el framework (slice) | 0,3 |
| E5 | 1 | UC05 Ejecutar la transición (slice); UC13 Portar el flujo a otro CLI (full); UC16 Publicar una versión del framework (full) | 0,3 |
| E6 | 1 | UC17 Consultar el estado del proceso (full); UC18 Consultar la evidencia de aprobaciones (full); UC10 Validar un artefacto (full); UC03 Ejecutar una iteración de elaboración (full); UC01 Iniciar un proyecto UP (full); UC04 Ejecutar una iteración de construcción (full); UC15 Instalar y actualizar el framework (full); UC05 Ejecutar la transición (full) | 0,5 |
| **Total** | **8** | **18** | **0,4** |

**Media: 0,4 dias efectivos por caso de uso** (`8 / 18`).

## Datos excluidos de la media

| Iteracion | Confianza | Motivo |
| :--- | :--- | :--- |
| E7 | Alta | Iteracion de soporte/tooling sin UCs computables (support, counts_for_average false) |
| E8 | Alta | Iteracion de refactor/soporte sin UCs computables (refactor/support, counts_for_average false) |
| E9 | Alta | Iteracion de refactor/soporte sin UCs computables (refactor/support, counts_for_average false) |

## Notas

- E1 es la primera iteracion del dominio elven-forge; no existe baseline historico previo.
- El rango de E1 (7988a28..3d9c349) incluye commits de documentacion de uso del framework (Plan 2) y un parche del exportador dentro de .agents; no son trabajo de diseno E1 pero cuentan como commits del rango.
- E2 se abre tras la decision de no cerrar la fase (cobertura E1 4/18 = 22.2%); revision del navegador en PASO 1: alcance limitado a UC08, UC02 y UC01 (3 UCs); la calibracion usa E1 como unica muestra (confianza baja).
- E2 cerrada el 2026-12-17: cobertura 7/18 (4 E1 + 3 E2); 11 UCs diferidos a E3+; alcance revisado en PASO 1 de E2.
- E3 se abre tras la decision de no cerrar la fase (cobertura E1+E2 7/18 = 38.9%); alcance confirmado: UC04 (slice), UC07 y UC09 (full); 8 UCs diferidos a E4+. La calibracion usa E1+E2 (2 iteraciones, 7 UCs, confianza baja).
- E3 cerrada el 2026-12-17: 11 commits y 1 dia efectivo (5464a4a..c636a0c); cobertura 10/18 (E1 4 + E2 3 + E3 3); 8 UCs diferidos a E4+ (UC05, UC12, UC13, UC14, UC15, UC16, UC17, UC18).
- Leccion E3 -> E4: el timebox del Iteration Plan debe ser la estimacion de horas de las tareas ya calibradas, no una ventana fija de 2 semanas; E3 planifico 2026-12-17..2026-12-30 pese a una estimacion calibrada de 1.75 dias (15.5 h de tareas) y cerro en 1 dia (-13 dias).
- E4 se abre tras la decision de no cerrar la fase (cobertura E1-E3 10/18 = 55.6%); alcance confirmado: UC12 (full), UC14 (full), UC15 (slice); 5 UCs diferidos a E5+. Calibracion E1+E2+E3 (3 iteraciones, 10 UCs, confianza medium). Timebox E4 derivado de la estimacion de horas de tareas calibradas (15.5 h = 2 dias laborables) segun leccion E3->E4.
- E4 cerrada el 2026-12-17: 11 commits y 1 dia efectivo (b5e69c9..598912e); cobertura 13/18 (E1 4 + E2 3 + E3 3 + E4 3); 5 UCs diferidos a E5+ (UC05, UC13, UC16, UC17, UC18).
- E5 se abre tras la decision de no cerrar la fase (cobertura E1-E4 13/18 = 72.2%); alcance confirmado por el navegador: UC05 (slice), UC13 (full), UC16 (full); 2 UCs diferidos a E6+ (UC17, UC18). Calibracion E1+E2+E3+E4 (4 iteraciones, 13 UCs, 6 dias efectivos, mediana 0.4167, ponderada 0.4615, confianza medium). Timebox E5 derivado de la estimacion de horas de tareas calibradas (15.5 h = 2 dias laborables).
- E5 cerrada el 2026-12-17: 11 commits y 1 dia efectivo (5e436a5..47791d4); cobertura 16/18 (E1 4 + E2 3 + E3 3 + E4 3 + E5 3); 2 UCs diferidos a E6+ (UC17, UC18).
- E6 se abre tras la decision de no cerrar la fase (cobertura E1-E5 16/18 = 88.9%); alcance confirmado por el navegador: UCs pendientes UC17 y UC18 (full) y upgrade a full de los slices existentes UC10, UC03, UC01, UC04, UC15 y UC05 (8 UCs en total; cobertura objetivo 18/18). Calibracion E1+E2+E3+E4+E5 (5 iteraciones, 16 UCs, 7 dias efectivos, mediana 0.3333, ponderada 0.4375, confianza high). Timebox E6 derivado de la estimacion de horas de tareas calibradas (21.0 h = 3 dias laborables). Los upgrades S3-S8 no computan en la media acumulada (counts_for_average false).
- E6 cerrada el 2026-12-17: 12 commits y 1 dia efectivo (cdb1806..4a3ad1a); cobertura 18/18 UCs full (E1 4 + E2 3 + E3 3 + E4 3 + E5 3 + E6 2 nuevos; 6 slices elevados a full sin doble conteo en la media); sin UCs diferidos.
- E7 se abre tras la decision de no cerrar la fase (cobertura E1-E6 18/18 UCs full): iteracion de soporte/tooling para integrar feedback temprano de calidad con SonarQube Community local, SonarQube for IDE Connected Mode, SonarQube MCP Server oficial con analyze_file_list y politica estricta que bloquea todos los hallazgos nuevos de BUG, VULNERABILITY, SECURITY_HOTSPOT y CODE_SMELL; se conserva el gate final de 14B/14D. Alcance framework .agents + configuracion local del host; sin UCs nuevos; E7 no computa en la media (include_in_average false). Calibracion historica E1-E6 (6 iteraciones, 18 UCs, 8 dias efectivos, mediana 0.4167, ponderada 0.4444, confianza high) usada solo como referencia; estimacion por tareas 20.0 h = 3 dias laborables.
- E7 cerrada el 2026-12-17: 11 commits y 1 dia efectivo (5f82655..50cd7e3); iteracion de soporte/tooling (SonarQube MCP/IDE, politica estricta, host config) sin UCs nuevos; cobertura 18/18 full se mantiene y E7 no computa en la media (include_in_average false). Arbol con cambios ajenos preexistentes en README/docs documentado como dirty al cierre.
- E8 se abre tras la decision de no cerrar la fase (cobertura E1-E7 18/18 UCs full): iteracion de refactor/soporte documental con S1 General Model centrado en Proceso y cross-references via alias paquete.nombre, S2 cross-references entrantes/salientes en cada subdominio, S3 nuevo subdominio Trazabilidad (idea/requisitos/diseno/pruebas/codigo) y S4 metamodelo de datos de la documentacion (03 Design/Data Model autorreferente) con artefactos .md como instancias. Sin UCs nuevos; E8 no computa en la media (include_in_average false). Calibracion historica E1-E6 (6 iteraciones, 18 UCs, 8 dias efectivos, mediana 0.4167, ponderada 0.4444, confianza high) usada solo como referencia; estimacion por tareas 23.0 h = 3 dias laborables. Tailoring: pasos 3,4,7,8,9A,9B,10,11,12,13,14A-14D,15,16 fuera de ejecucion.
- E8 cerrada el 2026-12-18: 10 commits y 2 dias efectivos (3fcc248..6ef240d); iteracion de refactor/soporte sin UCs nuevos, cobertura 18/18 full se mantiene y E8 no computa en la media (include_in_average false).
- E9 se abre tras la decision de mantener la fase de Elaboracion abierta (PASO 19 de E8, cobertura 18/18 UCs full; E8 cerrada con 10 commits y 2 dias efectivos, include_in_average false): iteracion de refactor/soporte documental para convertir los 16 briefs a fully dressed, actualizar Use Case Model/estado y barrer por pasos los artefactos de los 18 UCs. Sin UCs nuevos; E9 no computa en la media (include_in_average false). Calibracion historica E1-E6 (6 iteraciones, 18 UCs, 8 dias efectivos, mediana 0.4167, ponderada 0.4444, confianza high) usada solo como referencia; estimacion por tareas 35.0 h = 5 dias laborables (2026-12-18..2026-12-24).
- E9 cerrada el 2026-12-18: refactor/soporte documental con 3 commits y 1 dia efectivo (6886971..2ca4308); 16 breves convertidos a fully dressed con diagrama de estado, Use Case Model con 56 enlaces reales y barrido 18 UCs x pasos 2-18 con deuda DEBT-E9-01..06; cobertura 18/18 full sin cambios; no computa en la media.

<!-- END GENERATED:iteration-history -->

_Actualizado: 2026-12-18._
