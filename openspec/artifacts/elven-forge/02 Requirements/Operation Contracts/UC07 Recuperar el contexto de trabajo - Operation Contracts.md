# UC07 Recuperar el contexto de trabajo - Operation Contracts

- [Use Case](../use-cases/UC07%20Recuperar%20el%20contexto%20de%20trabajo.md)
- [SSD](../SSDs/SSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md)

Contratos de la operacion `recoverContext` en sus variantes de escenario: recuperacion completa, dominio activo ambiguo, pin de sesion desconocido e indice de journal ausente. Las extensiones se documentan como rechazo o reconstruccion derivada sin modificar la memoria del dominio (I32, I33, I35).

## Scenario 1 - RECUPERACION DEL CONTEXTO

- Use case: `UC07 Recuperar el contexto de trabajo`
- Scenario: `Main Success Scenario (recuperacion del contexto)`

## Operation Contract: recoverContext(domain)

### Operation

- `recoverContext(domain)`

### Cross References

- Use case step(s): `1-5` (leer router, resolver dominio activo, leer estado, leer ultimas entradas del journal y devolver donde se quedo el trabajo)
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: recoverContext(domain)`

### Preconditions (optional)

- El `Domain` indicado esta registrado en el `Router` y su `Schema` activo existe (I9, I26, I27).
- La sesion o el repositorio resuelve un unico dominio activo para ese `Domain` (I25, I32).

### Postconditions

- `resolveActiveDomain(domain)` resolvio el directorio del `Domain` desde el `Router` y el `SessionBinding` sin leer ningun otro dominio (I9, I25, I32).
- La operacion devolvio `workContext(domain, phase, iteration, activeStep, pendingSteps, approvedSteps, lastApprovals, lastEntries)` con el `Step` activo resuelto segun I30 y las ultimas dos `JournalEntry` de la `Iteration` (o todas si hay menos de dos) (I30, I34).
- No se modifico el `Domain`, su estado, `Approval`, `Artifact`, `JournalEntry` ni `Ledger`; la recuperacion fue de solo lectura (I33).
- El `ArtifactIndex` no fue requisito para devolver el contexto y no se modifico (I35).

## Scenario 2 - RECUPERACION CON DOMINIO AMBIGUO

- Use case: `UC07 Recuperar el contexto de trabajo`
- Scenario: `Extension 1 (dominio activo ambiguo)`

## Operation Contract: recoverContext()

### Operation

- `recoverContext()`

### Cross References

- Use case step(s): `1a` (varios dominios activos sin seleccion)
- SSD message(s): `Scenario 2 / Desarrollador (navigator) -> System: recoverContext()`

### Preconditions (optional)

- El `Router` contiene mas de un `Domain` en estado `in_progress` (I25, I26).
- La sesion no tiene un `SessionBinding` que resuelva un unico `Domain` (I25, I32).

### Postconditions

- La operacion devolvio `activeDomainRequired(registeredDomains)` con la lista de dominios registrados (I25).
- No se eligio ningun `Domain` activo por defecto ni se leyo el estado, `JournalEntry` o `ArtifactIndex` de ningun dominio (I25, I32, I33).
- No se modifico ningun `Domain`, `Approval`, `Artifact`, `JournalEntry` ni `Ledger`.

## Scenario 3 - RECUPERACION CON PIN DESCONOCIDO

- Use case: `UC07 Recuperar el contexto de trabajo`
- Scenario: `Extension 2 (pin de sesion desconocido)`

## Operation Contract: recoverContext(sessionId)

### Operation

- `recoverContext(sessionId)`

### Cross References

- Use case step(s): `1b` (el pin de sesion apunta a un dominio no registrado)
- SSD message(s): `Scenario 3 / Desarrollador (navigator) -> System: recoverContext(sessionId)`

### Preconditions (optional)

- El `SessionBinding` de `sessionId` apunta a un dominio no registrado en el `Router` (I25, I32).

### Postconditions

- La operacion se rechazo con `unknownSessionBinding(sessionId)` sin fallback a otro dominio (I25).
- No se leyo el estado, `JournalEntry` ni `ArtifactIndex` de ningun dominio, ni se resolvio un `Domain` alternativo (I32, I33).
- No se modifico `Router`, `SessionBinding`, `Domain` ni ninguna otra memoria del dominio.

## Scenario 4 - RECUPERACION CON INDICE DE JOURNAL AUSENTE

- Use case: `UC07 Recuperar el contexto de trabajo`
- Scenario: `Extension 3 (indice de journal ausente)`

## Operation Contract: recoverContext(domain)

### Operation

- `recoverContext(domain)`

### Cross References

- Use case step(s): `4a` (falta journal/{iteration}/index.json)
- SSD message(s): `Scenario 4 / Desarrollador (navigator) -> System: recoverContext(domain)`

### Preconditions (optional)

- El `Domain` indicado esta registrado en el `Router`, su `Schema` activo existe y su estado es legible (I9, I27).
- Falta `journal/{iteration}/index.json` o su contenido no es legible (I35).

### Postconditions

- `rebuildJournalIndex(iteration)` reconstruyo el `JournalIndex` desde el directorio del journal, o se leyo directamente el directorio, sin modificar las `JournalEntry` existentes (I14, I35).
- La recuperacion devolvio `workContext(domain, phase, iteration, activeStep, pendingSteps, approvedSteps, lastApprovals, lastEntries)` con las ultimas dos `JournalEntry` (o todas si hay menos) y el `Step` activo resuelto (I30, I34, I35).
- No se modifico el estado, `Approval`, `Artifact`, `JournalEntry` ni `Ledger`; el `ArtifactIndex` ausente no bloqueo la recuperacion y solo se regenera si un paso lo necesita (I33, I35).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (read-only returns, rejections and derived index rebuild)
- [x] Traceability to Use Case and SSD is explicit
