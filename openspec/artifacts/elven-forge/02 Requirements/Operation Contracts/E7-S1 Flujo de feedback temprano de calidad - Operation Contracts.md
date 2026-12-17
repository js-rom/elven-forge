# E7-S1 Flujo de feedback temprano de calidad - Operation Contracts

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [SSD](../SSDs/SSD%20E7-S1%20Flujo%20de%20feedback%20temprano%20de%20calidad.md)

Contratos de la operacion de soporte `runEarlyQualityCheck`. Las operaciones de analisis local y politica se delegan en S2/S3.

## Scenario 1 - MICROCICLO LIMPIO

- Use case: `E7-S1 Flujo de feedback temprano de calidad`
- Scenario: `S1 MICROCICLO LIMPIO`

## Operation Contract: runEarlyQualityCheck(changedPaths)

### Operation

- `runEarlyQualityCheck(changedPaths)`

### Cross References

- Use case step(s): `scope S1` (evaluar ficheros y lineas cambiadas del microciclo)
- SSD message(s): `S1 / Agente -> System: runEarlyQualityCheck(changedPaths)`

### Preconditions (optional)

- Existe una `QualityPolicy` activa para la iteracion y los `changedPaths` pertenecen al alcance del microciclo.
- El puente local o el gate de servidor estan disponibles para consultar hallazgos (I51).

### Postconditions

- La operacion devolvio `earlyQualityFindings(findings)` para las lineas cambiadas de test y produccion, sin incluir deuda legacy en lineas no tocadas (I49).
- No quedo ningun `QualityFinding` nuevo de `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` o `CODE_SMELL` sin justificar en la allowlist exacta, por lo que `blocked` es falso (I50).
- No se modificaron `QualityFinding`, `QualityPolicy`, `QualityGate`, `QualityAllowlistEntry`, artefactos, estado, aprobaciones ni journal; la comprobacion es read-only (I51).

## Scenario 2 - HALLAZGO NUEVO BLOQUEA EL MICROCICLO

- Use case: `E7-S1 Flujo de feedback temprano de calidad`
- Scenario: `S2 HALLAZGO NUEVO BLOQUEA EL MICROCICLO`

## Operation Contract: runEarlyQualityCheck(changedPaths)

### Operation

- `runEarlyQualityCheck(changedPaths)`

### Cross References

- Use case step(s): `scope S1` (corregir y repetir el microciclo cuando hay un hallazgo nuevo)
- SSD message(s): `S2 / Agente -> System: runEarlyQualityCheck(changedPaths)`

### Preconditions (optional)

- Al menos una linea cambiada del microciclo produce un `QualityFinding` nuevo no allowlistado.

### Postconditions

- La operacion devolvio `earlyQualityFindings(findings, blocked=true)` incluyendo el `QualityFinding` nuevo de uno de los cuatro tipos bloqueantes con independencia de su severidad (I50).
- El microciclo no avanzo mientras existia un hallazgo nuevo bloqueante; una repeticion tras corregir o allowlistar exactamente el hallazgo devuelve `blocked=false` o el hallazgo ya no aparece (I50).
- La comprobacion no muto codigo fuente, `QualityAllowlistEntry`, estado, aprobaciones, artefactos ni journal; el agente aplica la correccion fuera de la operacion (I51).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (analysis is read-only)
- [x] Traceability to support scope and SSD is explicit
