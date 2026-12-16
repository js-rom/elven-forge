# Gate Approval Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E1 Architecture Delta](../Deltas/E1%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC06 Aprobar un paso del flujo (S1-S4). Es significativo porque la integridad del estado y la evidencia de aprobaciones son drivers criticos (Drv-01, Drv-04) y porque el registro duplicado de `approvals` fue un defecto observado.

## Diagram

```plantuml
@startuml
title Process View - Gate Approval (UC06)
actor "Navigator" as N
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "registry : ApprovalRegistry\n(execution.gates)" as REG
participant "manifest : FlowManifest\n(method.flows)" as FM
participant "approval : ApprovalRecord\n(storage.conventions)" as AP
participant "state : StateDocument\n(storage.conventions)" as ST

N -> PD : approveStep(token)
PD -> REG : isValidToken(token)
alt token invalido
  REG --> PD : invalidToken(expectedToken)
  PD --> N : rejected (sin cambios)
else token valido
  PD -> REG : normalizeToken(token)
  REG -> FM : gateToken(step)
  FM --> REG : gateToken
  REG --> PD : canonical
  PD -> REG : checkOrder(canonical, state)
  alt token fuera de orden
    REG --> PD : outOfOrder(expectedStep)
    PD --> N : rejected (sin cambios)
  else token en orden
    PD -> REG : recordApproval(phase, step, canonical, state)
    REG -> AP : create(phase, step, canonical, token)
    AP --> REG : approval
    REG --> PD : approvalResult(state, nextStep)
    PD -> ST : appendApproval(approval)
    PD -> ST : advanceStep(step)
    PD -> ST : save()
    PD --> N : approvalResult(state, nextStep)
  end
end
note over REG
  Un paso ya aprobado devuelve alreadyApproved sin duplicar Approval (I4).
  Aprobar no cambia el status de ningun Artifact (I5).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` es el punto de entrada y aplica el avance del estado; `ApprovalRegistry` normaliza el token, comprueba orden y registra la aprobacion; `FlowManifest` aporta la gramatica de gates; `ApprovalRecord` y `StateDocument` viven en `storage.conventions`.
- Reglas de negocio: un token invalido o fuera de orden se rechaza sin escribir estado (I1-I3); la aprobacion repetida es idempotente y no crea una segunda entrada (I4); cada aprobacion registra fase, paso, token canonico, fecha y hashes cuando existen (I5).
- Separacion de responsabilidades: aprobar no persiste articulos ni cambia el `status` de ningun `Artifact`; la persistencia pertenece al proceso de UC11.
- Decisiones: D02, D04, D05, D10 (ver [Design Decisions](../Design%20Decisions.md)).
