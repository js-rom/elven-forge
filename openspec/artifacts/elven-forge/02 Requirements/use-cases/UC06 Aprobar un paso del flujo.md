# UC06 Aprobar un paso del flujo

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Que el trabajo propuesto para un paso quede validado por el humano antes de que el proceso avance o se persista.

```plantuml
@startuml
[*] --> Propuesto
Propuesto --> EnRevision : el Desarrollador revisa
EnRevision --> Propuesto : pide cambios
EnRevision --> Aprobado : emite el token
Aprobado --> Registrado : token normalizado y ordenado
Registrado --> [*]
EnRevision --> Rechazado : token inválido o fuera de orden
Rechazado --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su método empaquetado.

## Level
User goal

## Primary actor
Desarrollador (navigator)

## Stakeholders and Interests
- **Desarrollador:** que lo aprobado sea exactamente lo que revisó.
- **Agente:** saber si puede seguir o debe refinar el mismo paso.
- **Mantenedor:** que el registro de aprobaciones sea fiable y consultable.
- **Auditoría:** que quede constancia de qué se aprobó, con qué token y en qué fecha.

## Preconditions
- Hay un paso en curso con su contrato cargado.
- Los artefactos del paso están redactados y, cuando aplica, validados.

## Success guarantee
- El paso consta en `approved_steps` y `last_approved_step` queda actualizado.
- La aprobación queda registrada con fase, paso, token canónico y fecha.
- Los artefactos del paso pasan a `approved`.
- Nada se persiste por el hecho de aprobar: la persistencia es posterior.

## Main Success Scenario
1. El Agente presenta al Desarrollador el trabajo del paso en curso.
2. El Desarrollador revisa el contenido y pide cambios si algo no le convence.
3. El Agente refina y vuelve a presentar; el Desarrollador repite hasta quedar conforme.
4. El Desarrollador emite el token de aprobación del paso.
5. El sistema normaliza el token a su forma canónica.
6. El sistema comprueba que el token corresponde al paso en curso y que no se adelanta ningún paso pendiente.
7. El sistema registra la aprobación con fase, paso, token y fecha.
8. El sistema mueve el paso a aprobados y deja el siguiente como actual.
9. El sistema informa del estado y del siguiente paso.

## Extensions (or Alternate flows)
- step 4a. El token no corresponde a ningún gate de la fase:
    - step 1. El sistema rechaza la aprobación e informa del token esperado.
    - step 2. El paso sigue pendiente y no se registra nada.
- step 4b. El token pertenece a un paso posterior al actual:
    - step 1. El sistema rechaza por orden e informa del paso que toca.
- step 6a. El paso ya estaba aprobado:
    - step 1. El sistema lo informa y no duplica la aprobación.
- step 7a. El registro de la aprobación no se puede escribir:
    - step 1. El sistema informa del fallo y no mueve el paso a aprobados.
- step 3a. El Desarrollador pide saltarse el gate:
    - step 1. El sistema exige confirmación explícita del salto antes de registrar nada.

## Special requirements
- Token canónico `OK <STEP>[.<SUBGATE>]`; se aceptan alias legacy sin renombrar al usuario.
- La aprobación incluye el hash del borrador cuando el paso persiste por paso; en modo lote queda a null.
- Aprobar no implica persistir.

## Technology and Data Variations List
- Gates declarados en JSON por fase; estado en YAML.
- Tokens normalizados por el mismo componente que los valida.

## Frequency of Occurrence
Una vez por paso aprobado.

## Miscellaneous
- Abierto: el vínculo aprobación ↔ artefacto persistido solo se comprueba cuando hay hash de borrador.
- Los subgates (paso 5 y 14B) permiten aprobar por partes; este caso no los despliega.
- Saltarse un gate es hoy una instrucción al agente, no una operación del sistema.
