# UC12 Extender el flujo - Operation Contracts

- [Use Case](../use-cases/UC12%20Extender%20el%20flujo.md)
- [SSD](../SSDs/SSD%20UC12%20Extender%20el%20flujo.md)

Contratos de la operacion `extendFlow(phase, extension)` en sus cuatro resultados: alta de paso con contrato, alta de skill o rubrica, desalineacion entre FlowMap y FlowManifest y contrato de paso incompleto. Las extensiones se rechazan sin dejar el flujo ejecutable a medias.

## Scenario 1 - ALTA DE PASO CON CONTRATO

- Use case: `UC12 Extender el flujo`
- Scenario: `Main Success Scenario (alta de paso con contrato)`

## Operation Contract: extendFlow(phase, extension)

### Operation

- `extendFlow(phase, extension)`

### Cross References

- Use case step(s): `1-4` (declarar el paso con su contrato, actualizar mapa y manifiesto/gates y comprobar identificadores)
- SSD message(s): `Scenario 1 / Contribuidor -> System: extendFlow(phase, extension)`

### Preconditions (optional)

- La `Phase` indicada tiene `FlowMap` y `FlowManifest` declarados y el `Schema` activo esta disponible (I15, I22, I36).
- La `extension` declara un nuevo `Step` con su contrato completo y gates validos para la fase (I6, I37).

### Postconditions

- El nuevo `Step` quedo asociado a la `Phase` en el `FlowMap` y en el `FlowManifest` con el mismo `stepId` y los mismos `Gate` declarados (I36).
- El contrato del `Step` contiene las seis secciones obligatorias y todos los `ArtifactDefinition` que declara como producidos existen en el `Schema` activo (I22, I37).
- `checkFlowParity(phase)` devolvio paridad verde y la operacion devolvio `flowExtended(phase, parityStatus)`; la `Phase` quedo ejecutable (I36).
- No se modifico ningun `Artifact` ya persistido ni ningun `Step` ajeno a la extension.

## Scenario 2 - ALTA DE SKILL O RUBRICA

- Use case: `UC12 Extender el flujo`
- Scenario: `Alternate Flow (alta de skill o rubrica)`

## Operation Contract: extendFlow(phase, extension)

### Operation

- `extendFlow(phase, extension)`

### Cross References

- Use case step(s): `1-3` (anadir una skill o una rubrica y ajustar el manifiesto y los gates)
- SSD message(s): `Scenario 2 / Contribuidor -> System: extendFlow(phase, extension)`

### Preconditions (optional)

- La `Phase` indicada tiene `FlowMap` y `FlowManifest` declarados (I36).
- La `extension` declara una `Skill` o una `Rubric` nueva; la `Skill` declara name, description y version en front matter y la `Rubric` declara criteria y weight bajo el area de rubricas (I20, I24).

### Postconditions

- La `Skill` o `Rubric` quedo registrada en el flujo activo con su identidad declarada y asociada al `Step` o `Phase` correspondiente (I20, I24).
- `FlowMap` y `FlowManifest` siguen declarando los mismos step ids y gates, y `checkFlowParity(phase)` devolvio paridad verde (I36).
- La operacion devolvio `flowExtended(phase, parityStatus)`; ningun `Artifact` de dominio ni `Approval` cambio de estado.

## Scenario 3 - MAPA Y MANIFIESTO DESALINEADOS

- Use case: `UC12 Extender el flujo`
- Scenario: `Extension 1 (mapa y manifiesto desalineados)`

## Operation Contract: extendFlow(phase, extension)

### Operation

- `extendFlow(phase, extension)`

### Cross References

- Use case step(s): `2a` (el mapa legible y el manifiesto de maquina no declaran los mismos step ids o gates)
- SSD message(s): `Scenario 3 / Contribuidor -> System: extendFlow(phase, extension)`

### Preconditions (optional)

- La `Phase` indicada tiene `FlowMap` y `FlowManifest` (I36).
- La `extension` propone un `Step` o `Gate` que no coincide entre `FlowMap` y `FlowManifest` (I36).

### Postconditions

- La operacion se rechazo con `flowParityMismatch(findings)` enumerando los step ids o gates divergentes (I36).
- `FlowMap` y `FlowManifest` conservaron su contenido previo; no se creo ningun `Step` ni contrato nuevo (I6, I36).
- No se modifico ningun `Artifact`, `Gate`, `Approval` ni `JournalEntry`; la `Phase` no quedo ejecutable a medias.

## Scenario 4 - CONTRATO DE PASO INCOMPLETO

- Use case: `UC12 Extender el flujo`
- Scenario: `Extension 2 (contrato de paso incompleto)`

## Operation Contract: extendFlow(phase, extension)

### Operation

- `extendFlow(phase, extension)`

### Cross References

- Use case step(s): `1a, 3a` (falta una seccion del contrato o un artifact id producido no existe en el Schema)
- SSD message(s): `Scenario 4 / Contribuidor -> System: extendFlow(phase, extension)`

### Preconditions (optional)

- La `Phase` indicada tiene `FlowMap` y `FlowManifest` (I36).
- La `extension` declara un `Step` cuyo contrato falta una seccion obligatoria o produce un artifact id ausente del `Schema` activo (I22, I37).

### Postconditions

- La operacion se rechazo con `invalidStepContract(step, findings)` indicando las secciones ausentes o los artifact ids desconocidos (I37).
- El `Step` no quedo asociado a la `Phase`; `FlowMap`, `FlowManifest`, gates y contrato previo permanecieron sin cambios (I6, I36).
- No se creo ni modifico ningun `Artifact`, `Approval` ni `JournalEntry`.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
