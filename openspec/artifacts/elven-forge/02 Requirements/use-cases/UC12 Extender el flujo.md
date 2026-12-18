# UC12 Extender el flujo

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Contribuidor anadir al metodo un paso con su contrato, o una skill o rubrica, manteniendo alineados mapa legible, manifiesto de maquina, gates y schema activo.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> Validando : extendFlow(phase, extension)
Validando --> Rechazada : flowParityMismatch(findings)
Validando --> Rechazada : invalidStepContract(step, findings)
Validando --> Rechazada : skill o rubrica sin identidad valida
Validando --> Registrada : paridad y contrato validos
Registrada --> [*] : flowExtended(phase, parityStatus)
Rechazada --> [*] : flujo previo sin cambios
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Contribuidor

## Stakeholders and Interests
- **Contribuidor:** ampliar el metodo de forma declarativa y validada.
- **Mantenedor:** que las extensiones no rompan la coherencia entre mapa y manifiesto.
- **Agente:** recibir pasos y contratos completos y ejecutables.
- **Auditoria:** que la extension quede registrada de forma consistente y sin artefactos a medias.

## Preconditions
- La fase indicada tiene `FlowMap` y `FlowManifest` declarados y el `Schema` activo esta disponible (I15, I22, I36).
- La extension propone un `Step` con contrato y gates, o una `Skill`/`Rubric` con identidad declarada.
- Los pasos y artefactos existentes permanecen legibles y validos.

## Success guarantee
- Un paso nuevo queda asociado a la fase en `FlowMap` y `FlowManifest` con el mismo `stepId` y los mismos gates (I36).
- El contrato del paso nuevo tiene las seis secciones obligatorias y todos los artifact ids producidos existen en el `Schema` activo (I22, I37).
- Una `Skill` o `Rubric` nueva queda registrada con su identidad y asociada al paso o fase correspondiente (I20, I24).
- Si mapa y manifiesto no estan alineados o el contrato esta incompleto, la extension se rechaza sin cambios parciales ni artefactos ajenos modificados.

## Main Success Scenario
1. El Contribuidor propone `extendFlow(phase, extension)` con un nuevo paso y contrato o una nueva skill/rubrica.
2. El sistema valida la extension contra la fase, su `FlowMap` y su `FlowManifest`.
3. Si la extension es un paso, el sistema valida que su contrato tiene las secciones obligatorias y que los artifact ids producidos existen en el `Schema` activo.
4. Si la extension es una skill o rubrica, el sistema valida su identidad declarada y su asociacion al paso o fase.
5. El sistema comprueba la paridad entre mapa legible, manifiesto, gates y contrato.
6. El sistema registra la extension de forma coherente en el flujo activo y devuelve `flowExtended(phase, parityStatus)`.

## Extensions (or Alternate flows)
- step 5a. El mapa legible y el manifiesto de maquina no coinciden en pasos o gates:
    - step 1. El sistema rechaza la extension con `flowParityMismatch(findings)`.
    - step 2. No se modifica ningun paso, gate, artefacto ni entry de journal; la fase no queda ejecutable a medias.
- step 3a. El contrato del paso no tiene una seccion obligatoria o declara un artifact id ausente del schema:
    - step 1. El sistema rechaza la extension con `invalidStepContract(step, findings)`.
    - step 2. El paso no se asocia a la fase y el flujo previo permanece sin cambios.
- step 2a. La skill o rubrica no declara su identidad o no cumple el formato del schema:
    - step 1. El sistema rechaza la extension sin registrarla ni modificar el flujo existente.

## Special requirements
- La extension es declarativa: anadir un paso, check, skill o rubrica se hace en datos y manifiestos, no generando codigo (I36).
- Todo contrato de paso contiene las seis secciones obligatorias y referencia solo artifact ids existentes en el schema activo (I37, I22).
- Toda `Skill` declara name, description y version en front matter; las rubricas declaran criterios y pesos (I20, I24).
- Una extension rechazada no deja cambios parciales en `FlowMap`, `FlowManifest`, gates ni schema.

## Technology and Data Variations List
- `flows/elaboration.flow.yaml`, `construction.flow.yaml` y manifiestos de flujo; `steps/<phase>/` para contratos.
- Checks declarativos JSON; skills con front matter Markdown y rubricas en `rubrics/`.
- Schema activo YAML y templates del metodo; scripts de biblioteca estandar.

## Frequency of Occurrence
Cuando se anade o modifica un paso, skill, rubrica o regla del metodo.

## Miscellaneous
- La extension no modifica artefactos ya persistidos de dominios consumidores.
- La paridad entre mapa y manifiesto es parte de la validacion de la extension, no una comprobacion posterior opcional.
