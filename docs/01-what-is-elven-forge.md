# Qué es Elven-Forge

Elven-Forge es un sistema de agentes para desarrollar software con **Unified Process (UP)**: iterativo, incremental y guiado por especificaciones, con la persona y el agente trabajando en pareja. Los artefactos UP persistidos son la fuente de verdad; el código se escribe cuando el problema, el alcance y el diseño están suficientemente entendidos.

## El problema: velocidad sin reducción de incertidumbre

Un agente puede producir mucho contenido en poco tiempo, pero esa velocidad también puede fijar decisiones erróneas con la misma rapidez. Sin una fase que obligue a responder quién tiene el problema, qué entra en el alcance, qué restricciones mandan y qué riesgos hay que atacar primero, el agente parece productivo mientras rellena huecos con supuestos plausibles.

Elven-Forge introduce fricción deliberada: pasos pequeños, preguntas explícitas y aprobaciones humanas antes de persistir. No premia al agente que cierra antes, sino al que reduce mejor la incertidumbre antes de comprometer diseño o código. El ensayo de referencia sobre esta idea es [`UP-Inception.md`](UP-Inception.md).

## La tesis Unified Process

UP aporta la columna vertebral: fases (`inception → elaboration → construction → transition`), iteraciones cortas, riesgo como criterio de priorización, arquitectura como núcleo de elaboración y artefactos trazables entre requisitos, diseño, pruebas y código. La implementación concreta de esta tesis está en el [`README.md`](README.md) del sistema.

En la práctica, el flujo se organiza en pasos numerados con contrato propio. Cada paso declara sus entradas, su contrato de salida, sus precondiciones, su rúbrica, la evidencia necesaria y los anti-patrones que evita. La referencia generada de esos pasos está en [`flow/steps-inception.md`](flow/steps-inception.md), [`flow/steps-elaboration.md`](flow/steps-elaboration.md) y [`flow/steps-construction.md`](flow/steps-construction.md).

## Cómo trabaja: driver y navigator

- **Driver (agente):** propone el contenido del paso actual, hace preguntas, ejecuta validaciones y, tras la aprobación, persiste.
- **Navigator (persona):** revisa, corrige, decide y aprueba con un token explícito.
- **Gate antes de escribir:** los artefactos no se persisten hasta que el gate del paso se aprueba; los borradores viven en staging (`.atl/staging/`).
- **Persistencia master-only:** un fichero por artefacto en su ruta maestra; sin carpetas por iteración ni merges de deltas. El historial de cambios vive en la Revision History del artefacto y en `journal/`.
- **Trazabilidad:** cada artefacto se persiste por `id` y su ruta se resuelve desde el schema activo, no se hardcodea.

El comportamiento completo —tokens, rutas, estado, multi-dominio, subagentes y worktrees— está en [`03-how-it-runs.md`](03-how-it-runs.md).

## Qué no es

- **No es un generador de código.** El código es una consecuencia del flujo, no su punto de partida ni su única salida.
- **No es una segunda especificación.** Las tablas normativas viven en `flows/`, `steps/`, `contracts/`, `skills/` y el schema; esta documentación las explica, las enlaza o las genera, pero no las copia a mano.
- **No sustituye el criterio de ingeniería.** Los gates obligan a decidir, pero la decisión y la responsabilidad siguen siendo humanas.
- **No promete UP completo todavía.** El flujo implementa inception, elaboración y construcción; transición sigue siendo un stub en [`flow/transition.md`](flow/transition.md).

## Alcance real hoy

- **Inception:** visión, alcance, modelo y briefs de casos de uso, ranking con el 10% fully dressed, análisis arquitectónico, especificación suplementaria y preparación del entorno. Cierra con un batch de persistencia y entrega el relevo a elaboración.
- **Elaboración:** iteraciones `E1..En` con plan de iteración, diseño lógico, UI, arquitectura, modelo de datos, ATDD/TDD, verificación de iteración e historial/auditoría del flujo.
- **Construcción:** iteraciones `C1..Cn` que diseñan, implementan y verifican un caso de uso fully dressed sobre la arquitectura base; cada iteración incluye una tarea acotada de preparación de despliegue/entorno (CI, entorno, empaquetado, configuración, migraciones, contenedores, observabilidad) y prepara el relevo a transición.
- **Fuera del flujo todavía:** transición, recetas operativas y arquitectura 4+1 publicada en `docs/architecture/` (pendientes de las siguientes entregas).

Para empezar a usar el sistema, sigue [`03-how-it-runs.md`](03-how-it-runs.md#0-arranque-rápido-de-cero-a-ok-1).
