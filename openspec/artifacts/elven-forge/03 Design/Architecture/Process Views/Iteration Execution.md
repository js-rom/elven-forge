# Iteration Execution Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E1 Architecture Delta](../Deltas/E1%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC03 Ejecutar una iteracion de elaboracion (S1). Es significativo porque orquesta el bucle validar-aprobar-persistir y el cierre con historial y auditoria, cerrando el arco entre estado, ledger y journal (Drv-04, Drv-07).

## Diagram

```plantuml
@startuml
title Process View - Iteration Execution (UC03)
actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agent
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "registry : ApprovalRegistry\n(execution.gates)" as REG
participant "engine : CheckEngine\n(execution.validation)" as CE
participant "state : StateDocument\n(storage.conventions)" as ST
participant "ledger : LedgerDocument\n(storage.conventions)" as LG
participant "journal : JournalRecord\n(storage.conventions)" as JR

Dev -> PD : startIteration(domain)
PD -> ST : create iteration in_progress
PD -> LG : register iteration (in_progress, open)
PD --> Dev : currentStep(step, contract)
loop por cada paso del alcance
  Agent -> CE : validateArtifact(step, artifact)
  CE --> Agent : validationResult(errors, warnings)
  Dev -> PD : approveStep(token)
  PD -> REG : record approval (ordered, idempotent)
  Dev -> PD : persistStep(step, artifacts)
  PD -> ST : save state
  PD -> JR : append step evidence
end
Dev -> PD : closeIteration(domain)
PD -> JR : recordHistoryAndAudit(iteration)
PD -> LG : close iteration (closed, never reopened)
PD -> ST : mark iteration completed
PD --> Dev : iterationSummary(approvedSteps, evidence)
note over PD
  Validar, aprobar y persistir se delegan en UC10, UC06 y UC11.
  El cierre no reabre la iteracion y deja evidencia en journal (I7, I8, I13).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` resuelve el paso actual, coordina las operaciones delegadas y cierra la iteracion; `CheckEngine`, `ApprovalRegistry`, `StateDocument`, `LedgerDocument` y `JournalRecord` son los colaboradores ya usados por UC10, UC06 y UC11.
- Reglas de negocio: solo hay una iteracion activa por dominio (I7); el ledger registra estado, fechas, fiabilidad y si cuenta para la media, y una iteracion cerrada no se reabre (I8); la evidencia del cierre vive en el journal (I13, I14); no hay carpetas por iteracion ni merge de deltas (I16).
- Decisiones: D05, D06, D08, D11 (ver [Design Decisions](../Design%20Decisions.md)).
