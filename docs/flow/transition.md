# Transición

**No implementado.**

El flujo actual implementa `inception`, `elaboration` y `construction`; así lo declara el [`README.md`](../README.md) del sistema. No existe `flows/transition.flow.yaml`, ni `flows/transition.checks.json`, ni contratos de paso bajo `steps/transition/`. Construction deja el relevo preparado en [`contracts/handoff-construction-transition.md`](../../contracts/handoff-construction-transition.md).

## Qué tendría que existir

Para que transición fuera una fase real del flujo, haría falta como mínimo:

- Un mapa legible `flows/transition.flow.yaml` y su manifiesto de máquina `flows/transition.checks.json` con orden de pasos, artefactos producidos, gates, precondiciones y routing.
- Contratos de paso en `steps/transition/*.md` con las seis secciones obligatorias (`Inputs`, `Output contract`, `Preconditions`, `Rubric`, `Evidence required`, `Anti-patterns`) y títulos H1.
- Una entrada para la fase en [`flows/gates.json`](../../flows/gates.json) con sus tokens canónicos, subgates y alias si los hubiera.
- Reglas de validación por paso en [`flows/step-checks.json`](../../flows/step-checks.json), reutilizando checks compartidos de [`flows/shared.checks.json`](../../flows/shared.checks.json) cuando aplique, y presupuestos en [`flows/budgets.json`](../../flows/budgets.json).
- Artefactos y plantillas en el schema activo para despliegue, migración, formación y estabilización, además de la integración con `validate_step.py`, `gate.py`, `check_parity.py` y este generador de documentación.

Hasta entonces no hay comandos, tokens ni pasos de transición que documentar; este fichero solo registra el hueco.
