# Active Step Resolution Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E3 Architecture Delta](../Deltas/E3%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC09 Resolver el paso actual (S1 paso actual pendiente, S2 primer paso pendiente y S3 sin pasos pendientes). Es significativo porque cada paso depende de esta regla y de cargar solo el contrato activo (Drv-13; I6, I30).

## Diagram

```plantuml
@startuml
title Process View - Active Step Resolution (UC09)
actor "Agente (driver)" as Agent
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "state : StateDocument\n(storage.conventions)" as ST
participant "manifest : FlowManifest\n(method.flows)" as FM
Agent -> PD : resolveCurrentStep(state)
PD -> ST : currentStep()
ST --> PD : currentStep
PD -> ST : pendingSteps()
ST --> PD : pendingSteps
alt current_step sigue pendiente
  PD -> FM : stepRoute(step)
  FM --> PD : contractPath
  PD -> PD : loadStepContract(step)
  PD --> Agent : currentStep(step, contract)
else current_step ya no esta pendiente y pending_steps no vacio
  PD -> FM : stepRoute(step)
  FM --> PD : contractPath
  PD -> PD : loadStepContract(step)
  PD --> Agent : currentStep(step, contract)
else pending_steps vacio
  PD --> Agent : noPendingStep(phase)
end
note over PD
  Solo se carga el contrato del paso activo; current_step y approved_steps no se mutan (I6, I30).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` resuelve el paso activo; `StateDocument` aporta `currentStep` y `pendingSteps`; `FlowManifest` resuelve la ruta del contrato y `loadStepContract` carga solo el contrato del paso activo.
- Reglas de negocio: el paso activo es `current_step` mientras siga en `pending_steps`; si no, el primero de `pending_steps`; si la lista esta vacia, `noPendingStep(phase)` (I30); solo se carga el contrato del paso activo (I6); la resolucion es read-only y no crea aprobaciones (I3).
- Decisiones: D06, D16 (AD-008, AD-014).
