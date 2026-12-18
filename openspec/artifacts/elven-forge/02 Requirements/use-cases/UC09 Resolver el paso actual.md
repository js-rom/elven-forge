# UC09 Resolver el paso actual

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Agente saber que paso le toca ahora sin releer todo el metodo, resolviendo el paso activo desde el estado y cargando unicamente el contrato de ese paso.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> EstadoLeido : resolveCurrentStep(state)
EstadoLeido --> PasoSeleccionado : current_step pendiente o primer pending
EstadoLeido --> SinPendientes : pending_steps vacio
PasoSeleccionado --> ContratoCargado : solo contrato del paso
ContratoCargado --> [*] : currentStep(step, contract)
SinPendientes --> [*] : noPendingStep(phase)
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
Sub-function

## Primary actor
Agente (driver)

## Stakeholders and Interests
- **Agente:** obtener el paso correcto y su contrato con el minimo contexto.
- **Desarrollador:** mantener el avance dentro del orden declarado de pasos.
- **Mantenedor:** que la resolucion del paso sea determinista y no mute estado.
- **Auditoria:** que la regla de seleccion del paso actual sea reproducible.

## Preconditions
- El estado del dominio es legible y declara `phase`, `current_step` y `pending_steps` (I30).
- La fase tiene manifiesto y pasos declarados en el schema/flujo activo.
- El contrato del paso existe para cargarse si hay paso activo.

## Success guarantee
- Si `current_step` sigue en `pending_steps`, se devuelve como paso activo con su contrato.
- Si `current_step` no esta pendiente, se devuelve el primer paso de `pending_steps` como activo.
- Si no hay pasos pendientes, se devuelve `noPendingStep(phase)` sin contrato ni aprobacion (I6, I30).
- La operacion es read-only: no modifica estado, aprobaciones, artefactos, journal ni ledger.

## Main Success Scenario
1. El Agente solicita `resolveCurrentStep(state)`.
2. El sistema lee el estado del dominio y comprueba si `current_step` sigue en `pending_steps`.
3. El sistema selecciona `current_step` si sigue pendiente; si no, toma el primer paso de `pending_steps`.
4. El sistema carga unicamente el contrato del paso seleccionado.
5. El sistema devuelve `currentStep(step, contract)` con el paso activo y su contrato.

## Extensions (or Alternate flows)
- step 2a. `current_step` ya no esta en `pending_steps` y queda algun paso pendiente:
    - step 1. El sistema toma el primer paso de `pending_steps` como activo.
    - step 2. Carga solo el contrato de ese paso y devuelve `currentStep(step, contract)`.
- step 2b. `pending_steps` esta vacio:
    - step 1. El sistema devuelve `noPendingStep(phase)`.
    - step 2. No se carga ningun contrato y no se crea ninguna aprobacion.

## Special requirements
- Se carga solo el contrato del paso actual; no se precargan contratos de otros pasos (I6).
- La resolucion no muta estado ni evidencia: es una operacion read-only (I30).
- Sin pasos pendientes no hay paso activo ni contrato cargado (I6, I30).

## Technology and Data Variations List
- Estado del dominio en `state.yaml` con `phase`, `current_step`, `pending_steps` y `approved_steps`.
- Manifiesto de fase y contratos de paso en `flows/` y `steps/`.
- Carga bajo demanda de un unico contrato desde el schema activo.

## Frequency of Occurrence
Cada vez que el Agente necesita resolver o retomar el paso actual.

## Miscellaneous
- Es una subfuncion compartida por UC02 y UC03.
- La resolucion no aprueba paso ni escribe journal; solo identifica el paso y su contrato.
