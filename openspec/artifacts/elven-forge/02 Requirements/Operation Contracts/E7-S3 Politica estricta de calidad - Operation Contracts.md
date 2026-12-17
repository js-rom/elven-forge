# E7-S3 Politica estricta de calidad - Operation Contracts

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [SSD](../SSDs/SSD%20E7-S3%20Politica%20estricta%20de%20calidad.md)

Contratos de la operacion de soporte `evaluateQualityPolicy`. La evaluacion es una vista derivada de la politica y la allowlist.

## Scenario 1 - HALLAZGO NUEVO BLOQUEA

- Use case: `E7-S3 Politica estricta de calidad`
- Scenario: `S1 HALLAZGO NUEVO BLOQUEA`

## Operation Contract: evaluateQualityPolicy(scope, findings)

### Operation

- `evaluateQualityPolicy(scope, findings)`

### Cross References

- Use case step(s): `scope S3` (aplicar la politica estricta sobre hallazgos nuevos)
- SSD message(s): `S1 / Agente -> System: evaluateQualityPolicy(scope, findings)`

### Preconditions (optional)

- Existe `QualityPolicy` en modo `blocking` con `blockingTypes` compuesto por `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` y `CODE_SMELL`.
- Los `findings` corresponden al alcance de lineas cambiadas de la iteracion (I49).

### Postconditions

- La operacion devolvio `qualityVerdict(blockedFindings, verdict=BLOCK)` incluyendo todo `QualityFinding` nuevo no allowlistado de los cuatro tipos, con independencia de su severidad (I50).
- Los `QualityFinding` legacy sobre lineas no tocadas no aparecen en `blockedFindings` y se reportan como deuda sin bloquear (I49).
- No se modificaron `QualityFinding`, `QualityAllowlistEntry`, estado, aprobaciones, artefactos ni journal; el veredicto es una `QualityGate` derivada en lectura (I50, I51).

## Scenario 2 - ALLOWLIST EXACTA NO BLOQUEA

- Use case: `E7-S3 Politica estricta de calidad`
- Scenario: `S2 ALLOWLIST EXACTA NO BLOQUEA`

## Operation Contract: evaluateQualityPolicy(scope, findings)

### Operation

- `evaluateQualityPolicy(scope, findings)`

### Cross References

- Use case step(s): `scope S3` (aplicar allowlist exacta con evidencia)
- SSD message(s): `S2 / Agente -> System: evaluateQualityPolicy(scope, findings)`

### Preconditions (optional)

- Existe una `QualityAllowlistEntry` para el `QualityFinding` con `rule`, `component`, `line`, `reason`, `approvedBy` y `date` (I50).

### Postconditions

- La operacion devolvio `qualityVerdict(blockedFindings, verdict)` sin incluir en `blockedFindings` el hallazgo que coincide exactamente con `rule#component:line` de la allowlist (I50).
- La entrada de allowlist no justifica otro fichero, linea o regla distinta; cualquier otro hallazgo nuevo de los cuatro tipos permanece bloqueado (I50).
- No se modificaron `QualityAllowlistEntry`, `QualityFinding`, estado, aprobaciones, artefactos ni journal (I51).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (verdict is derived read-only)
- [x] Traceability to support scope and SSD is explicit
