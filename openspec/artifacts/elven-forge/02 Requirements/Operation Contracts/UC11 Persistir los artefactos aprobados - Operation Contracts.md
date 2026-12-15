# UC11 Persistir los artefactos aprobados - Operation Contracts

- [Use Case](../use-cases/UC11%20Persistir%20los%20artefactos%20aprobados.md)
- [SSD](../SSDs/SSD%20UC11%20Persistir%20los%20artefactos%20aprobados.md)

Contratos de la operacion `persistStep` en sus cuatro escenarios. La operacion es responsabilidad del
sistema; el actor es el Agente (driver). Las postcondiciones usan el vocabulario del Domain Model
(Artifact, Step, Domain, Schema, JournalEntry, Iteration) y citan invariantes por id.

## Scenario 1 - PERSISTENCIA COMPLETA

- Use case: `UC11 Persistir los artefactos aprobados`
- Scenario: `Main Success Scenario`

## Operation Contract: persistStep(step, artifacts)

### Operation

- `persistStep(step, artifacts)`

### Cross References

- Use case step(s): `1, 2, 3, 4, 5, 6, 7, 8`
- SSD message(s): `Scenario 1 / Agente -> System: persistStep(step, artifacts)`

### Preconditions (optional)

- El `Step` (`step`) esta aprobado en el estado del `Domain`.
- `artifacts` es la lista de `Artifact` en estado `approved` producidos por el `Step`.

### Postconditions

- Cada `Artifact` de `artifacts` quedo asociado a la ruta resuelta `{artifacts_root}/{path}` del `Schema` activo con los placeholders sustituidos (I10, I11, I17).
- Cada `Artifact` de `artifacts` tiene su fichero en la ruta resuelta; si el fichero existia, se actualizo su contenido en lugar de reemplazarlo a ciegas (I12).
- Se creo una nueva `JournalEntry` de tipo `step-note` asociada a la `Iteration` y al `Step`, con la evidencia y las rutas escritas (I13, I14).
- El atributo `status` de cada `Artifact` de `artifacts` cambio de `approved` a `persisted` (I12).
- `verifyBatch` confirmo que todo `Artifact` aprobado del `Step` esta en estado `persisted`; el resultado devuelto tiene `batchComplete = true` (I12).
- No cambio el estado de ningun `Artifact` ajeno a `artifacts`.

## Scenario 2 - DOMINIO NO RESUELTO

- Use case: `UC11 Persistir los artefactos aprobados`
- Scenario: `Extension step 2a`

## Operation Contract: persistStep(step, artifacts)

### Operation

- `persistStep(step, artifacts)`

### Cross References

- Use case step(s): `2a`
- SSD message(s): `Scenario 2 / Agente -> System: persistStep(step, artifacts)`

### Preconditions (optional)

- El dominio indicado por el router no esta registrado o su configuracion no existe (I9).

### Postconditions

- La operacion se rechazo con `domainRejected(domainUnresolved)` (I9).
- No se creo ni modifico ningun `Artifact`, `JournalEntry` ni atributo del `Domain`.
- No se escribio ningun fichero.

## Scenario 3 - RUTA NO RESOLUBLE

- Use case: `UC11 Persistir los artefactos aprobados`
- Scenario: `Extension step 3a`

## Operation Contract: persistStep(step, artifacts)

### Operation

- `persistStep(step, artifacts)`

### Cross References

- Use case step(s): `3a`
- SSD message(s): `Scenario 3 / Agente -> System: persistStep(step, artifacts)`

### Preconditions (optional)

- Al menos un `Artifact` de `artifacts` tiene un placeholder sin valor para el paso (I11).

### Postconditions

- La operacion se rechazo con `unresolvableArtifact(artifact, missingPlaceholder)`; no se invento ninguna ruta (I11).
- Ningun `Artifact` cambio de estado y no se creo ninguna `JournalEntry`.

## Operation Contract: persistStep(step, artifacts, explicitFile)

### Operation

- `persistStep(step, artifacts, explicitFile)`

### Cross References

- Use case step(s): `3a` (repeticion con fichero explicito)
- SSD message(s): `Scenario 3 / Agente -> System: persistStep(step, artifacts, explicitFile)`

### Preconditions (optional)

- El Agente aporta `explicitFile` para el `Artifact` no resoluble (I11).

### Postconditions

- El `Artifact` no resoluble quedo asociado a la ruta de `explicitFile`; el resto de `Artifact` se resolvio como en Scenario 1 (I11, I12).
- Se creo una nueva `JournalEntry` asociada a la `Iteration` con la evidencia del paso y las rutas escritas (I13, I14).
- El atributo `status` de cada `Artifact` de `artifacts` cambio de `approved` a `persisted` (I12).

## Scenario 4 - LOTE INCOMPLETO

- Use case: `UC11 Persistir los artefactos aprobados`
- Scenario: `Extensions step 4a and 7a`

## Operation Contract: persistStep(step, artifacts)

### Operation

- `persistStep(step, artifacts)`

### Cross References

- Use case step(s): `4a, 5a, 7a`
- SSD message(s): `Scenario 4 / Agente -> System: persistStep(step, artifacts)`

### Preconditions (optional)

- La escritura de un `Artifact` falla por permisos o ruta invalida (I12).

### Postconditions

- El `Artifact` afectado (`failedArtifact`) permanecio en estado `approved`; los demas `Artifact` escritos correctamente pasaron a `persisted` (I12).
- Se creo una nueva `JournalEntry` asociada a la `Iteration` cuyo resultado es `incompleteBatch` (I13, I14).
- `verifyBatch` devolvio los `Artifact` pendientes (`pendingArtifacts`) y el resultado tiene `batchComplete = false`.
- Un reintento de `persistStep` sobre los `pendingArtifacts` solo escribe los que faltan.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope (each contract section is tied to one scenario)
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/associate)
- [x] Traceability to Use Case and SSD is explicit
