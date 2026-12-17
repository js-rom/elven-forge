# UC02 Ejecutar la fase de inception - Operation Contracts

- [Use Case](../use-cases/UC02%20Ejecutar%20la%20fase%20de%20inception.md)
- [SSD](../SSDs/SSD%20UC02%20Ejecutar%20la%20fase%20de%20inception.md)

Contratos de las operaciones propias de UC02: `startInception`, `persistBatch` y `closeInception`. Las operaciones `approveStep` y `validateArtifact` se reutilizan por include y tienen su contrato unico en [UC06](../Operation%20Contracts/UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20Operation%20Contracts.md) y [UC10](../Operation%20Contracts/UC10%20Validar%20un%20artefacto%20-%20Operation%20Contracts.md); aqui no se duplican.

## Scenario 1 - FLUJO PRINCIPAL DE INCEPTION

- Use case: `UC02 Ejecutar la fase de inception`
- Scenario: `Main Success Scenario`

## Operation Contract: startInception(domain)

### Operation

- `startInception(domain)`

### Cross References

- Use case step(s): `1, 2` (arrancar la fase y proponer el primer paso)
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: startInception(domain)`

### Preconditions (optional)

- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- No hay otra `Iteration` en estado `in_progress` para el `Domain` (I7).

### Postconditions

- Se creo una nueva `Iteration` con identificador `I<n>` asociada a la `Phase` inception y al `Domain`; su `status` paso a `in_progress` (I7).
- La `Iteration` quedo registrada en el `Ledger` con estado `in_progress`, fiabilidad `open` y sin inclusion en la media (I8).
- `resolveCurrentStep` dejo como paso actual el primer `Step` pendiente del alcance de inception; el resultado devolvio `currentStep(step, contract)` (I6, I29).
- No se creo ni modifico ningun `Artifact`.

## Operation Contract: persistBatch(artifacts)

### Operation

- `persistBatch(artifacts)`

### Cross References

- Use case step(s): `6, 7` (persistir el lote y comprobar que todo esta guardado)
- SSD message(s): `Scenario 1 / Agente (driver) -> System: persistBatch(artifacts)`

### Preconditions (optional)

- Todos los `Artifact` de `artifacts` estan en estado `approved`; sus `Step` estan aprobados (I12).
- Cada `Artifact` de `artifacts` pertenece al `Schema` activo del `Domain` (I15, I17).

### Postconditions

- Cada `Artifact` de `artifacts` quedo asociado a su ruta resuelta `{artifacts_root}/{path}` del `Schema` activo con los placeholders sustituidos; su fichero existe en esa ruta (I10, I11, I17).
- Se creo una nueva `JournalEntry` de tipo `step-note` asociada a la `Iteration` con la evidencia y las rutas escritas (I13, I14).
- El atributo `status` de cada `Artifact` de `artifacts` cambio de `approved` a `persisted` (I12).
- `verifyBatch(approvedArtifacts, persistedArtifacts)` confirmo que todo artefacto aprobado quedo persistido; el resultado devolvio `batchPersisted(writtenPaths, batchComplete=true)` (I12).
- No cambio el estado de ningun `Artifact` ajeno a `artifacts`.

## Operation Contract: closeInception(domain)

### Operation

- `closeInception(domain)`

### Cross References

- Use case step(s): `8` (cerrar la fase con el relevo a elaboracion)
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: closeInception(domain)`

### Preconditions (optional)

- Todos los `Step` del alcance de la `Iteration` estan en `approved_steps` y todo `Artifact` aprobado esta en `persisted` (I3, I12, I28).
- `verifyBatch(approvedArtifacts, persistedArtifacts)` devolvio `batchComplete=true` (I28).
- La `Iteration` de inception esta en estado `in_progress` (I7).

### Postconditions

- Se creo la `JournalEntry` del relevo y quedo registrada la `Evidence` del handoff hacia la `Phase` elaboration (I13, I14, I28).
- El registro de la `Iteration` en el `Ledger` se actualizo a `status: closed` con fechas reales, fiabilidad y dias efectivos; queda fuera de reapertura (I8).
- La `Iteration` paso de `in_progress` a `completed` y no se reabre (I7, I8).
- El resultado devolvio `inceptionClosed(handoffContract)`; ningun `Artifact` cambio de estado en esta operacion (I28).

## Scenario 2 - GATE RECHAZADO

- Use case: `UC02 Ejecutar la fase de inception`
- Scenario: `Extension 1 (gate rechazado)`

Operacion reutilizada: `approveStep(token)`. Su contrato unico es de UC06 ([approveStep](../Operation%20Contracts/UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20Operation%20Contracts.md)); para este escenario aplica el resultado `invalidToken(expectedToken)` sin registrar aprobacion y sin avanzar el `Step` (I1, I2, I3).

## Scenario 3 - CHECK INCUMPLIDO

- Use case: `UC02 Ejecutar la fase de inception`
- Scenario: `Extension 2 (check incumplido)`

Operacion reutilizada: `validateArtifact(step, artifact)`. Su contrato unico es de UC10 ([validateArtifact](../Operation%20Contracts/UC10%20Validar%20un%20artefacto%20-%20Operation%20Contracts.md)); para este escenario aplica `validationResult(errors, warnings)` con errores bloqueantes y la revalidacion del artefacto corregido (I18, I19).

## Scenario 4 - LOTE DE PERSISTENCIA INCOMPLETO

- Use case: `UC02 Ejecutar la fase de inception`
- Scenario: `Extension 3 (lote de persistencia incompleto)`

## Operation Contract: persistBatch(artifacts)

### Operation

- `persistBatch(artifacts)`

### Cross References

- Use case step(s): `6a, 7a` (fallo de escritura en el lote)
- SSD message(s): `Scenario 4 / Agente (driver) -> System: persistBatch(artifacts)`

### Preconditions (optional)

- Todos los `Artifact` de `artifacts` estan en estado `approved`; sus `Step` estan aprobados (I12).

### Postconditions

- El `Artifact` afectado (`failedArtifact`) permanecio en estado `approved`; los demas `Artifact` escritos correctamente pasaron a `persisted` (I12).
- Se creo una nueva `JournalEntry` asociada a la `Iteration` cuyo resultado es `incompleteBatch` (I13, I14).
- `verifyBatch(approvedArtifacts, persistedArtifacts)` devolvio `incompleteBatch(pendingArtifacts)` con `batchComplete=false`, bloqueando `closeInception` mientras queden pendientes (I12, I28).
- Un reintento de `persistBatch(artifacts)` sobre `pendingArtifacts` solo escribe los que faltan.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update)
- [x] Traceability to Use Case and SSD is explicit
