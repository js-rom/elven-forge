# Inception Execution Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E2 Architecture Delta](../Deltas/E2%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC02 Ejecutar la fase de inception (S1-S4). Es significativo porque coordina aprobaciones por paso, persistencia del lote y cierre con handoff; un lote incompleto no puede cerrar la fase (Drv-11, F-04, F-05).

## Diagram

```plantuml
@startuml
title Process View - Inception Execution (UC02)
actor "Desarrollador" as Dev
actor "Agente" as Agent
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "engine : CheckEngine\n(execution.validation)" as CE
participant "registry : ApprovalRegistry\n(execution.gates)" as REG
participant "index : ArtifactIndex\n(execution.indexing)" as AI
participant "state : StateDocument\n(storage.conventions)" as ST
participant "ledger : LedgerDocument\n(storage.conventions)" as LG
participant "journal : JournalRecord\n(storage.conventions)" as JR
participant "contract : ContractDocument\n(method.contracts)" as CT

Dev -> PD : startInception(domain)
PD -> ST : startIteration(phase)
PD -> LG : registerIteration(iteration)
PD --> Dev : currentStep(step, contract)
loop por cada paso de inception
  Agent -> PD : validateArtifact(step, artifact)
  PD -> CE : validateArtifact(step, artifact)
  CE --> PD : validationResult(errors, warnings)
  Dev -> PD : approveStep(token)
  PD -> REG : checkOrder(token, state)
  PD -> REG : recordApproval(phase, step, token, state)
  REG --> PD : approval
  PD -> ST : appendApproval(approval)
  PD -> ST : advanceStep(step)
end
Agent -> PD : persistBatch(artifacts)
PD -> JR : create(step, evidence)
PD -> ST : save()
PD -> AI : verifyBatch(step, state)
alt lote completo
  AI --> PD : batchComplete=true
  PD --> Agent : batchPersisted(writtenPaths, batchComplete)
  Dev -> PD : closeInception(domain)
  PD -> LG : closeIteration(iteration)
  PD -> CT : rules()
  PD -> ST : completeIteration()
  PD --> Dev : inceptionClosed(handoffContract)
else lote incompleto
  AI --> PD : pendingArtifacts
  PD --> Agent : incompleteBatch(pendingArtifacts)
end
note over PD
  closeInception queda bloqueado hasta persistir los pendientes (I12, I28).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` coordina el arranque, los pasos, la persistencia y el cierre; `CheckEngine` valida, `ApprovalRegistry` ordena y registra aprobaciones, `ArtifactIndex` verifica el lote y `StateDocument`/`LedgerDocument`/`JournalRecord`/`ContractDocument` conservan el estado y la evidencia.
- Reglas de negocio: gate invalido o fuera de orden no se registra (I1-I5); un check declarado incumplido es error (I18, I19); inception cierra solo con lote completo persistido y handoff (I12, I28).
- Decisiones: D05, D07, D11, D14 (AD-004, AD-008, AD-012).
