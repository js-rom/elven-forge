# UC05 Ejecutar la transición - Operation Contracts

- [Use Case](../use-cases/UC05%20Ejecutar%20la%20transici%C3%B3n.md)
- [SSD](../SSDs/SSD%20UC05%20Ejecutar%20la%20transici%C3%B3n.md)

Contratos de las operaciones propias de UC05: `startTransition`, `verifyDeliveryStep` y `closeTransition`. Las postcondiciones que dependen del manifiesto o de los pasos de transicion quedan marcadas `TBD` mientras EP-005 siga abierto; `approveStep` se reutiliza de [UC06](../Operation%20Contracts/UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20Operation%20Contracts.md) y no se duplica aqui.

## Scenario 1 - TRANSICION NO DISPONIBLE EN V1

- Use case: `UC05 Ejecutar la transición`
- Scenario: `Extension 1 (transicion no disponible en v1)`

## Operation Contract: startTransition(domain)

### Operation

- `startTransition(domain)`

### Cross References

- Use case step(s): `1a` (no existe manifiesto ni contratos de paso de transicion)
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: startTransition(domain)`

### Preconditions (optional)

- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- v1 no declara manifiesto ni contratos de paso para la transicion (I42, EP-005).

### Postconditions

- La operacion se rechazo con `transitionNotAvailable(phase)` (I42, EP-005).
- No se creo ni modifico `Transition`, `DeliveryStep`, `DeliveryRecord`, `Gate`, `Approval` ni `Artifact`; no se ofrecio ningun `DeliveryStep` como actual ni se cargo ningun contrato (I6, I30, I42).
- No se creo ninguna `JournalEntry` ni se registro evidencia de inicio de transicion.

## Scenario 2 - FLUJO PLANIFICADO DE TRANSICION (TBD)

- Use case: `UC05 Ejecutar la transición`
- Scenario: `Main Success Scenario (flujo planificado, TBD por EP-005)`

## Operation Contract: startTransition(domain)

### Operation

- `startTransition(domain)`

### Cross References

- Use case step(s): `1` (iniciar la transicion y proponer el paso de entrega) [TBD]
- SSD message(s): `Scenario 2 / Desarrollador (navigator) -> System: startTransition(domain)`

### Preconditions (optional)

- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- Existe manifiesto y contrato de paso para la transicion (TBD por EP-005, I42).

### Postconditions

- `TBD (EP-005)`: la `Transition` del `Domain` quedo iniciada en estado `in_progress` y asociada a la `Phase` de transicion y al `Domain` (I7, I8, I42).
- `TBD (EP-005)`: quedo como activo el primer `DeliveryStep` declarado por el manifiesto de transicion y el resultado devolvio `currentDeliveryStep(step, contract)` (I6, I30, I42).
- No se creo ni modifico ningun `Artifact` en esta operacion.

## Operation Contract: verifyDeliveryStep(step, evidence)

### Operation

- `verifyDeliveryStep(step, evidence)`

### Cross References

- Use case step(s): `2, 3` (el Agente aporta evidencia y el sistema verifica el paso de entrega) [TBD]
- SSD message(s): `Scenario 2 / Agente (driver) -> System: verifyDeliveryStep(step, evidence)`

### Preconditions (optional)

- `step` es el `DeliveryStep` activo de la `Transition` (I30).
- El contrato y los checks del `DeliveryStep` estan declarados (TBD por EP-005, I42).

### Postconditions

- `TBD (EP-005)`: la `Evidence` aportada por el Agente quedo asociada al `DeliveryStep` y registrada en una `JournalEntry` de la iteracion (I13, I14, I43).
- `TBD (EP-005)`: el resultado devolvio `verificationResult(errors, warnings)`; si habia errores el `DeliveryStep` permanecio pendiente y no se creo ninguna `Approval` (I3, I18, I43).
- No se modifico `current_step` ni `approved_steps` en esta operacion.

Operacion reutilizada: `approveStep(token)`. Su contrato unico es [approveStep](../Operation%20Contracts/UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20Operation%20Contracts.md); para este escenario aplica el resultado `approvalResult(estado, nextStep)` y mueve el `DeliveryStep` aprobado de pendientes a aprobados (I3, I4, I5, I43). Las precondiciones especificas de transicion quedan `TBD` por EP-005.

## Operation Contract: closeTransition(domain)

### Operation

- `closeTransition(domain)`

### Cross References

- Use case step(s): `4, 5` (verificar la entrega y dejar constancia) [TBD]
- SSD message(s): `Scenario 2 / Desarrollador (navigator) -> System: closeTransition(domain)`

### Preconditions (optional)

- La `Transition` del `Domain` esta en estado `in_progress` (I7).
- Todos los `DeliveryStep` del alcance estan aprobados y la verificacion de entrega esta declarada (TBD por EP-005).

### Postconditions

- `TBD (EP-005)`: cada `DeliveryStep` de la transicion tiene su `Approval` y `Evidence` registradas y la verificacion de entrega quedo registrada como `Evidence` en una `JournalEntry` de cierre (I13, I14, I43).
- `TBD (EP-005)`: se creo el `DeliveryRecord` de lo entregado, la `Transition` paso a `completed` y el registro de la iteracion en el `Ledger` cerro con fechas reales, fiabilidad y dias efectivos sin reabrirse (I7, I8, I43).
- `TBD (EP-005)`: el resultado devolvio `deliveryRecorded(record)`; ningun `Artifact` cambio de estado en esta operacion.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
- [x] TBD markers are limited to the transition gap (EP-005, I42, I43)
