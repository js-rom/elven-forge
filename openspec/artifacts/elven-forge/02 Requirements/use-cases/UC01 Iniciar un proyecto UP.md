# UC01 Iniciar un proyecto UP

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Desarrollador arrancar un proyecto nuevo con Elven-Forge a partir de una idea y un contexto, dejando el dominio registrado, el seed copiado y el primer paso listo.

```plantuml
@startuml
[*] --> Solicitado
Solicitado --> DominioValidado : dominio sin entrada previa
Solicitado --> Rechazado : domainAlreadyRegistered(domain)
DominioValidado --> Registrado : stack detectado y seed copiado
DominioValidado --> Rechazado : stackUndetected(repository)
Registrado --> Inicializado : dominio en Router y estado inception
Inicializado --> Listo : primer Step resuelto
Listo --> [*] : projectInitialized(domain, stack, currentStep)
Rechazado --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Desarrollador (navigator)

## Stakeholders and Interests
- **Desarrollador:** que el proyecto quede en marcha de forma determinista y con el primer paso visible.
- **Agente:** disponer de un dominio, esquema activo y estado inicial coherentes para empezar a trabajar.
- **Mantenedor:** que el seed y el esquema se copien desde la version del metodo sin inventar rutas.
- **Auditoria:** que el arranque quede registrado con el stack detectado y las rutas resueltas.

## Preconditions
- El Desarrollador dispone de un repositorio con un CLI de agentes y la idea y el contexto del proyecto.
- El dominio derivado del proyecto no tiene una entrada previa en el `Router` (I26).
- El seed del metodo esta disponible en el `Schema` activo y es legible (I21, I27).

## Success guarantee
- El `Domain` queda registrado como unica entrada en el `Router` con su `configPath` y su `Schema` activo (I9, I15, I26, I27).
- El `Domain` queda con `phase: inception`, `iteration: I1` y `status: in_progress` (I7, I29).
- El `Schema` activo se copia desde el seed del metodo para el stack detectado y queda registrada la evidencia del arranque (I21, I29).
- El primer `Step` pendiente queda resuelto como paso actual y el resultado devuelve `projectInitialized(domain, stack, currentStep)` (I6, I29).
- No se crea ningun `Artifact` de dominio antes de que el proyecto quede inicializado.

## Main Success Scenario
1. El Desarrollador indica la idea y el contexto del proyecto y solicita `startProject(idea, context)`.
2. El sistema comprueba que el dominio derivado no tiene entrada en el `Router` y que el seed del metodo es legible.
3. El sistema detecta el stack del repositorio.
4. El sistema copia el seed del metodo correspondiente al stack detectado.
5. El sistema registra el dominio en el `Router` con su `configPath` y su `Schema` activo.
6. El sistema inicializa el estado del dominio en la `Phase` inception, con `iteration: I1`, `status: in_progress` y los pasos pendientes.
7. El sistema resuelve el primer `Step` pendiente como paso actual y carga su contrato.
8. El sistema devuelve `projectInitialized(domain, stack, currentStep)` y muestra al Desarrollador el proyecto inicializado y el primer paso.

## Extensions (or Alternate flows)
- step 2a. El dominio derivado ya tiene una entrada en el `Router`:
    - step 1. El sistema rechaza la operacion con `domainAlreadyRegistered(domain)`.
    - step 2. No se modifica el router, el seed, el esquema ni el estado existente, y no se ofrece ningun paso como actual.
- step 3a. No se identifica el stack del repositorio:
    - step 1. El sistema devuelve `stackUndetected(repository)`.
    - step 2. No se copia el seed, no se registra el dominio, no se inicializa estado y no se crea ningun artefacto ni paso actual.

## Special requirements
- El arranque debe ser determinista: la misma idea y el mismo contexto producen las mismas rutas y el mismo estado inicial (F-05).
- El `Schema` activo es la autoridad de paths y templates; el seed se copia sin reescribir artefactos de dominio (I21, I27).
- El proyecto no se considera iniciado hasta que el dominio y el estado inicial existen y se ha resuelto el primer paso (I29).

## Technology and Data Variations List
- `Router` de dominios en configuracion versionada; `configPath` por dominio.
- Seed del metodo y esquema activo en el repositorio/subrepositorio de Elven-Forge.
- Estado inicial en `state.yaml`; evidencia de arranque en el journal.
- Compatible con rutas Windows y Linux usando solo biblioteca estandar.

## Frequency of Occurrence
Una vez por proyecto o dominio nuevo.

## Miscellaneous
- UC01 es la entrada de la fase de Inception y depende de la deteccion del stack y del registro de dominio (UC08).
- El `Router` admite una unica entrada por dominio; no se sobrescribe un dominio existente.
- El primer paso visible pertenece a la fase inception; su contrato se carga solo para ese paso.
