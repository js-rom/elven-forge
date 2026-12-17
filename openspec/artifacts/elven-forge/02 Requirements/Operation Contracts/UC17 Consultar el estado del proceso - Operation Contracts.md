# UC17 Consultar el estado del proceso - Operation Contracts

- [Use Case](../use-cases/UC17%20Consultar%20el%20estado%20del%20proceso.md)
- [SSD](../SSDs/SSD%20UC17%20Consultar%20el%20estado%20del%20proceso.md)

Contratos de la operacion propia de UC17: `inspectProcessStatus`. `readProcessState`, `listOtherDomains` y `listActiveDomains` son self-messages del sistema y no generan contratos separados.

## Scenario 1 - CONSULTA DEL ESTADO DEL DOMINIO ACTIVO

- Use case: `UC17 Consultar el estado del proceso`
- Scenario: `Main Success Scenario (consulta del estado del dominio activo)`

## Operation Contract: inspectProcessStatus()

### Operation

- `inspectProcessStatus()`

### Cross References

- Use case step(s): `brief` (consultar el dominio activo y obtener fase, iteracion, paso en curso y artefactos pendientes)
- SSD message(s): `Scenario 1 / Responsable tecnico -> System: inspectProcessStatus()`

### Preconditions (optional)

- El `Domain` activo esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I26, I27).
- El `Domain` tiene estado y registros de artefactos consultables (I13, I47).

### Postconditions

- La consulta devolvio `processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)` con el dominio activo resuelto (I47).
- El estado incluye `phase`, `iteration`, `activeStep`, los `pendingSteps` y los artefactos pendientes del dominio activo, derivados de `StateDocument`/`Artifact` sin persistir una copia nueva (I30, I47).
- No se modifico estado, aprobaciones, artefactos ni journal; no se creo ninguna `JournalEntry` (I33, I47).

## Scenario 2 - VARIOS DOMINIOS ACTIVOS

- Use case: `UC17 Consultar el estado del proceso`
- Scenario: `Extension 1 (varios dominios activos)`

## Operation Contract: inspectProcessStatus()

### Operation

- `inspectProcessStatus()`

### Cross References

- Use case step(s): `brief` (si hay varios dominios, distinguir el activo de los demas)
- SSD message(s): `Scenario 2 / Responsable tecnico -> System: inspectProcessStatus()`

### Preconditions (optional)

- Hay varios `Domain` registrados y uno resuelto como activo por la precedencia de seleccion (I25, I26).

### Postconditions

- La consulta devolvio `processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)` y distinguio el dominio activo de los demas dominios registrados (I25, I47).
- Los demas dominios se listan sin leer ni modificar su estado, journal ni artefactos; la seleccion activa no cambia (I32, I47).
- No se modifico estado, aprobaciones, artefactos ni journal (I47).

## Scenario 3 - DOMINIO ACTIVO AMBIGUO

- Use case: `UC17 Consultar el estado del proceso`
- Scenario: `Extension 2 (dominio activo ambiguo)`

## Operation Contract: inspectProcessStatus()

### Operation

- `inspectProcessStatus()`

### Cross References

- Use case step(s): `brief` (no hay dominio activo resuelto cuando varios dominios estan registrados)
- SSD message(s): `Scenario 3 / Responsable tecnico -> System: inspectProcessStatus()`

### Preconditions (optional)

- Hay varios dominios registrados sin seleccion activa resoluble (I25).

### Postconditions

- La operacion se rechazo con `activeDomainRequired(registeredDomains)` sin elegir un dominio por su cuenta (I25, I47).
- No se leyo estado, journal ni artefactos de ningun dominio y no se cambio la seleccion activa (I25, I32, I47).
- No se creo ni modifico estado, aprobaciones, artefactos ni journal (I47).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
- [x] Postconditions cover read-only process status and domain distinction (I25, I30, I47)
