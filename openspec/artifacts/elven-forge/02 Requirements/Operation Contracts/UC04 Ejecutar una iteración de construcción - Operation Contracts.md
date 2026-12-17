# UC04 Ejecutar una iteración de construcción - Operation Contracts

- [Use Case](../use-cases/UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md)
- [SSD](../SSDs/SSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md)

Contratos de las operaciones propias de UC04: `startConstructionIteration`, `verifyConstructionStep` y `closeConstructionIteration`. Las postcondiciones que dependen del manifiesto o de los pasos de construccion quedan marcadas `TBD` mientras EP-005 siga abierto; `approveStep` se reutiliza de [UC06](../Operation%20Contracts/UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20Operation%20Contracts.md) y no se duplica aqui.

## Scenario 1 - FLUJO PLANIFICADO DE CONSTRUCCION (TBD)

- Use case: `UC04 Ejecutar una iteración de construcción`
- Scenario: `Main Success Scenario (flujo planificado, TBD por EP-005)`

## Operation Contract: startConstructionIteration(domain)

### Operation

- `startConstructionIteration(domain)`

### Cross References

- Use case step(s): `1` (iniciar la iteracion y proponer el paso de construccion) [TBD]
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: startConstructionIteration(domain)`

### Preconditions (optional)

- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- Existe la `Phase` construction con manifiesto y contratos de paso declarados (TBD por EP-005, I31).

### Postconditions

- `TBD (EP-005)`: la `Iteration` de construccion quedo asociada a la `Phase` construction y al `Domain`, con estado `in_progress`, y quedo registrada en el `Ledger` como abierta (I7, I8).
- `TBD (EP-005)`: `resolveCurrentStep` dejo como paso activo el primer `Step` declarado por el manifiesto de construccion y el resultado devolvio `currentStep(step, contract)` (I6, I30).
- No se creo ni modifico ningun `Artifact` en esta operacion.

## Operation Contract: verifyConstructionStep(step, evidence)

### Operation

- `verifyConstructionStep(step, evidence)`

### Cross References

- Use case step(s): `2, 3` (el Agente implementa y el sistema verifica el paso) [TBD]
- SSD message(s): `Scenario 1 / Agente (driver) -> System: verifyConstructionStep(step, evidence)`

### Preconditions (optional)

- `step` es el `Step` activo de la `Iteration` de construccion (I30).
- El contrato y los checks del `Step` de construccion estan declarados (TBD por EP-005).

### Postconditions

- `TBD (EP-005)`: la `Evidence` aportada por el Agente quedo asociada al `Step` y registrada en una `JournalEntry` de la `Iteration`.
- `TBD (EP-005)`: el resultado devolvio `verificationResult(errors, warnings)`; si habia errores, el `Step` permanecio pendiente y no se creo ninguna `Approval` (I3, I18).
- No se modifico `current_step` ni `approved_steps` en esta operacion.

Operacion reutilizada: `approveStep(token)`. Su contrato unico es [approveStep](../Operation%20Contracts/UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20Operation%20Contracts.md); para este escenario aplica el resultado `approvalResult(estado, nextStep)` y mueve el `Step` aprobado de `pending_steps` a `approved_steps` (I3, I4, I5). Las precondiciones especificas de construccion quedan `TBD` por EP-005.

## Operation Contract: closeConstructionIteration(domain)

### Operation

- `closeConstructionIteration(domain)`

### Cross References

- Use case step(s): `4, 5` (verificar la iteracion y cerrar el ciclo) [TBD]
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: closeConstructionIteration(domain)`

### Preconditions (optional)

- La `Iteration` de construccion del `Domain` esta en estado `in_progress` (I7).
- Todos los `Step` del alcance de la iteracion estan en `approved_steps` y su verificacion de iteracion esta declarada (TBD por EP-005).

### Postconditions

- `TBD (EP-005)`: la verificacion de la `Iteration` quedo registrada como `Evidence` en una `JournalEntry` de cierre (I13, I14).
- `TBD (EP-005)`: el registro de la `Iteration` en el `Ledger` paso a `closed` con fechas reales, fiabilidad y dias efectivos; la `Iteration` paso de `in_progress` a `completed` y no se reabre (I7, I8).
- `TBD (EP-005)`: el resultado devolvio `iterationClosed(summary)`; ningun `Artifact` cambio de estado en esta operacion.

## Scenario 2 - CONSTRUCCION NO DISPONIBLE EN V1

- Use case: `UC04 Ejecutar una iteración de construcción`
- Scenario: `Extension 1 (construccion no disponible en v1)`

## Operation Contract: startConstructionIteration(domain)

### Operation

- `startConstructionIteration(domain)`

### Cross References

- Use case step(s): `1a` (no existe manifiesto ni contratos de paso de construccion)
- SSD message(s): `Scenario 2 / Desarrollador (navigator) -> System: startConstructionIteration(domain)`

### Preconditions (optional)

- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- v1 no declara manifiesto ni contratos de paso para la `Phase` construction (I31, EP-005).

### Postconditions

- La operacion se rechazo con `constructionNotAvailable(phase)` (I31, EP-005).
- No se creo ni modifico `Iteration`, `Step`, `Gate`, `Approval` ni `Artifact`; no se ofrecio ningun `Step` como actual ni se cargo ningun contrato (I6, I30, I31).
- No se creo ninguna `JournalEntry` ni se registro evidencia de inicio de construccion.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
- [x] TBD markers are limited to the construction gap (EP-005, I31)
