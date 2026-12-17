# UC01 Iniciar un proyecto UP - Operation Contracts

- [Use Case](../use-cases/UC01%20Iniciar%20un%20proyecto%20UP.md)
- [SSD](../SSDs/SSD%20UC01%20Iniciar%20un%20proyecto%20UP.md)

Contrato de la operacion propia de UC01: `startProject`. Las detecciones, copia de seed y resolucion del primer paso son responsabilidad del sistema (self-messages del SSD).

## Scenario 1 - INICIO DE PROYECTO

- Use case: `UC01 Iniciar un proyecto UP`
- Scenario: `Main Success Scenario`

## Operation Contract: startProject(idea, context)

### Operation

- `startProject(idea, context)`

### Cross References

- Use case step(s): `1-6` (indicar idea y contexto, detectar stack, copiar seed, registrar dominio, estado inicial y primer paso visible)
- SSD message(s): `Scenario 1 / Desarrollador (navigator) -> System: startProject(idea, context)`

### Preconditions (optional)

- El `Domain` derivado del proyecto no tiene una entrada previa en el `Router` (I26).
- El seed del metodo esta disponible en el `Schema` activo y es legible (I21, I27).

### Postconditions

- Se registro un nuevo `Domain` en el `Router` con su `configPath` y su `Schema` activo, como unica entrada para ese dominio (I9, I15, I26, I27).
- El `Domain` quedo con `phase: inception`, `iteration: I1`, `status: in_progress` y el primer `Step` pendiente de la `Phase` inception (I7, I29).
- El `Schema` activo del `Domain` quedo copiado desde el seed del metodo en la version correspondiente al stack detectado; el stack detectado quedo registrado en la `Evidence` del arranque (I21, I29).
- `resolveFirstStep` dejo el primer `Step` pendiente como paso actual; el resultado devolvio `projectInitialized(domain, stack, currentStep)` (I6, I29).
- No se creo ningun `Artifact` de dominio antes de que el proyecto quedara inicializado.

## Scenario 2 - DOMINIO YA REGISTRADO

- Use case: `UC01 Iniciar un proyecto UP`
- Scenario: `Extension 1 (dominio ya registrado)`

## Operation Contract: startProject(idea, context)

### Operation

- `startProject(idea, context)`

### Cross References

- Use case step(s): `4a` (el dominio ya tiene entrada en el router)
- SSD message(s): `Scenario 2 / Desarrollador (navigator) -> System: startProject(idea, context)`

### Preconditions (optional)

- El `Domain` derivado del proyecto ya tiene una entrada en el `Router` (I26).

### Postconditions

- La operacion se rechazo con `domainAlreadyRegistered(domain)` (I26).
- No se creo ni modifico ninguna entrada del `Router`, ni el `Schema` ni el `Domain`; el seed y el estado existentes permanecieron intactos.
- No se ofrecio ningun `Step` como actual ni se creo ningun `Artifact`.

## Scenario 3 - STACK NO DETECTADO

- Use case: `UC01 Iniciar un proyecto UP`
- Scenario: `Extension 2 (stack no detectado)`

## Operation Contract: startProject(idea, context)

### Operation

- `startProject(idea, context)`

### Cross References

- Use case step(s): `2a` (no se identifica el stack del repositorio)
- SSD message(s): `Scenario 3 / Desarrollador (navigator) -> System: startProject(idea, context)`

### Preconditions (optional)

- El `Domain` derivado del proyecto no tiene una entrada previa en el `Router` (I26).

### Postconditions

- La operacion devolvio `stackUndetected(repository)` sin copiar el seed del metodo ni registrar el `Domain` (I27, I29).
- No se creo ninguna entrada en el `Router` y no se inicializo un estado inicial para el proyecto.
- No se creo ningun `Artifact` ni se ofrecio un `Step` como actual.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
