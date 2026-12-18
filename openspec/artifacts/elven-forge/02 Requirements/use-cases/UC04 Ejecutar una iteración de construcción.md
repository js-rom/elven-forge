# UC04 Ejecutar una iteración de construcción

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Desarrollador ejecutar una iteracion de construccion `C#` sobre la arquitectura estabilizada en elaboracion, entregando un incremento desplegable con evidencia: el diseno delta, la implementacion y verificacion de un caso de uso fully dressed seleccionado (`S1`) y una tarea acotada de preparacion de despliegue o entorno (`D1`) del `Deployment Backlog`.

```plantuml
@startuml
[*] --> Iniciada
Iniciada --> Rechazada : constructionNotAvailable(phase)
Iniciada --> Planificada : manifiesto y contratos validos
Planificada --> Rechazada : UC seleccionado no fully dressed
Planificada --> EnDiseno : S1 fully dressed y D1 seleccionados
EnDiseno --> EnImplementacion : delta de diseno aprobado
EnImplementacion --> EnVerificacion : 14A-14C GREEN
EnVerificacion --> EnDespliegue : 14D D1 ejecutado
EnDespliegue --> VerificacionIteracion : OK 15
VerificacionIteracion --> EnImplementacion : NOT READY o hallazgos
VerificacionIteracion --> ListaParaCerrar : Overall READY y D1 resuelta
ListaParaCerrar --> Cerrada : closeConstructionIteration(domain)
Cerrada --> [*] : incremento desplegable listo para Transicion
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
- **Desarrollador:** conducir la iteracion con pasos acotados y aprobaciones por gate.
- **Agente:** disponer del contrato del paso actual, de la arquitectura base y de la evidencia de ejecucion.
- **Mantenedor:** que la construccion sea un delta master-only controlado sobre la arquitectura de elaboracion.
- **Auditoria:** que verificacion de iteracion, Deployability (15), ledger e historial queden registrados.

## Preconditions
- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- La arquitectura base de elaboracion esta aprobada y persistida; no hay otra iteracion activa incompatible.
- La fase de construccion declara manifiesto y contratos de paso en `flows/construction.*`, `steps/construction/` y `skills/up-construction/SKILL.md` (I56, AD-029).
- Existe una cola de casos de uso fully dressed y un `Deployment Backlog` con al menos una tarea `D-xx` o justificacion aprobada para `N/A`.

## Success guarantee
- La iteracion `C#` se ejecuta como delta master-only sobre la arquitectura base, registra sus pasos aprobados y artefactos persistidos, y no crea carpetas de iteracion ni merge de deltas.
- El caso de uso `S1` queda disenado dentro de la iteracion (pasos 2-13 como delta), implementado y verificado con evidencia de aceptacion, TDD y calidad (I56, AD-029).
- La tarea `D1` (`D-xx`) del `Deployment Backlog` queda `done` o `n/a` con justificacion aprobada, con comandos y evidencia reales (I56).
- `Iteration Verification` (`OK 15`) incluye `Iteration Plan Coverage (14D)` con `S1` y `D1` `COVERED` o `DEFERRED` aprobada, y `Deployability (15)` con cada `D-xx` `DONE` o `DEFERRED`; solo entonces `Overall: READY`.
- La iteracion se cierra con ledger e historial de construccion actualizados y el incremento desplegable queda listo para Transicion; el cierre de fase (paso 19) no ocurre sin decision explicita (I8, I56).

## Main Success Scenario
1. El Desarrollador solicita iniciar la iteracion de construccion `C#` sobre la arquitectura base cerrada en elaboracion.
2. El sistema valida el manifiesto y los contratos de la fase, y resuelve el paso actual cargando solo su contrato (`OK 1` abre el plan `C#` con `S1` y `D1`).
3. El Agente planifica `S1` (un caso de uso fully dressed seleccionado o slice justificado) y `D1` (una tarea `D-xx` obligatoria del `Deployment Backlog`), con calibracion, alcance, estimacion, riesgos y criterios de salida.
4. El sistema propone el paso actual y el Agente diseña el delta del caso de uso `S1` como master-only sobre la arquitectura base (pasos 2-13: dominio, SSD/contratos, UI si aplica, analisis, logical view, transicion, DSD, UCR, data/JPA y SW Architecture delta).
5. El Agente implementa el slice mediante el pipeline de aceptacion (14A), TDD con codigo y pruebas (14B) y ejecucion de aceptacion GREEN (14C), conservando evidencia y gates de calidad aplicables.
6. El Agente ejecuta la tarea acotada `D1` (`D-xx`) de preparacion de despliegue o entorno (14D), actualiza `Deployment Backlog` y los artefactos de despliegue afectados, y registra comandos y evidencia reales.
7. El Desarrollador revisa el trabajo del paso y lo aprueba con el token de gate; el sistema normaliza el token, comprueba orden, registra la `Approval` y persiste los artefactos.
8. El sistema repite los pasos 4-7 hasta cubrir el plan `C#`, incluyendo la verificacion de iteracion (`OK 15`) con `Design Conformance`, `UI Conformance` (o `not applicable`), `Iteration Plan Coverage`, `Iteration Exit Criteria`, `Deployability (15)`, `Build Evidence` y `Verdict`.
9. El Desarrollador solicita el cierre de la iteracion; el sistema exige `Overall: READY`, con `S1` y `D1` `COVERED` y `D-xx` `DONE` o `DEFERRED` aprobada.
10. El sistema cierra `C#`, actualiza `Construction Iterations Ledger` e historial/flow audit, y deja el incremento desplegable listo para Transicion sin iniciar Transicion implicitamente.

## Extensions (or Alternate flows)
- step 2a. La fase de construccion no tiene manifiesto o contratos de paso declarados:
    - step 1. El sistema rechaza el inicio con `constructionNotAvailable(phase)` sin ofrecer ningun `Step` ni cargar contrato (I6, I30, I56).
    - step 2. No se crea `Iteration`, `Step`, `Gate`, `Approval` ni `Artifact`, y no se registra evidencia de inicio.
- step 3a. El caso de uso seleccionado no esta fully dressed:
    - step 1. El sistema se detiene y enruta a elaboracion para completar el fully dressed; no inventa requisitos (handoff Elaboration -> Construction).
    - step 2. No se abre alcance `S1` ni se disena el slice.
- step 5a. Un gate de calidad o una verificacion de slice detecta incumplimientos:
    - step 1. El paso permanece pendiente y el Agente corrige; no se solicita aprobacion con errores.
    - step 2. Si la politica de calidad es bloqueante, un hallazgo nuevo no allowlistado bloquea aunque sea `MINOR` o `INFO`; el puente caido se registra como skip/warning y nunca como PASS.
- step 5b. El alcance no tiene UI o no tiene datos/persistencia:
    - step 1. El paso correspondiente registra `skipped: no UI scope` o `skipped: no data scope` con justificacion aprobada, sin inventar artefactos.
- step 6a. La tarea `D1` no puede completarse:
    - step 1. El Agente registra el motivo y solicita aprobacion explicita de `DEFERRED` o `N/A` en el `Deployment Backlog`.
    - step 2. Sin esa aprobacion, `Deployability (15)` no puede declarar `DONE`/`DEFERRED` y `Overall: READY` no es posible.
- step 7a. El token de aprobacion es invalido, de otro paso o llega fuera de orden:
    - step 1. El sistema rechaza la aprobacion segun UC06; no se registra `Approval` y el paso permanece pendiente.
- step 9a. La verificacion de iteracion no es `READY` o falta una tarea de despliegue:
    - step 1. El sistema rechaza el cierre y mantiene la iteracion en `in_progress` con los hallazgos registrados.
    - step 2. Los hallazgos se enrutan al paso correspondiente (8, 9A, 9B, 14B, 14D o 15) sin declarar el incremento desplegable.
- step 10a. Se pretende cerrar la fase de construccion al cerrar la iteracion o sin decision explicita:
    - step 1. El sistema no cambia la fase ni inicia Transicion; el cierre de fase (paso 19) exige aprobacion explicita y handoff.

## Special requirements
- Cada iteracion de construccion planifica y verifica un unico caso de uso fully dressed `S1` y una unica tarea de despliegue/entorno `D1` como delta master-only sobre la arquitectura base (I56).
- La tabla `Deployability (15)` es obligatoria y bloquea el cierre si algun `D-xx` queda `MISSING`; solo `DONE` o `DEFERRED` aprobada permiten `READY` (I56).
- La construccion prepara y ensaya el despliegue; no ejecuta despliegue de produccion ni inicia Transicion de forma implicita.
- Aprobar, persistir y verificar son actos separados; los tokens se normalizan y el orden de gates es estricto (I3, I4, I5).
- Los checks y la politica de calidad no se omiten silenciosamente; errores y avisos se separan (I18, I19).
- La fuente de verdad es git en modo master-only; no hay carpetas de iteracion ni delta-merge (AD-025).

## Technology and Data Variations List
- Manifiesto, checks y contratos en `flows/construction.*`, `steps/construction/` y `steps/shared/`; skill en `skills/up-construction/SKILL.md` (I56, AD-029).
- Artefactos de diseno, codigo, pruebas y despliegue versionados en git; salidas de test, cobertura, calidad y evidencia en `05 Test/`.
- Estado YAML, `Construction Iterations Ledger.json`, historial y flow audit en `08 Project Management/`.
- `Deployment Backlog` y artefactos de despliegue en `06 Deployment/` y `09 Enviroment/`; scripts de biblioteca estandar y PlantUML/Markdown.
- Los SSD, Operation Contracts, DSD y UCR E3 de UC04 conservan textos historicos `TBD EP-005`; el flujo vigente esta en `flows/construction.*` y `steps/construction/` (AD-025, EP-005).

## Frequency of Occurrence
Una vez por cada iteracion de construccion `C#` del dominio.

## Miscellaneous
- La fase de construccion reutiliza el modelo de proceso, gates, ledger e historial de Elven-Forge; el cierre de una iteracion no cierra la fase ni inicia Transicion.
- La frontera `constructionNotAvailable` sigue siendo el rechazo explicito cuando falta manifiesto o contratos; con el flujo vigente implementado en C1 (AD-029, I56), UC04 deja de estar limitada a la frontera v1.
- Los textos `TBD EP-005` de UC04 en artefactos historicos E3 se preservan como deuda documental y no se reescriben en E9; el barrido los registra.
