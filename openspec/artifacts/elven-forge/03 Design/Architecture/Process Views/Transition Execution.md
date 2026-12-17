# Transition Execution Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E5 Architecture Delta](../Deltas/E5%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC05 Ejecutar la transicion (S1 transicion no disponible en v1 y S2 flujo planificado TBD). Es significativo porque la fase de transicion no tiene manifiesto ni contratos en v1 y debe responder con una frontera explicita sin ofrecer pasos placeholder, mientras prepara la exigencia de aprobacion y evidencia por paso de entrega (Drv-19; I42, I43; EP-005).

## Diagram

```plantuml
@startuml
title Process View - Transition Execution (UC05)
actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agent
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "state : StateDocument\n(storage.conventions)" as ST
participant "journal : JournalRecord\n(storage.conventions)" as JR
participant "ledger : LedgerDocument\n(storage.conventions)" as LG
Dev -> PD : startTransition(domain)
PD -> PD : checkTransitionManifest(phase)
alt sin manifiesto ni contratos de transicion (v1)
  PD --> Dev : transitionNotAvailable(phase)
  note over PD
    No se crea DeliveryStep, Approval, DeliveryRecord ni JournalEntry (I42, EP-005).
  end note
else manifiesto y contratos disponibles (TBD)
  PD -> ST : currentStep()
  PD --> Dev : currentDeliveryStep(step, contract) [TBD]
  Agent -> PD : verifyDeliveryStep(step, evidence) [TBD]
  PD -> JR : create(step, evidence) [TBD]
  PD --> Agent : verificationResult(errors, warnings) [TBD]
  Dev -> PD : approveStep(token)
  PD --> Dev : approvalResult(estado, nextStep)
  Dev -> PD : closeTransition(domain)
  PD -> JR : create(step, delivery) [TBD]
  PD -> LG : closeIteration(iteration) [TBD]
  PD -> ST : completeIteration() [TBD]
  PD --> Dev : deliveryRecorded(record) [TBD]
end
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` coordina el intento de transicion; `StateDocument` aporta la memoria de trabajo; `JournalRecord` y `LedgerDocument` solo se tocan en el flujo planificado TBD; `approveStep` se reutiliza de UC06.
- Reglas de negocio: sin manifiesto ni contratos de transicion no se ofrece ningun `DeliveryStep` ni se puede aprobar un gate (I42); cada `DeliveryStep` exige su aprobacion y evidencia antes de registrar lo entregado con `closeTransition` (I43); EP-005 mantiene manifiesto, contratos y verificacion de entrega pendientes.
- Decisiones: D05, D22 (AD-003, AD-020; EP-005).
