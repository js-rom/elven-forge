# UC04 Ejecutar una iteración de construcción

[Back to Use Case Model](../Use%20Case%20Model.md)

**Ejecutar una iteración de construcción:** El Desarrollador trabaja sobre la arquitectura estabilizada en elaboración. Cada iteración `C#` diseña el caso de uso fully dressed seleccionado (`S1`) como delta sobre esa arquitectura base y ejecuta una tarea acotada de preparación de despliegue/entorno (`D1`) desde el `Deployment Backlog`. El sistema propone el paso actual y carga solo su contrato; el Agente diseña, implementa, ejecuta y verifica con evidencia; el Desarrollador aprueba con el token del gate; la verificación de la iteración (`OK 15`, con la tabla `Deployability (15)`) cierra el ciclo y deja el incremento desplegable listo para Transición. La fase está implementada en `flows/construction.*`, `steps/construction/` y `skills/up-construction/SKILL.md` (AD-029, I56).
