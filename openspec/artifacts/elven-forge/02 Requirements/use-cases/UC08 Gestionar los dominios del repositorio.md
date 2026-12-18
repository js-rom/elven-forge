# UC08 Gestionar los dominios del repositorio

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Desarrollador registrar dominios con su configuracion, consultar los registrados y seleccionar el dominio activo, garantizando que estado, journal y artefactos se resuelvan siempre desde el router del repositorio.

```plantuml
@startuml
[*] --> AltaSolicitada
AltaSolicitada --> Rechazada : invalidDomainConfig(configPath)
AltaSolicitada --> ConfigValidada : config y Schema activo validos
ConfigValidada --> Rechazada : dominio ya registrado
ConfigValidada --> Registrado : registerDomain y rutas resueltas
Registrado --> [*] : domainRegistered(...)
Registrado --> Listado : listDomains()
Listado --> Seleccionado : selectActiveDomain(domain)
Listado --> Rechazada : activeDomainRequired(registeredDomains)
Seleccionado --> [*] : activeDomainChanged(...)
Seleccionado --> Rechazada : unknownSessionBinding(sessionId)
Rechazada --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Desarrollador (navigator)

## Stakeholders and Interests
- **Desarrollador:** saber de que dominio habla el metodo y cambiar de dominio sin ambiguedad.
- **Agente:** resolver rutas, configuracion y estado del dominio correcto.
- **Mantenedor:** que el router tenga una unica entrada por dominio y no haya fallbacks silenciosos.
- **Auditoria:** que el alta, la lista y la seleccion activa sean deterministas y trazables.

## Preconditions
- El `Router` del repositorio existe o puede inicializarse con claridad.
- Para registrar un dominio, su `configPath` es legible y declara un `Schema` activo existente (I27).
- Para seleccionar o resolver, el dominio existe en el `Router` o la sesion tiene un pin valido.

## Success guarantee
- `registerDomain(domain, configPath)` crea una unica entrada con dominio, `configPath` y schema activo, y resuelve sus rutas de estado, journal y artefactos (I9, I26, I27).
- `listDomains()` devuelve cada dominio registrado y el dominio activo cuando es unico (I25, I26).
- `selectActiveDomain(domain)` fija el dominio activo y devuelve sus rutas resueltas sin modificar artefactos ni ledger.
- Una configuracion invalida, un dominio duplicado, un domino ambiguo o un pin desconocido se rechazan sin fallback ni cambios parciales.

## Main Success Scenario
1. El Desarrollador solicita registrar un dominio indicando su nombre y `configPath`.
2. El sistema valida que la configuracion es legible y declara un `Schema` activo existente (I27).
3. El sistema comprueba que no existe una entrada previa para ese dominio en el `Router` (I26).
4. El sistema registra la entrada del dominio con su `configPath` y resuelve `statePath`, `journalDir` y `artifactsRoot` desde el router (I9).
5. El sistema devuelve `domainRegistered(domain, statePath, journalDir, artifactsRoot)`.
6. El Desarrollador consulta los dominios registrados y obtiene el dominio activo cuando es unico.
7. Si lo necesita, el Desarrollador selecciona el dominio activo; el sistema valida la entrada y devuelve `activeDomainChanged(domain, statePath, journalDir, artifactsRoot)`.

## Extensions (or Alternate flows)
- step 2a. La configuracion no es legible o no declara un `Schema` activo existente:
    - step 1. El sistema devuelve `invalidDomainConfig(configPath)`.
    - step 2. No se crea ni modifica ninguna entrada en el `Router` ni ningun artefacto.
- step 3a. El dominio ya tiene una entrada en el `Router`:
    - step 1. El sistema rechaza el alta sin sobrescribir la entrada, el schema ni el estado existentes (I26).
- step 6a. Existen varios dominios activos y `resolveActiveDomain()` no tiene seleccion activa:
    - step 1. El sistema devuelve `activeDomainRequired(registeredDomains)` sin elegir uno por defecto.
    - step 2. No se lee ni modifica estado, journal ni artefactos de ningun dominio.
- step 7a. `resolveActiveDomain(sessionId)` encuentra un `SessionBinding` que apunta a un dominio no registrado:
    - step 1. El sistema rechaza con `unknownSessionBinding(sessionId)` sin fallback.
    - step 2. No se modifica el binding, el router ni ningun dominio.

## Special requirements
- Una unica entrada por dominio en el `Router`; nunca se resuelve un dominio ambiguo por defecto (I25, I26).
- La configuracion de dominio debe declarar un `Schema` activo existente; el directorio del dominio, estado, journal y raiz de artefactos se derivan del router (I9, I27).
- Las selecciones y rechazos son explicitos y no escriben artefactos de dominio ni alteran el journal.

## Technology and Data Variations List
- Router global `openspec/config.yaml` con `config_path` por dominio.
- Configuracion del dominio `openspec/artifacts/{domain}/config.yaml` con schema, `artifacts_root` y reglas.
- Pin de sesion en `.atl/sessions` o almacenamiento equivalente del adaptador.
- Estado YAML y rutas resueltas por scripts de biblioteca estandar.

## Frequency of Occurrence
Cuando se registra un dominio, se consultan los dominios disponibles o se cambia el dominio activo.

## Miscellaneous
- UC08 no crea iteraciones ni artefactos; solo registra, lista y selecciona dominios.
- La sustitucion de un dominio existente requiere una operacion explicita fuera de este flujo; no se hace por omision.
- Los dominios pueden vivir dentro de un submodulo del repositorio; el `configPath` resuelve esa ubicacion.
