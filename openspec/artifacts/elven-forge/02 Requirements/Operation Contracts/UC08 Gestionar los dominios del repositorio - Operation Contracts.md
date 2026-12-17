# UC08 Gestionar los dominios del repositorio - Operation Contracts

- [Use Case](../use-cases/UC08%20Gestionar%20los%20dominios%20del%20repositorio.md)
- [SSD](../SSDs/SSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md)

Contratos de las operaciones propias de UC08: `registerDomain`, `listDomains`, `selectActiveDomain` y `resolveActiveDomain`. Las validaciones internas del SSD son responsabilidad del sistema, no operaciones de contrato.

## Scenario 1 - ALTA Y CONSULTA DE DOMINIO

- Use case: `UC08 Gestionar los dominios del repositorio`
- Scenario: `Main Success Scenario (alta y consulta)`

## Operation Contract: registerDomain(domain, configPath)

### Operation

- `registerDomain(domain, configPath)`

### Cross References

- Use case step(s): `1, 4` (alta de dominio y resolucion desde el router)
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: registerDomain(domain, configPath)`

### Preconditions (optional)

- El `Router` no contiene una entrada previa para el `Domain` indicado (I26).
- `configPath` apunta a una configuracion de dominio legible que declara un `Schema` activo existente (I27).

### Postconditions

- Se creo un nuevo `Domain` con `name=domain` y `configPath` y quedo asociado al `Router` como su unica entrada (I26).
- El `Domain` quedo asociado al `Schema` activo declarado en su configuracion; su directorio, estado, journal y raiz de artefactos se resolvieron desde el router (I9, I27).
- El resultado devolvio `domainRegistered(domain, statePath, journalDir, artifactsRoot)`.
- No se creo ni modifico ningun `Artifact` ni `Iteration`.

## Operation Contract: listDomains()

### Operation

- `listDomains()`

### Cross References

- Use case step(s): `3` (consulta de los dominios registrados)
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: listDomains()`

### Preconditions (optional)

- El `Router` existe en el repositorio y es legible (I9).

### Postconditions

- El resultado devolvio `registeredDomains(domains, activeDomain)` con un elemento por cada `Domain` registrado y el dominio activo cuando es unico (I26, I25).
- La operacion no creo ni modifico `Domain`, `Schema`, `Artifact`, `Iteration` ni `JournalEntry`.

## Scenario 2 - CAMBIO DE DOMINIO ACTIVO

- Use case: `UC08 Gestionar los dominios del repositorio`
- Scenario: `Main Success Scenario (cambio de dominio activo)`

## Operation Contract: selectActiveDomain(domain)

### Operation

- `selectActiveDomain(domain)`

### Cross References

- Use case step(s): `2, 4` (cambio del dominio activo y resolucion de rutas)
- SSD message(s): `Scenario 2 / Desarrollador (navigator) -> System: selectActiveDomain(domain)`

### Preconditions (optional)

- El `Domain` indicado esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I26, I27).
- La sesion o el repositorio no tiene un pin contrario para el mismo `Domain` (I25).

### Postconditions

- El `Domain` indicado quedo como dominio activo de la sesion o del repositorio; su `Schema` y `artifactsRoot` permanecieron sin cambios.
- El resultado devolvio `activeDomainChanged(domain, statePath, journalDir, artifactsRoot)` resolviendo estado, journal y raiz de artefactos desde el router (I9).
- No se movieron ni modificaron `Artifact`, `Iteration`, `JournalEntry` ni `Ledger`.

## Scenario 3 - CONFIGURACION DE DOMINIO INVALIDA

- Use case: `UC08 Gestionar los dominios del repositorio`
- Scenario: `Extension 1 (configuracion de dominio invalida)`

## Operation Contract: registerDomain(domain, configPath)

### Operation

- `registerDomain(domain, configPath)`

### Cross References

- Use case step(s): `1a` (alta con configuracion invalida)
- SSD message(s): `Scenario 3 / Desarrollador (navigator) -> System: registerDomain(domain, configPath)`

### Preconditions (optional)

- El `Router` no contiene una entrada previa para el `Domain` indicado (I26).

### Postconditions

- La operacion se rechazo con `invalidDomainConfig(configPath)` porque la configuracion no es legible o no declara un `Schema` activo existente (I27).
- No se creo ningun `Domain` ni entrada en el `Router`; si existia una entrada previa valida, permanecio sin cambios (I26).
- No se creo ni modifico `Artifact`, `Iteration`, `JournalEntry` ni `Ledger`.

## Scenario 4 - DOMINIO ACTIVO AMBIGUO

- Use case: `UC08 Gestionar los dominios del repositorio`
- Scenario: `Extension 2 (dominio activo ambiguo)`

## Operation Contract: resolveActiveDomain()

### Operation

- `resolveActiveDomain()`

### Cross References

- Use case step(s): `5` (exigir decir cual cuando hay mas de un dominio activo)
- SSD message(s): `Scenario 4 / Desarrollador (navigator) -> System: resolveActiveDomain()`

### Preconditions (optional)

- Existen dos o mas `Domain` registrados y activos sin una seleccion que los desambigue (I25).

### Postconditions

- La operacion devolvio `activeDomainRequired(registeredDomains)` con la lista de dominios registrados (I25).
- No se eligio ningun dominio activo por defecto; el estado, journal y artefactos de cada dominio permanecieron sin cambios.

## Scenario 5 - PIN DE SESION DESCONOCIDO

- Use case: `UC08 Gestionar los dominios del repositorio`
- Scenario: `Extension 3 (pin de sesion desconocido)`

## Operation Contract: resolveActiveDomain(sessionId)

### Operation

- `resolveActiveDomain(sessionId)`

### Cross References

- Use case step(s): `5a` (pin de sesion a dominio no registrado)
- SSD message(s): `Scenario 5 / Desarrollador (navigator) -> System: resolveActiveDomain(sessionId)`

### Preconditions (optional)

- Existe un `SessionBinding` para `sessionId` que apunta a un dominio no registrado en el `Router` (I25).

### Postconditions

- La operacion se rechazo con `unknownSessionBinding(sessionId)` sin fallback a otro dominio (I25).
- No se modifico el `SessionBinding`, el `Router` ni ningun `Domain`; no se resolvio estado ni journal alternativo.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
