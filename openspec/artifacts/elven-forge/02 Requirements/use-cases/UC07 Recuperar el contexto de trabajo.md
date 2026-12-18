# UC07 Recuperar el contexto de trabajo

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Desarrollador o al Agente recuperar de forma read-only donde se quedo el trabajo tras una pausa o compactacion: dominio activo, fase, iteracion, paso actual, aprobaciones recientes y ultimas entradas del journal.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> Rechazada : activeDomainRequired / unknownSessionBinding
Solicitada --> DominioResuelto : dominio activo unico
DominioResuelto --> ContextoLeido : estado, aprobaciones y journal leidos
ContextoLeido --> ContextoLeido : index.json ausente se reconstruye
ContextoLeido --> Devuelto : workContext(...)
Devuelto --> [*] : read-only sin mutaciones
Rechazada --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Desarrollador (navigator)

## Stakeholders and Interests
- **Desarrollador:** retomar el proyecto sin reconstruir la historia a mano.
- **Agente:** recuperar contexto suficiente para continuar el paso correcto.
- **Mantenedor:** que la recuperacion sea determinista y no modifique memoria.
- **Auditoria:** que la recuperacion no altere estado, aprobaciones, journal ni artefactos.

## Preconditions
- El dominio indicado esta registrado en el `Router`, su `Schema` activo existe y su estado es legible (I9, I26, I27).
- La sesion o el repositorio resuelve un unico dominio activo cuando corresponde (I25, I32).
- El journal y su directorio pueden leerse; el indice derivado puede faltar o necesitar reconstruccion (I35).

## Success guarantee
- La operacion devuelve `workContext(domain, phase, iteration, activeStep, pendingSteps, approvedSteps, lastApprovals, lastEntries)` o el error de dominio explicito.
- El `activeStep` se resuelve segun I30 y se incluyen las ultimas dos entradas del journal, o todas si hay menos.
- La recuperacion es read-only: no modifica estado, aprobaciones, artefactos, journal ni ledger (I33).
- Un indice de journal ausente se reconstruye desde el directorio o se lee directamente sin impedir la recuperacion; el `ArtifactIndex` no es requisito (I35).

## Main Success Scenario
1. El Desarrollador o el Agente solicita `recoverContext(domain)` tras retomar o compactar el trabajo.
2. El sistema resuelve el dominio activo mediante router y binding de sesion, sin ambiguedad.
3. El sistema lee el estado del dominio y resuelve fase, iteracion y paso actual segun I30.
4. El sistema lee las aprobaciones recientes y las ultimas dos entradas del journal de la iteracion.
5. El sistema devuelve el contexto de trabajo y el Desarrollador retoma el paso actual sin mutar ninguna memoria.

## Extensions (or Alternate flows)
- step 2a. Hay varios dominios activos sin binding de sesion que seleccione uno:
    - step 1. El sistema devuelve `activeDomainRequired(registeredDomains)`.
    - step 2. No se lee estado, journal ni indice de artefactos de ningun dominio.
- step 2b. El `SessionBinding` apunta a un dominio no registrado:
    - step 1. El sistema devuelve `unknownSessionBinding(sessionId)` sin fallback a otro dominio.
    - step 2. No se resuelve ningun dominio alternativo ni se lee su memoria.
- step 4a. Falta `journal/{iteration}/index.json` o no es legible:
    - step 1. El sistema reconstruye el indice derivado o lee directamente el directorio del journal (I35).
    - step 2. La recuperacion continua read-only y devuelve el contexto con las entradas disponibles.

## Special requirements
- La recuperacion es read-only sobre estado, aprobaciones, artefactos, journal y ledger (I33).
- Un binding de sesion desconocido o un dominio ambiguo falla explicitamente sin fallback (I25, I32).
- El indice del journal es derivado y reconstruible; el indice de artefactos es opcional (I35).
- Los ultimos vinculos de aprobacion y entradas del journal se devuelven sin reconstruir memoria no persistida.

## Technology and Data Variations List
- `openspec/config.yaml` (router), `openspec/artifacts/{domain}/config.yaml` y `state.yaml`.
- Notas JSON del journal y su `index.json` derivado; `artifact-index.json` opcional.
- Pin de sesion en `.atl/sessions/<session>.domain` o su equivalente de adaptador.
- Scripts de biblioteca estandar; sin dependencias externas.

## Frequency of Occurrence
Cuando se retoma un proyecto o se pierde contexto por compactacion de sesion.

## Miscellaneous
- UC07 no avanza pasos ni escribe evidencia; solo lee y devuelve el contexto.
- La recuperacion debe funcionar aunque falten indices derivados; nunca se apoya en memoria reconstruida.
- La seleccion de dominio es explicita cuando hay varios activos.
