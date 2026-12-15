# Documentación de uso de Elven-Forge

Esta carpeta explica **cómo se usa** Elven-Forge. No es una segunda especificación: los datos normativos viven en `flows/`, `steps/`, `contracts/`, `skills/` y el schema, y las decisiones de diseño se razonan en los artefactos UP de `openspec/artifacts/elven-forge/`.

## Por dónde empezar

1. [Qué es Elven-Forge](01-what-is-elven-forge.md) — premisa, tesis Unified Process, driver/navigator y qué no es.
2. [Conceptos de uso](02-concepts.md) — glosario corto para leer el resto sin perderse.
3. [Cómo se ejecuta el flujo](03-how-it-runs.md) — el día a día real: gates, rutas de ficheros, recuperación, multi-dominio, subagentes, worktrees y adaptadores.

## Referencia generada

Estos seis ficheros los produce [`scripts/build_docs.py`](../scripts/build_docs.py) a partir de las fuentes normativas. No se editan a mano: se regeneran con `python .agents/scripts/build_docs.py` y se vigilan en CI/local con `python .agents/scripts/build_docs.py --check`.

- [Pasos de inception](flow/steps-inception.md)
- [Pasos de elaboración](flow/steps-elaboration.md)
- [Artefactos y rutas](flow/artifacts.md)
- [Gates, checks y presupuestos](flow/gates.md)
- [Contratos](reference/contracts.md)
- [Catálogo de skills](reference/skills.md)

## Fases

- [Construcción](flow/construction.md) — no implementada en el flujo actual.
- [Transición](flow/transition.md) — no implementada en el flujo actual.

## Rutas de lectura

- **Primera vez:** `01-what-is-elven-forge.md` → `02-concepts.md` → `03-how-it-runs.md`.
- **Consultar un paso o un gate:** `flow/steps-inception.md` / `flow/steps-elaboration.md` → `flow/gates.md`.
- **Localizar un artefacto o un contrato:** `flow/artifacts.md` → `reference/contracts.md`.
- **Entender por qué está diseñado así:** artefactos UP en [`openspec/artifacts/elven-forge/`](../openspec/artifacts/elven-forge/).

## Fuentes normativas

- [`../README.md`](../README.md) — presentación y puesta en marcha del sistema.
- [`../agent.md`](../agent.md) — reglas globales y contrato del orquestador.
- [`../flows/`](../flows/) — manifiestos de máquina (`*.checks.json`), mapas legibles (`*.flow.yaml`), gates, checks y presupuestos.
- [`../steps/`](../steps/) — contratos de paso.
- [`../contracts/`](../contracts/) — contratos transversales y roles.
- [`../skills/`](../skills/) — skills y seed de OpenSpec.
- [`../skills/storage/openspec/schemas/default/schema.yaml`](../skills/storage/openspec/schemas/default/schema.yaml) — schema por defecto del que salen rutas, plantillas y dependencias.

## Pendiente de publicar en esta iteración

Las recetas (`docs/recipes/*`), `docs/troubleshooting.md` y la arquitectura 4+1 (`docs/architecture/*`) todavía no forman parte de esta entrega.
