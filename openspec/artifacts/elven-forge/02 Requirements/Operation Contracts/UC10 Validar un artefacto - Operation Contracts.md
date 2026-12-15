# UC10 Validar un artefacto - Operation Contracts

- [Use Case](../use-cases/UC10%20Validar%20un%20artefacto.md)
- [SSD](../SSDs/SSD%20UC10%20Validar%20un%20artefacto.md)

Contrato de la operacion `validateArtifact` en sus dos escenarios. La validacion es una operacion de
solo lectura sobre el estado: no persiste artefactos ni modifica atributos.

## Scenario 1 - VALIDACIÓN CONFORME

- Use case: `UC10 Validar un artefacto`
- Scenario: `Main Success Scenario`

## Operation Contract: validateArtifact(step, artifact)

### Operation

- `validateArtifact(step, artifact)`

### Cross References

- Use case step(s): `1, 2, 3, 4`
- SSD message(s): `Scenario 1 / Agente (driver) -> System: validateArtifact(step, artifact)`

### Preconditions (optional)

- Existe un `Step` en curso en el estado del `Domain`.
- `artifact` esta declarado en el estado del `Domain` para ese `Step`.

### Postconditions

- El `Artifact` se localizo desde el estado con la ruta del `Schema` activo, sin rutas hardcodeadas (I11, I17).
- Se evaluaron todos los `Check` declarados para el `Step` y los vinculados al `ArtifactDefinition`; ninguno se salto en silencio (I19).
- El resultado devuelto fue `validationResult(noErrors, warnings)`: `errors` vacio y avisos separados; el artefacto puede pedir gate (I18).
- Ningun atributo del `Artifact`, del `Step` ni de la `Iteration` cambio de valor.

## Scenario 2 - VALIDACIÓN CON INCUMPLIMIENTOS

- Use case: `UC10 Validar un artefacto`
- Scenario: `Extension del paso 4 con repeticion del paso 5`

## Operation Contract: validateArtifact(step, artifact)

### Operation

- `validateArtifact(step, artifact)`

### Cross References

- Use case step(s): `4, 5`
- SSD message(s): `Scenario 2 / Agente (driver) -> System: validateArtifact(step, artifact)` y `Agente (driver) -> System: validateArtifact(step, correctedArtifact)`

### Preconditions (optional)

- Al menos un `Check` declarado para el `Step` no se cumple sobre el `Artifact` (I18).

### Postconditions

- Cada `Check` declarado incumplido produjo una entrada en `errors` del `validationResult(errors, warnings)`; ninguno de ellos se reporto como aviso (I18).
- La repeticion con el `correctedArtifact` re-evaluo los mismos `Check` y devolvio `noErrors`; la operacion no modifico ningun atributo del `Artifact`, del `Step` ni de la `Iteration` (I19).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope (each contract section is tied to one scenario)
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (read-only: no state change)
- [x] Traceability to Use Case and SSD is explicit
