# Construcción

**No implementado.**

El flujo actual solo implementa `inception` y `elaboration`; así lo declara el [`README.md`](../../README.md) del sistema. No existe `flows/construction.flow.yaml`, ni `flows/construction.checks.json`, ni contratos de paso bajo `steps/construction/`.

## Qué tendría que existir

Para que construcción fuera una fase real del flujo, haría falta como mínimo:

- Un mapa legible `flows/construction.flow.yaml` y su manifiesto de máquina `flows/construction.checks.json` con orden de pasos, artefactos producidos, gates, precondiciones y routing.
- Contratos de paso en `steps/construction/*.md` con las seis secciones obligatorias (`Inputs`, `Output contract`, `Preconditions`, `Rubric`, `Evidence required`, `Anti-patterns`) y títulos H1.
- Una entrada para la fase en [`flows/gates.json`](../../flows/gates.json) con sus tokens canónicos, subgates y alias si los hubiera.
- Reglas de validación por paso en [`flows/step-checks.json`](../../flows/step-checks.json), reutilizando checks compartidos de [`flows/shared.checks.json`](../../flows/shared.checks.json) cuando aplique, y presupuestos en [`flows/budgets.json`](../../flows/budgets.json).
- Artefactos y plantillas en el schema activo para lo que producción necesite, además de la integración con `validate_step.py`, `gate.py`, `check_parity.py` y este generador de documentación.

Hasta entonces no hay comandos, tokens ni pasos de construcción que documentar; este fichero solo registra el hueco.
