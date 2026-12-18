# UC17 Consultar el estado del proceso

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Responsable tecnico consultar en solo lectura el estado actual del dominio activo: fase, iteracion, paso activo, pasos pendientes y artefactos pendientes, distinguiendo el dominio activo de otros dominios registrados.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> Rechazada : activeDomainRequired(registeredDomains)
Solicitada --> DominioResuelto : dominio activo resuelto
DominioResuelto --> ErrorLectura : estado o inventario ilegible
DominioResuelto --> EstadoLeido : estado, artefactos y paso activo leidos
EstadoLeido --> Devuelto : processStatus(...)
Devuelto --> [*] : read-only sin mutaciones
ErrorLectura --> [*] : error informado sin cambios
Rechazada --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Responsable tecnico

## Stakeholders and Interests
- **Responsable tecnico:** decidir sin interrumpir el trabajo ni modificar el proceso.
- **Desarrollador:** obtener una vista fiable del estado y los pendientes.
- **Mantenedor:** que la consulta no introduzca estado duplicado.
- **Auditoria:** que la consulta sea reproducible y no altere memoria.

## Preconditions
- El dominio activo esta registrado en el `Router` o puede resolverse por la seleccion de sesion/repositorio (I9, I25, I26).
- El estado del dominio y los registros de artefactos son consultables (I13, I47).
- La configuracion del dominio resuelve un `Schema` activo existente (I27).

## Success guarantee
- La operacion devuelve `processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)` derivado de `StateDocument`/artifact records (I47).
- Con varios dominios activos, el activo se distingue y los demas se listan sin leer ni modificar su memoria (I25, I47).
- Sin dominio activo resoluble, devuelve `activeDomainRequired(registeredDomains)` sin elegir un dominio por defecto (I25).
- La consulta es read-only: no modifica estado, aprobaciones, artefactos, journal ni seleccion activa (I33, I47).

## Main Success Scenario
1. El Responsable tecnico solicita `inspectProcessStatus()`.
2. El sistema resuelve el dominio activo mediante router y pin de sesion si existe.
3. El sistema lee el estado del dominio y el inventario de artefactos, y resuelve el paso activo segun I30.
4. El sistema compone `processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)`.
5. Si existen otros dominios activos, el sistema los lista aparte sin leer ni modificar su estado, journal o artefactos.
6. El sistema devuelve el estado al Responsable tecnico sin crear ni modificar evidencia.

## Extensions (or Alternate flows)
- step 2a. Hay varios dominios activos y ninguna seleccion resuelve un unico dominio:
    - step 1. El sistema devuelve `activeDomainRequired(registeredDomains)`.
    - step 2. No lee estado, journal ni artefactos de ningun dominio y no cambia la seleccion activa.
- step 3a. El estado o inventario de artefactos no es legible:
    - step 1. El sistema informa del error sin inventar valores ni modificar el estado.

## Special requirements
- La consulta es read-only y deriva de estado, inventario de artefactos y seleccion activa; no persiste una copia de status (I33, I47).
- Con varios dominios activos se nombra el activo y se listan los demas sin leer su memoria ni cambiar la seleccion (I25, I32).
- Un estado activo ambiguo no se resuelve por defecto; se exige seleccion explicita (I25).

## Technology and Data Variations List
- `state.yaml` del dominio activo, `artifact-index.json` derivado y router/sesion de dominio.
- Scripts de lectura de biblioteca estandar; sin modificar ficheros ni journal.
- salida textual/estructurada de estado para el Responsable tecnico.

## Frequency of Occurrence
Cuando el Responsable tecnico o el Desarrollador necesitan consultar el estado sin alterar el trabajo.

## Miscellaneous
- UC17 no avanza pasos, no aprueba ni persiste artefactos.
- La consulta sirve para supervision read-only y no depende de la memoria de conversacion.
