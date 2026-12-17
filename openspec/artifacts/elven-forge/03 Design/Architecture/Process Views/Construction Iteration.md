# Construction Iteration Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E3 Architecture Delta](../Deltas/E3%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC04 Ejecutar una iteracion de construccion (S1 flujo planificado TBD y S2 construccion no disponible en v1). Es significativo porque la frontera de capacidad evita ofrecer pasos o gates de construccion que aun no existen (Drv-15; EP-005).

## Diagram

```plantuml
@startuml
title Process View - Construction Iteration (UC04)
actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agent
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "manifest : FlowManifest\n(method.flows)" as FM
participant "state : StateDocument\n(storage.conventions)" as ST
participant "ledger : LedgerDocument\n(storage.conventions)" as LG
participant "journal : JournalRecord\n(storage.conventions)" as JR
Dev -> PD : startConstructionIteration(domain)
PD -> PD : checkConstructionManifest(phase)
alt sin manifiesto ni contratos de construccion (v1)
  PD --> Dev : constructionNotAvailable(phase)
  note over PD
    No se crea Step, Approval, Artifact ni JournalEntry (I31, EP-005).
  end note
else manifiesto y contratos disponibles (TBD)
  PD -> PD : proposeConstructionStep(iteration)
  PD -> ST : startIteration(phase)
  PD -> LG : registerIteration(iteration) [TBD]
  PD --> Dev : currentStep(step, contract) [TBD]
  Agent -> PD : verifyConstructionStep(step, evidence) [TBD]
  PD --> Agent : verificationResult(errors, warnings) [TBD]
  Dev -> PD : approveStep(token)
  PD --> Dev : approvalResult(estado, nextStep)
  Dev -> PD : closeConstructionIteration(domain)
  PD -> PD : verifyIteration(iteration) [TBD]
  PD -> JR : create(step, evidence) [TBD]
  PD -> LG : closeIteration(iteration) [TBD]
  PD -> ST : completeIteration() [TBD]
  PD --> Dev : iterationClosed(summary) [TBD]
end
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` coordina el intento de construccion; `FlowManifest` comprueba la presencia de manifiesto/contratos; `StateDocument`, `LedgerDocument` y `JournalRecord` solo se tocan en el flujo planificado TBD.
- Reglas de negocio: sin manifiesto ni contratos de construccion no se ofrece ningun paso ni se puede aprobar un gate (I31); la resolucion del paso activo conserva solo el contrato activo (I6, I30); EP-005 mantiene el manifiesto y la verificacion de iteracion pendientes.
- Decisiones: D05, D06, D18 (AD-003, AD-008, AD-016).
