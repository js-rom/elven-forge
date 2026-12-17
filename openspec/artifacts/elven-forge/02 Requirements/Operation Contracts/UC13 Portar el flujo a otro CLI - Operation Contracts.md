# UC13 Portar el flujo a otro CLI - Operation Contracts

- [Use Case](../use-cases/UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md)
- [SSD](../SSDs/SSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md)

Contratos de la operacion propia de UC13: `portFlow`. `describeCliSurface`, `mapSurfaceToAdapter` y `verifyAdapterContracts` son self-messages del sistema y no generan contratos separados.

## Scenario 1 - PORTAR EL FLUJO CON ADAPTADOR COMPLETO

- Use case: `UC13 Portar el flujo a otro CLI`
- Scenario: `Main Success Scenario (adaptador completo)`

## Operation Contract: portFlow(cli, surface)

### Operation

- `portFlow(cli, surface)`

### Cross References

- Use case step(s): `brief` (describir que ofrece el CLI, mapearlo a un adaptador y comprobar que los pasos se ejecutan con el mismo contrato que en el adaptador de referencia)
- SSD message(s): `Scenario 1 / Contribuidor -> System: portFlow(cli, surface)`

### Preconditions (optional)

- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- `surface` describe los comandos, skills y subagentes que ofrece el CLI, y existe un `Adapter` de referencia con sus `Contract` de paso (I23, I24, I44).

### Postconditions

- El `Adapter` del `cli` quedo registrado con sus `Command`, `Skill` y `Subagent` mapeados y el resultado devolvio `flowPorted(cli, adapter, contractStatus)` (I23, I24, I44).
- La `PortabilityCheck` quedo en verde: cada `Step` se ejecuta con el mismo `Contract` que en el adaptador de referencia (I23, I44).
- No se modifico ningun `Contract` de paso ni se creo o modifico ningun `Artifact`, `Approval` o `JournalEntry` (I22, I44).

## Scenario 2 - SUPERFICIE DEL CLI INCOMPLETA

- Use case: `UC13 Portar el flujo a otro CLI`
- Scenario: `Extension 1 (superficie del CLI incompleta)`

## Operation Contract: portFlow(cli, surface)

### Operation

- `portFlow(cli, surface)`

### Cross References

- Use case step(s): `brief` (el CLI no declara todos los comandos, skills o subagentes necesarios)
- SSD message(s): `Scenario 2 / Contribuidor -> System: portFlow(cli, surface)`

### Preconditions (optional)

- El `Domain` esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- `surface` no cubre todos los comandos, skills o subagentes requeridos por el CLI (I24, I44).

### Postconditions

- La operacion se rechazo con `adapterSurfaceIncomplete(cli, findings)` (I24, I44).
- No se registro `Adapter` ni `Command`, `Skill` o `Subagent` para el `cli`; no se creo `PortabilityCheck` (I24, I44).
- No se modifico ningun `Contract`, `Artifact`, `Approval` ni `JournalEntry` (I22, I44).

## Scenario 3 - CONTRATO DIVERGENTE RESPECTO AL ADAPTADOR DE REFERENCIA

- Use case: `UC13 Portar el flujo a otro CLI`
- Scenario: `Extension 2 (contrato divergente respecto al adaptador de referencia)`

## Operation Contract: portFlow(cli, surface)

### Operation

- `portFlow(cli, surface)`

### Cross References

- Use case step(s): `brief` (el adaptador destino no reproduce el mismo contrato de pasos que el adaptador de referencia)
- SSD message(s): `Scenario 3 / Contribuidor -> System: portFlow(cli, surface)`

### Preconditions (optional)

- El `Domain` esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- `surface` cubre la superficie del CLI y existe un `Adapter` de referencia con sus `Contract` de paso (I23, I24, I44).

### Postconditions

- La `PortabilityCheck` reporto hallazgos y la operacion devolvio `contractDivergence(adapter, findings)` (I23, I44).
- No se registro el `Adapter` como portable ni se modificaron los `Contract` de paso para acomodar el CLI (I23, I44).
- No se creo ni modifico ningun `Artifact`, `Approval` ni `JournalEntry` (I22, I44).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
- [x] Postconditions cover the adapter surface and contract checks (I23, I24, I44)
