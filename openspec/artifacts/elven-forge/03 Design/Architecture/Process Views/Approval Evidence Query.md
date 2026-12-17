# Approval Evidence Query Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E6 Architecture Delta](../Deltas/E6%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC18 Consultar la evidencia de aprobaciones (S1 consulta de evidencia, S2 sin aprobaciones registradas y S3 indice de journal ausente). Es significativo porque la auditoria debe justificar el estado del trabajo a partir de un registro consultable de aprobaciones y decisiones del journal, no de una reconstruccion de memoria (Drv-23; I5, I14, I35, I48).

## Diagram

```plantuml
@startuml
title Process View - Approval Evidence Query (UC18)
actor "Auditoria" as Audit
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "state : StateDocument\n(storage.conventions)" as ST
participant "jindex : JournalIndex\n(storage.conventions)" as JI
Audit -> PD : getApprovalEvidence()
PD -> PD : readApprovals()
PD -> ST : approvals()
ST --> PD : approvals
alt indice derivado del journal disponible
  PD -> PD : readJournalDecisions()
  PD -> JI : entries()
  JI --> PD : journalEntries
else indice derivado ausente (TBD rebuild)
  PD -> PD : rebuildJournalIndex()
  PD -> JI : rebuild()
  JI --> PD : done
  PD -> PD : readJournalDecisions()
  PD -> JI : entries()
  JI --> PD : journalEntries
end
PD --> Audit : approvalEvidence(approvals, journalEntries)
note over PD
  Registro consultable con phase, step, canonical token, fecha y decisiones del
  journal; sin aprobaciones devuelve lista vacia; no muta estado ni reconstruye
  memoria (I48, AD-024).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` coordina `getApprovalEvidence`, `readApprovals`, `readJournalDecisions` y `rebuildJournalIndex`; `StateDocument` aporta `approvals`; `JournalIndex` aporta `entries` y `rebuild`.
- Reglas de negocio: la evidencia expone por cada aprobacion phase, step, canonical token y fecha mas las decisiones relacionadas del journal (I5, I48); si el indice derivado falta se reconstruye o lee del directorio sin bloquear la consulta (I35); la consulta es read-only y la ausencia de aprobaciones devuelve evidencia vacia sin error (I48).
- Decisiones: D26 (AD-024; VP-009, EP-012).
