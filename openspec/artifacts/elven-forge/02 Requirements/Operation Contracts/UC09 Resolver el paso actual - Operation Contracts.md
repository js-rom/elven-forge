# UC09 Resolver el paso actual - Operation Contracts

- [Use Case](../use-cases/UC09%20Resolver%20el%20paso%20actual.md)
- [SSD](../SSDs/SSD%20UC09%20Resolver%20el%20paso%20actual.md)

Contratos de la operacion `resolveCurrentStep(state)` en sus tres resultados: paso actual pendiente, primer paso pendiente y ausencia de pasos pendientes. La operacion es de solo lectura sobre el estado del dominio (I30).

## Scenario 1 - PASO ACTUAL PENDIENTE

- Use case: `UC09 Resolver el paso actual`
- Scenario: `Main Success Scenario (paso actual pendiente)`

## Operation Contract: resolveCurrentStep(state)

### Operation

- `resolveCurrentStep(state)`

### Cross References

- Use case step(s): `1-3` (consultar el estado, comprobar el paso en curso y cargar solo su contrato)
- SSD message(s): `Scenario 1 / Agente (driver) -> System: resolveCurrentStep(state)`

### Preconditions (optional)

- El estado del `Domain` es legible y declara `current_step` y `pending_steps` (I30).
- `current_step` pertenece a `pending_steps` (I30).

### Postconditions

- La operacion devolvio `currentStep(step, contract)` con el `Step` de `current_step` como paso activo y solo el contrato de ese `Step` cargado (I6, I30).
- `current_step` permanecio sin cambios; no se movio ningun `Step` a `approved_steps` ni se creo ninguna `Approval` (I3, I30).
- No se creo ni modifico `Artifact`, `Iteration`, `JournalEntry` ni `Ledger`.

## Scenario 2 - PRIMER PASO PENDIENTE

- Use case: `UC09 Resolver el paso actual`
- Scenario: `Alternate Flow (primer paso pendiente)`

## Operation Contract: resolveCurrentStep(state)

### Operation

- `resolveCurrentStep(state)`

### Cross References

- Use case step(s): `2a` (current_step ya no esta pendiente; se toma el primero de la lista)
- SSD message(s): `Scenario 2 / Agente (driver) -> System: resolveCurrentStep(state)`

### Preconditions (optional)

- `current_step` no pertenece a `pending_steps` y `pending_steps` no esta vacio (I30).

### Postconditions

- La operacion devolvio `currentStep(step, contract)` con el primer `Step` de `pending_steps` como paso activo y solo el contrato de ese `Step` cargado (I6, I30).
- `current_step` y `approved_steps` permanecieron sin cambios; no se creo ninguna `Approval` (I3, I30).
- No se creo ni modifico `Artifact`, `Iteration`, `JournalEntry` ni `Ledger`.

## Scenario 3 - SIN PASOS PENDIENTES

- Use case: `UC09 Resolver el paso actual`
- Scenario: `Extension 1 (sin pasos pendientes)`

## Operation Contract: resolveCurrentStep(state)

### Operation

- `resolveCurrentStep(state)`

### Cross References

- Use case step(s): `2b` (pending_steps vacio; no hay paso activo)
- SSD message(s): `Scenario 3 / Agente (driver) -> System: resolveCurrentStep(state)`

### Preconditions (optional)

- `pending_steps` esta vacio (I30).

### Postconditions

- La operacion devolvio `noPendingStep(phase)` sin `Step` activo y sin cargar ningun contrato (I6, I30).
- No se modifico `current_step`, `approved_steps`, `Artifact`, `JournalEntry` ni `Ledger`; no se creo ninguna `Approval`.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (read-only results without state changes)
- [x] Traceability to Use Case and SSD is explicit
