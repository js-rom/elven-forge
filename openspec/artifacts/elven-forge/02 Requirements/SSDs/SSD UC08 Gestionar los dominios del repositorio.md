# System Sequence Diagram - UC08 Gestionar los dominios del repositorio

[Use Case](../use-cases/UC08%20Gestionar%20los%20dominios%20del%20repositorio.md)

## Scenario 1 - ALTA Y CONSULTA DE DOMINIO

```plantuml
@startuml
title SSD - UC08 Gestionar los dominios del repositorio - S1 ALTA Y CONSULTA DE DOMINIO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: registerDomain(domain, configPath)
System -> System: validateDomainConfig(domain, configPath)
System -> System: registerRouterEntry(domain, configPath)
System -> System: resolveDomainPaths(domain)
System --> Dev: domainRegistered(domain, statePath, journalDir, artifactsRoot)

Dev -> System: listDomains()
System --> Dev: registeredDomains(domains, activeDomain)

note over System
El router guarda una entrada por dominio con su config_path (I26).
El dominio registrado declara el schema activo; sus rutas salen de el (I9, I27).
end note
@enduml
```

## Scenario 2 - CAMBIO DE DOMINIO ACTIVO

```plantuml
@startuml
title SSD - UC08 Gestionar los dominios del repositorio - S2 CAMBIO DE DOMINIO ACTIVO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: selectActiveDomain(domain)
System -> System: resolveDomainFromRouter(domain)
System -> System: resolveDomainPaths(domain)
System --> Dev: activeDomainChanged(domain, statePath, journalDir, artifactsRoot)

note over System
Resolver el dominio fija el estado, el journal y la raiz de artefactos
desde la entrada del router; no se mueven ficheros.
end note
@enduml
```

## Scenario 3 - CONFIGURACION DE DOMINIO INVALIDA

```plantuml
@startuml
title SSD - UC08 Gestionar los dominios del repositorio - S3 CONFIGURACION DE DOMINIO INVALIDA

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: registerDomain(domain, configPath)
System -> System: validateDomainConfig(domain, configPath)
System --> Dev: invalidDomainConfig(configPath)

note over System
Si el config_path no apunta a un config legible o falta el schema activo,
el dominio no se registra y no se modifica el router (I26, I27).
end note
@enduml
```

## Scenario 4 - DOMINIO ACTIVO AMBIGUO

```plantuml
@startuml
title SSD - UC08 Gestionar los dominios del repositorio - S4 DOMINIO ACTIVO AMBIGUO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: resolveActiveDomain()
System --> Dev: activeDomainRequired(registeredDomains)

note over System
Con mas de un dominio activo y sin seleccion explicita, el sistema exige decirlo;
no elige uno en silencio (I25).
end note
@enduml
```

## Scenario 5 - PIN DE SESION DESCONOCIDO

```plantuml
@startuml
title SSD - UC08 Gestionar los dominios del repositorio - S5 PIN DE SESION DESCONOCIDO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: resolveActiveDomain(sessionId)
System -> System: readSessionBinding(sessionId)
System --> Dev: unknownSessionBinding(sessionId)

note over System
Un pin de sesion que apunta a un dominio no registrado falla sin fallback
a otro dominio (I25).
end note
@enduml
```

## Traceability

- S1 ALTA Y CONSULTA DE DOMINIO: pasos del brief de UC08 (alta de dominio indicando donde vive su configuracion y consulta de los registrados).
- S2 CAMBIO DE DOMINIO ACTIVO: paso del brief de UC08 (cambio del dominio activo y resolucion de estado, journal y artefactos desde el router).
- S3 CONFIGURACION DE DOMINIO INVALIDA: extension del alta cuando el config_path o el schema activo no son validos.
- S4 DOMINIO ACTIVO AMBIGUO: extension de la resolucion cuando hay mas de un dominio activo sin seleccion.
- S5 PIN DE SESION DESCONOCIDO: extension de la resolucion cuando la sesion tiene un pin a un dominio no registrado.
- Notes:
  - `registerDomain`, `listDomains`, `selectActiveDomain` y `resolveActiveDomain` son los nombres estables para los Operation Contracts del paso 4.
  - `validateDomainConfig`, `registerRouterEntry`, `resolveDomainPaths`, `resolveDomainFromRouter` y `readSessionBinding` son responsabilidad del sistema (self-messages), no objetos internos de diseno.
  - Invariantes relevantes: I9, I15, I25, I26, I27.
