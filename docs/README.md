# Elven-Forge

Elven-Forge es un sistema de agentes construido sobre **Unified Process (UP)** para desarrollo iterativo, incremental y guiado por especificaciones. Los agentes trabajan en modo **pair programming** (driver/navigator) y persisten los artefactos en `openspec/artifacts/` como única fuente de verdad.

Este README es la presentación y puesta en marcha del sistema. El resto de esta carpeta explica **cómo se usa**. No es una segunda especificación: los datos normativos viven en `flows/`, `steps/`, `contracts/`, `skills/` y el schema, y las decisiones de diseño se razonan en los artefactos UP de `openspec/artifacts/elven-forge/`. Las tablas de referencia bajo `docs/flow/` y `docs/reference/` las genera [`scripts/build_docs.py`](../scripts/build_docs.py); vigílalas con `python .agents/scripts/build_docs.py --check`.

## Primeros pasos

### 1. Requisitos previos

- Un proyecto con un stack detectable (Spring Boot + Vaadin, Node.js, Python, etc.).
- El sistema de agentes vive en `.agents/`. No requiere instalación externa.

### 2. Inicializar el proyecto

Ejecuta el comando de inicialización desde la raíz del proyecto:

```
/up-init
```

Lanza el skill `init`, que en orden:

1. **Detecta el stack** (lenguaje, frameworks, testing, CI).
2. **Copia el seed de OpenSpec** de `.agents/skills/storage/openspec/` a `openspec/`, creando el schema, las plantillas y la estructura de instrucciones.
3. **Construye el registro de skills** en `.atl/skill-registry.md`, escaneando las skills disponibles y las convenciones del proyecto.
4. **Devuelve un resumen** con el stack detectado y el siguiente paso recomendado.

Si `openspec/` ya existe, el seed no se sobrescribe.

### 3. Lanzar la primera fase

Con el proyecto inicializado, lanza la fase de inception:

```
/up-inception <idea a desarrollar>
```

Arranca el flujo UP completo en modo pair programming. A partir de aquí, el agente (driver) te guía paso a paso mientras tú (navigator) validas cada decisión.

## Documentación de uso

### Por dónde empezar

1. [Qué es Elven-Forge](01-what-is-elven-forge.md) — premisa, tesis Unified Process, driver/navigator y qué no es.
2. [Conceptos de uso](02-concepts.md) — glosario corto para leer el resto sin perderse.
3. [Cómo se ejecuta el flujo](03-how-it-runs.md) — el día a día real: gates, rutas de ficheros, recuperación, multi-dominio, subagentes, worktrees y adaptadores.

### Referencia generada

Estos seis ficheros los produce [`scripts/build_docs.py`](../scripts/build_docs.py) a partir de las fuentes normativas. No se editan a mano: se regeneran con `python .agents/scripts/build_docs.py` y se vigilan en CI/local con `python .agents/scripts/build_docs.py --check`.

- [Pasos de inception](flow/steps-inception.md)
- [Pasos de elaboración](flow/steps-elaboration.md)
- [Pasos de construcción](flow/steps-construction.md)
- [Artefactos y rutas](flow/artifacts.md)
- [Gates, checks y presupuestos](flow/gates.md)
- [Contratos](reference/contracts.md)
- [Catálogo de skills](reference/skills.md)

### Fases

- [Construcción](flow/construction.md) — implementada en el flujo actual.
- [Transición](flow/transition.md) — no implementada en el flujo actual.

### Rutas de lectura

- **Primera vez:** `01-what-is-elven-forge.md` → `02-concepts.md` → `03-how-it-runs.md`.
- **Consultar un paso o un gate:** `flow/steps-inception.md` / `flow/steps-elaboration.md` → `flow/gates.md`.
- **Localizar un artefacto o un contrato:** `flow/artifacts.md` → `reference/contracts.md`.
- **Entender por qué está diseñado así:** artefactos UP en [`openspec/artifacts/elven-forge/`](../openspec/artifacts/elven-forge/).

### Fuentes normativas

- [`../agent.md`](../agent.md) — reglas globales y contrato del orquestador.
- [`../flows/`](../flows/) — manifiestos de máquina (`*.checks.json`), mapas legibles (`*.flow.yaml`), gates, checks y presupuestos.
- [`../steps/`](../steps/) — contratos de paso.
- [`../contracts/`](../contracts/) — contratos transversales y roles.
- [`../skills/`](../skills/) — skills y seed de OpenSpec.
- [`../skills/storage/openspec/schemas/default/schema.yaml`](../skills/storage/openspec/schemas/default/schema.yaml) — schema por defecto del que salen rutas, plantillas y dependencias.

### Pendiente de publicar en esta iteración

Las recetas (`docs/recipes/*`), `docs/troubleshooting.md` y la arquitectura 4+1 (`docs/architecture/*`) todavía no forman parte de esta entrega.

## El flujo completo

### Fases del Unified Process

El sistema sigue las cuatro fases UP en orden:

```
inception → elaboration → construction → transition
```

| Fase | Propósito | Duración típica |
|---|---|---|
| **Inception** | Establecer visión común, alcance y viabilidad. ~10% de los casos de uso en detalle. | 1 iteración |
| **Elaboración** | Construir la arquitectura núcleo, definir la mayoría de requisitos y reducir riesgos. Se programa desde el primer día. | Múltiples iteraciones (E1..En) |
| **Construcción** | Implementar el resto del sistema sobre la arquitectura estabilizada. | Múltiples iteraciones |
| **Transición** | Entrega, migración, formación y estabilización. | 1-2 iteraciones |

El sistema implementa hoy **inception**, **elaboración** y **construcción** completas; transición queda pendiente.

### Dentro de cada fase: pasos con gates de aprobación

Cada fase se divide en pasos numerados. El agente no avanza sin aprobación explícita:

```
Driver (agente)   →  propone un paso
Navigator (tú)    →  revisas, preguntas, corriges
Navigator (tú)    →  OK PASO N
Driver (agente)   →  persiste artefactos y pasa al siguiente paso
```

Pasos actuales de la fase de elaboración:

```
Step 0  — Glossary (on demand)
Step 1  — Iteration Plan
Step 2  — Domain Model
Step 3  — System Sequence Diagrams
Step 4  — Operation Contracts
Step 5  — UI Design
Step 6  — Reports Design (TBD)
Step 7  — Architectural Analysis
Step 8  — Logical View (packages)
Step 9A — Domain-to-Design Transition
Step 9B — Scenario Design (sequence + class)
Step 10 — Use Case Realization
Step 11 — Reviewer pass (Logical View)
Step 12 — Data Model + JPA Mapping
Step 13 — SW Architecture Document
Step 14A — Acceptance tests (ATDD)
Step 14B — TDD (code + tests)
Step 14C — Acceptance execution (GREEN)
Step 14D — Iteration Verification
Step 15 — Refine Requirements Ranking
Step 16 — Use Case fully dressed (10%)
Step 17 — Cycle close
Step 18 — Elaboration history + flow audit
Step 19 — Phase close
```

Pasos actuales de la fase de construcción (iteraciones `C1..Cn`):

```
Step 0  — Glossary (on demand)
Step 1  — Construction Iteration Plan (1 caso de uso + 1 tarea de despliegue/entorno)
Step 2  — Domain Model (delta)
Step 3  — System Sequence Diagrams
Step 4  — Operation Contracts
Step 5  — UI Design
Step 6  — Reports Design (TBD)
Step 7  — Architectural Analysis (delta)
Step 8  — Logical View (packages delta)
Step 9A — Domain-to-Design Transition
Step 9B — Scenario Design (sequence + class)
Step 10 — Use Case Realization
Step 11 — Reviewer pass (Logical View)
Step 12 — Data Model + JPA Mapping (delta)
Step 13 — SW Architecture Document (delta)
Step 14A — Acceptance tests (ATDD)
Step 14B — TDD (code + tests)
Step 14C — Acceptance execution (GREEN)
Step 14D — Deployment & Environment Increment
Step 15 — Iteration Verification (incluye Deployability)
Step 16 — Refine Requirements Ranking
Step 17 — Cycle close
Step 18 — Construction history + flow audit
Step 19 — Phase close & handoff to transition
```

Cada paso consume artefactos de los pasos anteriores y produce los suyos, siempre con trazabilidad entre ellos.

### Artefactos y disciplinas

Los artefactos se organizan por disciplinas UP bajo `openspec/artifacts/{domain}/`:

```
01 Business Modeling/     ← Domain Model
02 Requirements/          ← Vision, Use Cases, SSDs, Op. Contracts, Supplementary Spec, Glossary
03 Design/                ← Logical View, Data Model, UI, SW Architecture Document
04 Implementation/        ← Source code (tracked by git, not by artifacts)
05 Test/                  ← Test Plan, automated tests
06 Deployment/            ← Deployment configuration
07 Configuration & Change Management/
08 Project Management/    ← Iteration Plan, Requirements Ranking
09 Environment/           ← Tools, standards
```

El estado de cada artefacto vive en el fichero de estado del dominio `openspec/artifacts/{domain}/state.yaml` (in progress, approved, persisted).

### Configuración y estado por dominio

El sistema soporta varios dominios en el mismo repositorio. No hay configuración ni estado globales:

- `openspec/config.yaml` es solo un **router de dominios**: lista los dominios registrados. No guarda defaults, reglas ni estado.
- El `config_path` de la entrada del router es la dirección del dominio, por lo que un dominio puede vivir fuera de `openspec/` (por ejemplo, dentro del submódulo `.agents`). Una entrada sin `config_path` implica la ruta convencional `openspec/artifacts/{domain}/`.
- Varios dominios pueden estar activos a la vez. Fija el de la sesión con `python .agents/scripts/session_domain.py set <domain>`; el pin vive en `.atl/` asociado a la sesión, así que sesiones paralelas conservan su dominio.
- Cada dominio tiene su configuración en `openspec/artifacts/{domain}/config.yaml` (schema, modo de persistencia, contexto, idioma, reglas de fase, comandos TDD).
- Cada dominio tiene su estado en `openspec/artifacts/{domain}/state.yaml` (fase, iteración, posición de paso, ciclo de vida de artefactos).
- Recuperación: lee el router y después el estado de cada dominio; retoma el dominio con `status: in_progress`.

### Modo de persistencia: master-only

No se crean carpetas por iteración ni deltas. Todos los artefactos se persisten directamente en su ruta maestra bajo `openspec/artifacts/{domain}/`. Cuando un artefacto se refina en una iteración posterior se edita el mismo fichero. El historial de cambios queda en la Revision History del propio artefacto.

### Uso diario

**Empezar un proyecto nuevo:**

```
/up-init
/up-inception <tema>
```

**Continuar una elaboración en curso:**

El sistema detecta el estado leyendo los estados de los dominios listados en el router `openspec/config.yaml` (dominio activo = `status: in_progress`). Retoma la conversación con el agente; la progresión de pasos muestra exactamente dónde lo dejaste.

**Durante un paso:**

- El agente propone un borrador. Revísalo, pregunta, pide cambios.
- Cuando estés conforme: `OK PASO N`.
- El agente persiste los artefactos y muestra el siguiente paso.

**Reglas de escritura:**

- Durante los pasos de análisis y diseño, el agente **no escribe ficheros** hasta recibir la aprobación; los borradores viven en `.atl/staging/`.
- La excepción son los pasos 14A-14D (TDD), donde tests y código se escriben tras los subgates correspondientes (`OK 14A`, `OK 14B.IMPL`, etc.).
- Los pasos automáticos de cierre de fase son la otra excepción explícita.

### Skills disponibles

Cada disciplina de diseño tiene su skill, que el orquestador carga bajo demanda. El catálogo completo y siempre actualizado, con descripción, familia y fuente, está en [`reference/skills.md`](reference/skills.md).

| Familia | Skills |
|---|---|
| **Flujo** | `up-inception`, `up-elaboration`, `up-construction`, `init`, `storage`, `skill-registry`, `up-commit` |
| **Diseño** | `architectural-analysis`, `architectural-design`, `packages-logical-view`, `design-principles`, `sequence-diagram`, `class-diagram`, `data-model`, `jpa-mapping`, `ui-design`, `ui-dsl`, `software-architecture-document`, `vaadin-orchestrator` |
| **Testing** | `tdd`, `test-cases`, `unit-testing`, `mocks`, `java-junit` |
| **Setup** | `java-springboot`, `create-spring-boot-java-project`, `create-spring-boot-vaadin-project`, `set-development-enviroment`, `deployment-readiness` |
| **Métricas** | `elaboration-history`, `flow-audit` |
| **Investigación** | `investigacion-cientifica` |

### Glosario rápido

| Término | Significado |
|---|---|
| **Driver** | El agente: propone, redacta, ejecuta. |
| **Navigator** | La persona: revisa, corrige, aprueba. |
| **OK PASO N** | Token de aprobación para avanzar al siguiente paso. |
| **Artefacto** | Documento o diagrama producido en un paso (Domain Model, SSD, etc.). |
| **Disciplina** | Área de actividad UP (Business Modeling, Requirements, Design, etc.). |
| **Iteración** | Ciclo timeboxed dentro de una fase. En elaboración hay N iteraciones (E1..En). |
| **Ciclo** | Sinónimo de iteración. Cerrar un ciclo NO cierra la fase. |
| **Master-only** | Modo de persistencia sin carpetas de iteración. Un fichero por artefacto. |
| **Router de dominios** | `openspec/config.yaml`: fichero global que solo lista los dominios registrados. |
| **state.yaml** | Fichero por dominio en `openspec/artifacts/{domain}/state.yaml` con el progreso de la fase (paso actual, pasos aprobados, artefactos). |

El glosario de uso ampliado está en [`02-concepts.md`](02-concepts.md).
