# System Sequence Diagram - UC18 Consultar la evidencia de aprobaciones

[Use Case](../use-cases/UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md)

## Scenario 1 - CONSULTA DE EVIDENCIA DE APROBACIONES

```plantuml
@startuml
title SSD - UC18 Consultar la evidencia de aprobaciones - S1 CONSULTA DE EVIDENCIA DE APROBACIONES

actor "Auditoria" as Audit
participant "System" as System

Audit -> System: getApprovalEvidence()
System -> System: readApprovals()
System -> System: readJournalDecisions()
System --> Audit: approvalEvidence(approvals, journalEntries)

note over System
La respuesta es un registro consultable con pasos aprobados, token, fecha y
decisiones del journal; no reconstruye memoria ni muta approvals o journal (I48).
end note
@enduml
```

## Scenario 2 - SIN APROBACIONES REGISTRADAS

```plantuml
@startuml
title SSD - UC18 Consultar la evidencia de aprobaciones - S2 SIN APROBACIONES REGISTRADAS

actor "Auditoria" as Audit
participant "System" as System

Audit -> System: getApprovalEvidence()
System -> System: readApprovals()
System -> System: readJournalDecisions()
System --> Audit: approvalEvidence(approvals=[], journalEntries=decisions)

note over System
Un dominio sin aprobaciones devuelve evidencia vacia de aprobaciones con las
decisiones de journal disponibles, sin error y sin mutar estado (I48).
end note
@enduml
```

## Scenario 3 - INDICE DE JOURNAL AUSENTE

```plantuml
@startuml
title SSD - UC18 Consultar la evidencia de aprobaciones - S3 INDICE DE JOURNAL AUSENTE

actor "Auditoria" as Audit
participant "System" as System

Audit -> System: getApprovalEvidence()
System -> System: readApprovals()
System -> System: rebuildJournalIndex()
System -> System: readJournalDecisions()
System --> Audit: approvalEvidence(approvals, journalEntries)

note over System
Si el indice derivado del journal falta, se reconstruye o se lee el directorio
sin bloquear la consulta ni modificar memoria ajena (I48, I35).
end note
@enduml
```

## Traceability

- S1 CONSULTA DE EVIDENCIA DE APROBACIONES: brief de UC18 (consultar que pasos se aprobaron, con que token y en que fecha, y que decisiones quedaron registradas en el journal).
- S2 SIN APROBACIONES REGISTRADAS: extension cuando el dominio no tiene aprobaciones; devuelve evidencia vacia de aprobaciones sin error.
- S3 INDICE DE JOURNAL AUSENTE: extension cuando falta el indice derivado del journal; se reconstruye o lee el directorio y la evidencia sigue disponible.
- Notes:
  - `getApprovalEvidence()` es el nombre estable para Operation Contracts del paso 4.
  - `readApprovals`, `readJournalDecisions` y `rebuildJournalIndex` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I5, I13, I14, I35, I48.
