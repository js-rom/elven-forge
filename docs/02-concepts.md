# Conceptos de uso

Glosario corto de los términos que aparecen al usar Elven-Forge. No es el glosario de dominio del proyecto: ese se define y mantiene en el Paso 0 (elaboración o construcción), en [`steps/shared/00-glossary.md`](../steps/shared/00-glossary.md), y no se duplica aquí.

| Término | Significado en una línea |
|---|---|
| **Dominio** | Unidad de trabajo registrada en el router; tiene su propio `config.yaml`, `state.yaml`, `journal/` y artefactos. |
| **Router de dominios** | `openspec/config.yaml`: solo lista los dominios registrados y su `config_path`; no guarda reglas ni estado. |
| **Config de dominio** | `config.yaml` del dominio; declara el `schema` activo, el `artifacts_root`, reglas de idioma/negocio y comandos de test. |
| **Schema activo** | `schema.yaml` que define disciplinas, artefactos, rutas (`path`), plantillas (`template`) y dependencias (`requires`). |
| **Artefacto** | Documento o diagrama UP que se persiste por `id` en la ruta resuelta desde el schema. |
| **Disciplina** | Área de actividad UP que agrupa artefactos (Business Modeling, Requirements, Design, Test, etc.). |
| **Paso (`step`)** | Unidad numerada del flujo con contrato, entradas, salidas, rúbrica, evidencia y gate. |
| **Contrato de paso** | Fichero `steps/{fase}/*.md` que el orquestador carga solo para el paso actual; es la norma de ese paso. |
| **Gate / token** | Aprobación explícita con forma canónica `OK <STEP>[.<SUBGATE>]`; sin token válido el flujo no avanza. |
| **Subgate** | Aprobación intermedia dentro de un paso (por ejemplo `OK 5.VISUAL` o `OK 14B.IMPL`) antes del gate final del paso. |
| **Driver / Navigator** | El agente propone y redacta (driver); la persona revisa, corrige y aprueba (navigator). |
| **Staging** | Área `.atl/staging/{dominio}/{iteración}/{paso}/` donde el worker deja borradores antes de la aprobación. |
| **Master-only** | Política de persistencia: un fichero por artefacto en su ruta maestra, sin carpetas de iteración ni merges de deltas. |
| **Iteración / ciclo** | Ciclo timeboxed de elaboración (`E1..En`) o construcción (`C1..Cn`); cerrar un ciclo no cierra la fase. |
| **Deployment Backlog** | Cola maestra de tareas `D-xx` de preparación de despliegue/entorno; cada iteración de construcción ejecuta una (`D1`) con evidencia ejecutada. |
| **Memoria en tres niveles** | `state.yaml` (posición), `journal/{iteración}/` (evidencia append-only) y `artifact-index.json` (inventario derivado). |

Para la versión generada y siempre actualizada de gates, contratos y skills, consulta [`flow/gates.md`](flow/gates.md), [`reference/contracts.md`](reference/contracts.md) y [`reference/skills.md`](reference/skills.md). El comportamiento operativo está en [`03-how-it-runs.md`](03-how-it-runs.md).
