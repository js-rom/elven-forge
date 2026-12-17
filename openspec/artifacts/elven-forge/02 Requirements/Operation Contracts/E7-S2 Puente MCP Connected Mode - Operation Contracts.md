# E7-S2 Puente MCP Connected Mode - Operation Contracts

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [SSD](../SSDs/SSD%20E7-S2%20Puente%20MCP%20Connected%20Mode.md)

Contratos de la operacion de soporte `requestLocalAnalysis`. Representa la consulta read-only al puente MCP/SonarQube for IDE.

## Scenario 1 - ANALISIS LOCAL DISPONIBLE

- Use case: `E7-S2 Puente MCP Connected Mode`
- Scenario: `S1 ANALISIS LOCAL DISPONIBLE`

## Operation Contract: requestLocalAnalysis(filePaths)

### Operation

- `requestLocalAnalysis(filePaths)`

### Cross References

- Use case step(s): `scope S2` (consultar hallazgos locales de los ficheros cambiados)
- SSD message(s): `S1 / Agente -> System: requestLocalAnalysis(filePaths)`

### Preconditions (optional)

- Existe un binding de Connected Mode activo contra SonarQube Community local y el MCP Server oficial esta disponible en stdio (I51).
- Los `filePaths` son rutas absolutas de ficheros existentes del workspace.

### Postconditions

- La operacion devolvio `localQualityFindings(findings)` con cada `QualityFinding` exponiendo regla, tipo, severidad, componente, linea y origen local (I51).
- Si no habia hallazgos locales, `findings` es vacio y no se interpreta como `QualityGate` de servidor superado; el gate final sigue siendo obligatorio (I51).
- No se modificaron estado, aprobaciones, artefactos, journal ni codigo fuente; la peticion es read-only (I51).

## Scenario 2 - PUENTE NO DISPONIBLE

- Use case: `E7-S2 Puente MCP Connected Mode`
- Scenario: `S2 PUENTE NO DISPONIBLE`

## Operation Contract: requestLocalAnalysis(filePaths)

### Operation

- `requestLocalAnalysis(filePaths)`

### Cross References

- Use case step(s): `scope S2` (fallback explicito cuando la extension o el puerto no responden)
- SSD message(s): `S2 / Agente -> System: requestLocalAnalysis(filePaths)`

### Preconditions (optional)

- No hay binding Connected Mode activo, la extension no esta disponible o `SONARQUBE_IDE_PORT` no responde.

### Postconditions

- La operacion devolvio `bridgeUnavailable(reason)`; no devolvio `localQualityFindings` ni registro un `PASS` (I51).
- La indisponibilidad se registra como evidencia de skip/warning para el paso, no como exito de calidad (I51).
- No se modificaron estado, aprobaciones, artefactos, journal ni codigo fuente; el gate final de servidor permanece obligatorio (I51).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (read-only and failure result)
- [x] Traceability to support scope and SSD is explicit
