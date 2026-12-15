# UC06 Aprobar un paso del flujo - Operation Contracts

- [Use Case](../use-cases/UC06%20Aprobar%20un%20paso%20del%20flujo.md)
- [SSD](../SSDs/SSD%20UC06%20Aprobar%20un%20paso%20del%20flujo.md)

Contratos de la operacion `approveStep` en sus cuatro escenarios. Los pasos 1-3 del caso (revision y
refinado entre Agente y Desarrollador) son conversacion fuera del sistema y no generan operacion.

## Scenario 1 - APROBACIÓN VÁLIDA

- Use case: `UC06 Aprobar un paso del flujo`
- Scenario: `Main Success Scenario`

## Operation Contract: approveStep(token)

### Operation

- `approveStep(token)`

### Cross References

- Use case step(s): `4, 5, 6, 7, 8, 9`
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: approveStep(token)`

### Preconditions (optional)

- Existe un `Step` actual en el estado del `Domain` (`current_step`).
- `token` corresponde a un `Gate` declarado para el `Step` actual en la fase vigente (I1).

### Postconditions

- El `token` quedo normalizado a su forma canonica `OK <STEP>[.<SUBGATE>]` sin renombrar lo escrito por el usuario (I2).
- Se creo una nueva `Approval` asociada al `Phase`, al `Step` actual y a su `Gate`, con `canonical`, `token`, `at` y los hashes `draft_hash` y `persisted_hash` cuando existen (I5).
- El `Step` actual quedo en `approved_steps` y `last_approved_step` cambio al id de ese `Step` (I3).
- El siguiente `Step` pendiente paso a ser el paso actual; `current_step` cambio al id de ese siguiente `Step` (I3).
- El resultado devuelto fue `approvalResult(estado, nextStep)` (I5).
- Ningun `Artifact` cambio de `status`: aprobar no persiste.

## Scenario 2 - TOKEN INVÁLIDO

- Use case: `UC06 Aprobar un paso del flujo`
- Scenario: `Extension step 4a`

## Operation Contract: approveStep(token)

### Operation

- `approveStep(token)`

### Cross References

- Use case step(s): `4a`
- SSD message(s): `Scenario 2 / Desarrollador (navigator) -> System: approveStep(token)`

### Preconditions (optional)

- `token` no corresponde a ningun `Gate` declarado de la fase (I1).

### Postconditions

- La operacion se rechazo con `invalidToken(expectedToken)` (I1, I2).
- No se creo ninguna `Approval`; `approved_steps`, `last_approved_step` y `current_step` conservaron su valor.

## Scenario 3 - TOKEN FUERA DE ORDEN

- Use case: `UC06 Aprobar un paso del flujo`
- Scenario: `Extension step 4b`

## Operation Contract: approveStep(token)

### Operation

- `approveStep(token)`

### Cross References

- Use case step(s): `4b`
- SSD message(s): `Scenario 3 / Desarrollador (navigator) -> System: approveStep(token)`

### Preconditions (optional)

- El `token` pertenece a un `Step` posterior al paso actual (I3).

### Postconditions

- La operacion se rechazo con `outOfOrder(expectedStep)` (I3).
- No se creo ninguna `Approval`; los atributos de avance del estado conservaron su valor.

## Scenario 4 - PASO YA APROBADO

- Use case: `UC06 Aprobar un paso del flujo`
- Scenario: `Extension step 6a`

## Operation Contract: approveStep(token)

### Operation

- `approveStep(token)`

### Cross References

- Use case step(s): `6a`
- SSD message(s): `Scenario 4 / Desarrollador (navigator) -> System: approveStep(token)`

### Preconditions (optional)

- El `Step` ya estaba en `approved_steps` para la misma `Phase` (I4).

### Postconditions

- La operacion devolvio `alreadyApproved(step)` (I4).
- No se creo una segunda `Approval` para el mismo `Phase` y `Step` (I4).
- El estado de pasos y aprobaciones quedo sin cambios.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope (each contract section is tied to one scenario)
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update)
- [x] Traceability to Use Case and SSD is explicit
