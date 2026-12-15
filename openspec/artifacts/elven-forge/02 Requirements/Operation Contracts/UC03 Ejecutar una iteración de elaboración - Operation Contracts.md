# UC03 Ejecutar una iteración de elaboración - Operation Contracts

- [Use Case](../use-cases/UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md)
- [SSD](../SSDs/SSD%20UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md)

Contratos de las operaciones propias de UC03: `startIteration` y `closeIteration`. Las operaciones
`validateArtifact`, `approveStep` y `persistStep` que el SSD reutiliza por include tienen su contrato
unico en UC10, UC06 y UC11 respectivamente; aqui no se duplican.

## Scenario 1 - FLUJO PRINCIPAL DE LA ITERACIÓN

- Use case: `UC03 Ejecutar una iteración de elaboración`
- Scenario: `Main Success Scenario`

## Operation Contract: startIteration(domain)

### Operation

- `startIteration(domain)`

### Cross References

- Use case step(s): `1, 2`
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: startIteration(domain)`

### Preconditions (optional)

- El `Domain` esta registrado en el router y su directorio resolvio (I9).
- No hay otra `Iteration` en estado `in_progress` para el `Domain` (I7).

### Postconditions

- Se creo una nueva `Iteration` con identificador `E<n>` asociada a la `Phase` elaboration y al `Domain`; su `status` paso a `in_progress` (I7).
- La `Iteration` quedo registrada en el `Ledger` con estado `in_progress`, fiabilidad `open` y sin inclusion en la media (I8).
- `resolveCurrentStep` dejo como paso actual el primer `Step` pendiente del alcance; el resultado devolvio `currentStep(step, contract)` (I6).
- No se creo ni modifico ningun `Artifact`.

## Operation Contract: closeIteration(domain)

### Operation

- `closeIteration(domain)`

### Cross References

- Use case step(s): `7, 8`
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: closeIteration(domain)`

### Preconditions (optional)

- Todos los `Step` del alcance de la `Iteration` estan en `approved_steps` (I3).
- Todo `Artifact` aprobado de la `Iteration` esta en estado `persisted` (I12).

### Postconditions

- `recordHistoryAndAudit` creo las nuevas `JournalEntry` de cierre asociadas a la `Iteration` (I13, I14).
- El registro de la `Iteration` en el `Ledger` se actualizo: `status` paso a closed, con fechas reales, fiabilidad y dias efectivos; queda fuera de reapertura (I8).
- La `Iteration` paso de `in_progress` a `completed` y no se reabre (I7, I8).
- El resultado devolvio `iterationSummary(approvedSteps, evidence)`.
- Ningun `Artifact` cambio de estado en esta operacion.

## Validation Checklist

- [x] Operations come from SSD system events (startIteration, closeIteration); included operations reference their owning contract instead of duplicating it
- [x] Single scenario scope
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update)
- [x] Traceability to Use Case and SSD is explicit
