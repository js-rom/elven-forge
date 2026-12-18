# UC13 Portar el flujo a otro CLI

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Contribuidor usar el metodo en otra herramienta de agentes describiendo su superficie de comandos, skills y subagentes, registrando un adaptador y verificando que todos los pasos conservan el mismo contrato que el adaptador de referencia.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> Rechazada : adapterSurfaceIncomplete(cli, findings)
Solicitada --> SuperficieDescrita : comandos, skills y subagentes completos
SuperficieDescrita --> AdaptadorMapeado : Adapter del CLI
AdaptadorMapeado --> Rechazada : contractDivergence(adapter, findings)
AdaptadorMapeado --> Portable : PortabilityCheck conforme
Portable --> Registrado : adaptador registrado
Registrado --> [*] : flowPorted(cli, adapter, contractStatus)
Rechazada --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Contribuidor

## Stakeholders and Interests
- **Contribuidor:** incorporar un CLI nuevo sin reescribir el metodo.
- **Mantenedor:** que el contrato de los pasos sea independiente del CLI.
- **Agente:** ejecutar el metodo con adaptadores equivalentes.
- **Auditoria:** que la portabilidad quede comprobada y trazable.

## Preconditions
- El dominio esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- Existe un adaptador de referencia con el que comparar contratos.
- La superficie del CLI (comandos, skills y subagentes) se puede describir y mapear.

## Success guarantee
- Un `Adapter` para el CLI queda registrado con sus `Command`, `Skill` y `Subagent` mapeados (I23, I24).
- La `PortabilityCheck` verifica que cada `Step` se ejecuta con el mismo `Contract` que en el adaptador de referencia (I44).
- Una superficie incompleta o un contrato divergente se rechaza sin registrar el adaptador ni modificar contratos de paso, artefactos, aprobaciones o journal.
- La portabilidad queda comprobada antes de declarar el CLI soportado.

## Main Success Scenario
1. El Contribuidor proporciona el CLI y su superficie y solicita `portFlow(cli, surface)`.
2. El sistema describe la superficie del CLI y comprueba que incluye comandos, skills y subagentes.
3. El sistema mapea la superficie a un `Adapter` para el CLI.
4. El sistema ejecuta la `PortabilityCheck` comparando cada paso con el mismo contrato del adaptador de referencia.
5. Si la comprobacion es conforme, el sistema registra el adaptador para el CLI y devuelve `flowPorted(cli, adapter, contractStatus)`.

## Extensions (or Alternate flows)
- step 2a. La superficie del CLI esta incompleta:
    - step 1. El sistema rechaza con `adapterSurfaceIncomplete(cli, findings)`.
    - step 2. No se registra `Adapter`, `Command`, `Skill` ni `Subagent` y no se crea `PortabilityCheck`.
- step 4a. La `PortabilityCheck` detecta un contrato divergente respecto al adaptador de referencia:
    - step 1. El sistema devuelve `contractDivergence(adapter, findings)`.
    - step 2. El adaptador no se registra como portable y no se modifican los contratos de paso para acomodar el CLI.

## Special requirements
- Los adaptadores son la unica capa dependiente del CLI; no se cambian los contratos de paso por CLI (I23, I44).
- Una skill se describe con identidad y contenido portable; los subagentes y comandos se mapean de forma declarativa (I24).
- No se admite superficie incompleta ni contrato divergente; los rechazos no dejan cambios parciales (I44).

## Technology and Data Variations List
- Adaptadores declarativos por CLI (comandos, skills, subagentes); adaptador de referencia como baseline.
- Contratos de paso y manifiestos de flujo independientes del CLI.
- Scripts de portabilidad y comprobaciones con biblioteca estandar.

## Frequency of Occurrence
Cuando se incorpora un CLI o adaptador nuevo al metodo.

## Miscellaneous
- La portabilidad no copia ni modifica artefactos de dominio existentes.
- La comprobacion de contrato es el criterio de conformidad; no basta con listar comandos.
