# Investigación, decisiones y requisitos

| Fuente existente | Necesidad o hallazgo registrado | Uso en el diseño | Límite de inferencia |
| --- | --- | --- | --- |
| Descubrimiento: Jari Hassan, capítulo 2.2.2. | Visibilidad de temperatura durante transporte e información repartida entre herramientas. | Persona de coordinador, consulta del envío y mapa. | Sus solicitudes de inventario no se consideran funciones implementadas de transporte. |
| Descubrimiento: Farit Santoyo, capítulo 2.2.2. | Fallas conocidas al llegar a destino, comunicación dispersa y necesidad de alertas. | H1, H2, H5 y H6; US01, US06, US33 y US35. | La opinión de utilidad no mide reducción de pérdidas. |
| Descubrimiento: Irma, Santiago y Carlos. | Conservación de alimentos, revisión manual y dificultad para organizar información. | Contexto de recepción de alimentos y lenguaje del cliente. | No demuestra representatividad de exportadores ni valida un sistema de inventario inexistente. |
| AV2-L01: Irma. | Reporte técnico y necesidad de un resumen fácil de consultar. | H3, H-01 y mejora del informe de trazabilidad. | Requiere nueva lectura autónoma para medir usabilidad. |
| AV2-C01 / AV2-C02. | Necesidad de información trazable y resumen de las incidencias. | Contexto de supervisión y revisión de operaciones. | Demostración guiada; no acredita ejecución autónoma de todas las tareas. |
| AV2-L02 / AV2-L03. | Interpretación centrada en inventario y vencimientos. | H-02: aclaración de alcance en landing y alertas. | Los comentarios se conservan sin reinterpretarlos como validación térmica del traslado. |
| Inspección de captura AV2-L01. | Instrucciones de registro visibles en una cuenta de cliente. | H-03: instrucciones por perfil y verificación ES/EN. | Un texto incorrecto no demuestra que la API permita ejecutar esa acción. |

## Comprobación del aprendizaje

Las personas son síntesis de diseño; sus nombres son ficticios. Los criterios de éxito del Lean UX Canvas son umbrales propuestos para sesiones futuras. Los resultados se registran con participante, rol, versión, tarea, ayuda, tiempo, respuesta y referencia al video. Las pruebas técnicas acreditan comportamiento del software y no reemplazan observaciones de usuarios.

Los resultados comerciales requieren seguimiento tras el lanzamiento. Ni la cifra nacional de pérdida de alimentos ni el uso de una demostración prueban reducción de mermas, satisfacción, adopción o retención.

## Sesiones de referencia para la validación TB2

La [revisión del 30/11/2026](validation-review.md) incorpora referencias temporales de las grabaciones de Farit e Irma y la comprobación técnica de las mejoras publicadas en API 0.4.2. El registro conserva la modalidad y la fecha de cada fuente.

Las cinco fichas del [registro AV2](../av2/validation-records.csv) orientan la repetición de tareas. Para acreditar una ejecución autónoma en TB2, registrar una nueva observación con la cuenta correspondiente al segmento, la versión y el minuto de la tarea.

| Sesión | Perfil o interacción registrados | Comprobación pendiente |
| --- | --- | --- |
| AV2-C01 | Un representante del coordinador vio un recorrido guiado con la cuenta de Cliente de Carga. | Programar y revisar un conflicto de reserva con cuenta de Coordinador Logístico. |
| AV2-C02 | Una representante del coordinador vio monitoreo, alertas e historial en una demostración guiada con su perfil. | Interpretar una alerta y explicar qué confirma la recuperación durante una tarea autónoma. |
| AV2-L01 | Una representante del cliente vio el flujo guiado en su perfil y comentó la legibilidad del reporte. | Encontrar el envío asignado y consultar el informe de trazabilidad de forma autónoma. |
| AV2-L02 | Un representante del cliente comentó la landing tras verla. | Identificar el alcance en la landing y consultar un envío propio en la aplicación. |
| AV2-L03 | El montaje incluyó un recorrido narrado con la cuenta de Coordinador Logístico. | Confirmar las responsabilidades de la persona en el segmento cliente antes de repetir el flujo con su cuenta. |

## Registro de una comprobación posterior

El [protocolo de tareas AV2](../av2/validation-protocol.md) distingue programación y conflicto de reserva (`C3` y `C4`) de consulta de condiciones, aviso e historial (`L3` a `L5`). Para repetir una tarea, conservar su objetivo y registrar la versión de landing, SPA y API y el perfil que se abrió. Si la persona recibe una indicación del moderador, anotar la ayuda junto al resultado de la tarea.

Relacionar cada observación con el código de ficha, tarea, minuto y versión corregida en el [formato de evaluación heurística](../av2/heuristics-template.md). Las capturas, pruebas y enlaces de un PR permiten comprobar qué se cambió. El registro de una nueva sesión permite comprobar si la persona completó la tarea y explicó el resultado por su cuenta.
