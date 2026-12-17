# UC18 Consultar la evidencia de aprobaciones - Operation Contracts

- [Use Case](../use-cases/UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md)
- [SSD](../SSDs/SSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md)

Contratos de la operacion propia de UC18: `getApprovalEvidence`. `readApprovals`, `readJournalDecisions` y `rebuildJournalIndex` son self-messages del sistema y no generan contratos separados.

## Scenario 1 - CONSULTA DE EVIDENCIA DE APROBACIONES

- Use case: `UC18 Consultar la evidencia de aprobaciones`
- Scenario: `Main Success Scenario (consulta de evidencia de aprobaciones)`

## Operation Contract: getApprovalEvidence()

### Operation

- `getApprovalEvidence()`

### Cross References

- Use case step(s): `brief` (consultar que pasos se aprobaron, con que token y en que fecha, y que decisiones quedaron registradas en el journal)
- SSD message(s): `Scenario 1 / Auditoria -> System: getApprovalEvidence()`

### Preconditions (optional)

- El `Domain` activo esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I26, I27).
- Existen registros de aprobaciones y journal consultables en el dominio (I5, I13).

### Postconditions

- La operacion devolvio `approvalEvidence(approvals, journalEntries)` como registro consultable del dominio activo (I48).
- Cada `Approval` incluido expone phase, step, canonical token y fecha, y cada decision relacionada del journal se incluye desde `JournalIndex` sin reconstruir memoria (I5, I13, I14, I48).
- La consulta fue read-only: no se modifico estado, aprobaciones, journal ni artefactos; no se creo ni edito ninguna `JournalEntry` (I14, I48).

## Scenario 2 - SIN APROBACIONES REGISTRADAS

- Use case: `UC18 Consultar la evidencia de aprobaciones`
- Scenario: `Extension 1 (sin aprobaciones registradas)`

## Operation Contract: getApprovalEvidence()

### Operation

- `getApprovalEvidence()`

### Cross References

- Use case step(s): `brief` (el dominio consultado no tiene aprobaciones registradas)
- SSD message(s): `Scenario 2 / Auditoria -> System: getApprovalEvidence()`

### Preconditions (optional)

- El dominio esta registrado y cuenta con un `JournalIndex` o directorio de journal consultable (I9, I14).

### Postconditions

- La operacion devolvio `approvalEvidence(approvals=[], journalEntries=decisions)` con aprobaciones vacias y las decisiones de journal disponibles (I48).
- La ausencia de aprobaciones no produce error ni inventa entradas que no existan en los registros consultables (I5, I48).
- La consulta fue read-only: no se modifico estado, aprobaciones, journal ni artefactos (I48).

## Scenario 3 - INDICE DE JOURNAL AUSENTE

- Use case: `UC18 Consultar la evidencia de aprobaciones`
- Scenario: `Extension 2 (indice de journal ausente)`

## Operation Contract: getApprovalEvidence()

### Operation

- `getApprovalEvidence()`

### Cross References

- Use case step(s): `brief` (falta el indice derivado del journal y la evidencia debe seguir siendo consultable)
- SSD message(s): `Scenario 3 / Auditoria -> System: getApprovalEvidence()`

### Preconditions (optional)

- El dominio esta registrado; `JournalIndex` es ausente o no esta disponible (I35, I48).

### Postconditions

- Si el indice derivado del journal faltaba, se reconstruyo a partir del directorio antes de devolver `approvalEvidence(approvals, journalEntries)` (I35, I48).
- La evidencia devuelta conserva phase, step, canonical token, fecha y decisiones del journal sin modificar aprobaciones, journal ni estado; el indice derivado del journal puede reconstruirse o leerse del directorio (I5, I14, I35, I48).
- No se modifico estado, aprobaciones, artefactos ni ninguna `JournalEntry` (I48).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
- [x] Postconditions cover consultable approval evidence and read-only behavior (I5, I14, I35, I48)
