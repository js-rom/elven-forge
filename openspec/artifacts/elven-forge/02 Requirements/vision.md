# Vision

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Inception draft | 2026-12-09 | First draft, recovered from the implementation. | js-rom |
| Inception final | 2026-12-09 | Consolidated after use case model, ranking, Supplementary Specification and memos. | js-rom |

## Introduction

Elven-Forge es un sistema de agentes que conduce el desarrollo de software a través del Unified Process, con un agente como driver y una persona como navigator, y con los artefactos persistidos como fuente de verdad del proceso. Sus rasgos distintivos son la disciplina procesal (no se avanza sin gate), la trazabilidad por evidencia y la portabilidad entre CLIs de agentes.

## Positioning

### Business Opportunity

El hueco no es de capacidad de generación, sino de método empaquetado. Hay frameworks de agentes abundantes, pero ninguno entrega en una sola unidad versionada el proceso —fases, gates, rúbricas— junto con el software que lo ejecuta. Cada equipo acaba reescribiendo ese proceso a mano.

### Problem Statement

Los equipos que aplican agentes a software no trivial no tienen un método ejecutable: el proceso vive en la cabeza del equipo, los artefactos se separan del código y no queda evidencia de qué se aprobó. Afecta a quien revisa, a quien mantiene y a quien debe justificar decisiones.

### Product Position Statement

Para equipos y proyectos open source que aplican agentes a software no trivial, Elven-Forge es el método Unified Process empaquetado como software: fases, gates y artefactos trazables en una unidad versionada, a diferencia de los frameworks de agentes, que empaquetan ejecución pero no juicio.

### Alternatives and Competition

Frameworks open source de agentes: orquestan tareas, sin fases ni gates. Colecciones de prompts: potentes, sin estado ni trazabilidad. Metodologías ágiles documentadas: describen el proceso en prosa, no lo ejecutan. Ninguna entrega método y ejecución en la misma unidad, con evidencia y paridad verificada.

## Stakeholder Descriptions

### Market Demographics

Equipos de desarrollo que ya usan agentes de IA, consultoras pequeñas y proyectos open source de tamaño medio. Requisito de entrada: un repositorio git y un CLI de agentes; sin infraestructura propia.

### Stakeholder (Non-User) Summary

Mantenedor del framework; responsables técnicos que delegan trabajo en agentes; auditoría o cumplimiento cuando el proceso debe justificarse.

### User Summary

Desarrollador (*navigator*) que encuadra, revisa y aprueba; agente (*driver*) que propone, valida y ejecuta; contribuidor que extiende y porta el método; proyecto consumidor que instala el framework como submódulo.

### Key High-Level Goals and Problems of the Stakeholders

| High-Level Goal | Priority | Problems and Concerns | Current Solutions |
| :--- | :--- | :--- | :--- |
| Reducir incertidumbre antes de escribir código | high | Salida convincente con encuadre borroso | Prompts ad hoc sin fase de encuadre |
| Mantener artefactos ligados al código | high | Los documentos derivan de la implementación | Wikis sin verificación |
| Forzar revisión entre pasos | high | El agente avanza por inercia | Frameworks de tareas sin gates |
| Adoptar el método sin escribirlo desde cero | high | Cada equipo reimplementa su proceso | Metodologías en prosa, no ejecutables |
| Auditar el proceso | medium | No queda evidencia de aprobaciones | Sin registro estructurado |
| Contribuir y portar el método | medium | El método queda atado a una herramienta | Integraciones de proveedor |

### User-Level Goals

- **Desarrollador (navigator):** iniciar un proyecto, conducir fases, aprobar pasos, recuperar contexto, gestionar varios dominios.
- **Agente (driver):** resolver el paso actual, validar un artefacto, persistir lo aprobado.
- **Contribuidor:** extender el flujo, portarlo a otro CLI, verificar la paridad del método.
- **Proyecto consumidor:** instalar y actualizar el framework.

### Stakeholder Interests

| Grupo | Interés | Objetivo |
| :--- | :--- | :--- |
| **Desarrollador (navigator)** | Que lo aprobado sea exactamente lo revisado y no se pierda | Conducir el proceso sin entregar el juicio |
| **Agente (driver)** | Contexto mínimo y contratos sin ambigüedad | Resolver, validar y persistir sin adivinar |
| **Contribuidor** | Método extensible y portable entre herramientas | Ampliar y portar sin romper la coherencia |
| **Proyecto consumidor** | Método y ejecución en la misma revisión | Adoptar y actualizar sin reescribir su proceso |
| **Mantenedor** | Coherencia y paridad de lo distribuido | Publicar revisiones reproducibles |
| **Responsables técnicos** | Visibilidad del avance sin interrumpir | Decidir con información actual |
| **Auditoría** | Evidencia verificable de lo aprobado | Justificar decisiones tomadas |

### User Environment

Sesión de chat o CLI con agente sobre un repositorio git, con el framework como submódulo. Un navegador humano por sesión y varios dominios activos por repositorio, resueltos con `--domain`. OpenCode es el adaptador de referencia; Windows y Linux soportados; local-first, sin servicios externos.

## Product Overview

### Product Perspective

El producto son dos cosas empaquetadas en una: el framework ejecutable (`.agents`) y el método (pasos, contratos, rúbricas, manifiestos), versionados juntos.

```plantuml
@startuml
actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agent
actor "Contribuidor" as Con
rectangle "Elven-Forge (.agents)" as EF {
  rectangle "Método\nsteps / rubrics / contracts" as Method
  rectangle "Ejecución\nscripts / flows" as Run
}
rectangle "openspec/ del host" as OS
rectangle "CLI de agentes" as CLI
actor "Proyecto consumidor" as Consumer
Dev --> Agent : encuadra, revisa, aprueba
Agent --> Run : ejecuta el flujo
Con --> EF : extiende y porta
Run --> Method : valida contra contratos
EF --> OS : persiste artefactos y estado
EF --> CLI : skills y adaptadores
Consumer --> EF : instala como submódulo
@enduml
```

### Summary of Benefits

| Supporting Feature | Stakeholder Benefit |
| :--- | :--- |
| Fases y pasos con gate explícito | Decisiones validadas antes de seguir |
| Método y ejecución en la misma unidad | Adopción sin reescribir el proceso |
| Validación por checks y rúbricas | Calidad verificable, no aparente |
| Memoria en tres niveles | El trabajo sobrevive a la compactación |
| Router de dominios con `--domain` | Varios productos en un mismo repositorio |
| Paridad seed ↔ host verificada | El método que se instala es el que se usa |
| Open source y submódulo | Auditable, forkeable, sin coste de licencia |

### Assumptions and Dependencies

Git; Python 3 stdlib sin dependencias; un CLI de agentes con skills y subagentes; un navegador humano por sesión; varios dominios activos por repositorio.

*Cost and pricing:* sin coste para el adoptante. *Licensing:* MIT. *Governance:* TBD.

## Summary of System Features

- fases UP con gates de aprobación
- validación de artefactos por checks declarativos y rúbricas
- rutas de artefacto resueltas desde schema
- memoria de trabajo, episódica y semántica
- router de dominios por repositorio
- catálogo de skills por disciplina
- adaptadores para CLIs de agentes
- auditoría de flujo e historial de iteraciones
- distribución como submódulo
- paridad verificada entre seed y host

## Other Requirements and Constraints

Los requisitos no funcionales, restricciones de diseño, fiabilidad, portabilidad, soportabilidad, documentación y empaquetado se recogen en la Supplementary Specification y en los casos de uso.

## Scope Boundary (v1)

**Dentro:** inception y elaboración completas; construcción y transición con manifiestos, contratos y gates (hoy no implementadas); varios dominios activos con `--domain`; open source con paridad verificada; adaptador de referencia más contrato de adaptación; validación declarativa; auditoría de flujo.

**Fuera:** UI propia, SaaS, hosting o cuentas; multi-tenant y ejecución distribuida; integraciones con proveedores de LLM más allá del CLI anfitrión; localización del flujo a otros idiomas; certificaciones formales de cumplimiento.

## Success Criteria (business level)

1. Un proyecto externo completa inception y elaboración sin ayuda del mantenedor.
2. Construcción y transición ejecutables de extremo a extremo con gates.
3. Cero rutas de artefacto hardcodeadas y paridad seed ↔ host verde en cada cambio.
4. `flow-audit` produce días efectivos por caso de uso con tendencia estable o a la baja (*baseline TBD*).
5. Adopción externa medible (*objetivo TBD*).
