# UC16 Publicar una versión del framework - Operation Contracts

- [Use Case](../use-cases/UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md)
- [SSD](../SSDs/SSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md)

Contratos de la operacion propia de UC16: `publishVersion`. `checkParity`, `verifyIterationClosed` y `tagRevision` son self-messages del sistema y no generan contratos separados.

## Scenario 1 - PUBLICACION DE UNA REVISION

- Use case: `UC16 Publicar una versión del framework`
- Scenario: `Main Success Scenario (publicacion de una revision)`

## Operation Contract: publishVersion(tag)

### Operation

- `publishVersion(tag)`

### Cross References

- Use case step(s): `brief` (paridad verde, iteracion cerrada con historial y revision etiquetada reproducible)
- SSD message(s): `Scenario 1 / Mantenedor -> System: publishVersion(tag)`

### Preconditions (optional)

- El `Domain` esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- La paridad desarrollado/distribuido esta verde (I21, I39) y la iteracion esta cerrada en el `Ledger` con su historial (I8, I45).
- `tag` no identifica todavia una `Publication` existente (I46).

### Postconditions

- La `Publication` del `tag` quedo registrada sobre la `MethodRevision` vigente y el resultado devolvio `versionPublished(tag, revision)` (I45, I46).
- La `ParityCheck` exigida quedo verde y la `Iteration` referenciada esta cerrada en el `Ledger` con su historial (I8, I39, I45).
- La etiqueta `tag` identifica una unica `MethodRevision` reproducible; ningun `Artifact` de dominio fue reescrito (I16, I40, I46).

## Scenario 2 - PARIDAD NO VERDE

- Use case: `UC16 Publicar una versión del framework`
- Scenario: `Extension 1 (paridad no verde)`

## Operation Contract: publishVersion(tag)

### Operation

- `publishVersion(tag)`

### Cross References

- Use case step(s): `brief` (la paridad entre lo desarrollado y lo distribuido no esta verde)
- SSD message(s): `Scenario 2 / Mantenedor -> System: publishVersion(tag)`

### Preconditions (optional)

- El `Domain` esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- La `ParityCheck` reporta errores de ausencia o contenido (I38, I39).

### Postconditions

- La operacion se rechazo con `publicationBlockedByParity(errors)` (I39, I45).
- No se creo `Publication` ni etiqueta de revision; no se movio ninguna etiqueta existente (I45, I46).
- No se modifico ningun `Artifact`, `Iteration` ni `Ledger` (I8, I45).

## Scenario 3 - ITERACION ABIERTA O SIN HISTORIAL

- Use case: `UC16 Publicar una versión del framework`
- Scenario: `Extension 2 (iteracion abierta o sin historial)`

## Operation Contract: publishVersion(tag)

### Operation

- `publishVersion(tag)`

### Cross References

- Use case step(s): `brief` (la iteracion no esta cerrada o carece del historial/ledger requerido)
- SSD message(s): `Scenario 3 / Mantenedor -> System: publishVersion(tag)`

### Preconditions (optional)

- El `Domain` esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- La iteracion no esta cerrada en el `Ledger` o falta su evidencia de historial (I8, I45).

### Postconditions

- La operacion se rechazo con `publicationBlockedByIteration(iteration, findings)` (I8, I45).
- No se creo `Publication` ni etiqueta de revision; no se declaro la revision como publicada (I45, I46).
- No se modifico ningun `Artifact`, `Iteration` ni `Ledger` (I8, I45).

## Scenario 4 - ETIQUETA YA EXISTENTE

- Use case: `UC16 Publicar una versión del framework`
- Scenario: `Extension 3 (etiqueta ya existente)`

## Operation Contract: publishVersion(tag)

### Operation

- `publishVersion(tag)`

### Cross References

- Use case step(s): `brief` (la etiqueta ya identifica una revision publicada)
- SSD message(s): `Scenario 4 / Mantenedor -> System: publishVersion(tag)`

### Preconditions (optional)

- El `Domain` esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- `tag` ya identifica una `Publication` existente (I46).

### Postconditions

- La operacion se rechazo con `publicationTagExists(tag)` (I46).
- No se reescribio ni movio la etiqueta ni la `Publication` existente (I45, I46).
- No se modifico ningun `Artifact`, `Iteration` ni `Ledger` (I8, I46).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
- [x] Postconditions cover parity, closed iteration and tag immutability (I8, I39, I45, I46)
