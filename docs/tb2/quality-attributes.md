# Atributos de calidad y verificación

Los resultados corresponden al candidato técnico 0.4.1. Las comprobaciones locales no constituyen un SLA del servicio publicado ni una prueba de aceptación con usuarios.

| ID | Atributo y escenario | Comportamiento requerido | Evidencia |
| --- | --- | --- | --- |
| QA-01 | Autorización: un cliente o una empresa intenta acceder a registros ajenos. | Filtrar consultas y rechazar identificadores conocidos o comandos sin permiso. | [Integración PostgreSQL](../../assets/evidence/tb2-quality/postgres-verification.json): aislamiento, 401/403/404 y restricciones de cuentas. |
| QA-02 | Consistencia: dos coordinadores reservan el mismo recurso o un lote contiene una lectura inválida. | Aceptar una reserva compatible y confirmar o revertir el lote completo. | [Integración PostgreSQL](../../assets/evidence/tb2-quality/postgres-verification.json): reserva concurrente y reversión de lecturas, alertas e historial. |
| QA-03 | Confidencialidad: se cierra sesión o se cambia acceso o contraseña. | Revocar sesiones y no devolver hashes ni credenciales de infraestructura. | Revocación persistida, restablecimiento de un uso y consulta de cuentas. |
| QA-04 | Robustez: falta consentimiento o llega una solicitud de tamaño excesivo. | Rechazar antes de entregar correo; limitar el cuerpo a 64 KiB y evitar trazas internas en la respuesta. | 74 comprobaciones de integración; casos de consentimiento, 413 y cabeceras. |
| QA-05 | Usabilidad por perfil: el cliente revisa una alerta térmica o de señal. | Mostrar instrucciones compatibles con sus permisos, título de señal y ausencia de medición cuando no existe. | [Comprobaciones por perfil](../../assets/evidence/tb2-quality/browser-verification.json) y capturas de cliente [ES](../../assets/evidence/tb2-quality/alerts-cargo-client-es.png) y [EN](../../assets/evidence/tb2-quality/alerts-cargo-client-en.png). |
| QA-06 | Adaptabilidad e idioma: consultas en móvil, tableta o escritorio. | Mantener navegación y contenido accesibles sin desbordamiento horizontal; conservar ES/EN. | [Comprobaciones a 390, 768 y 1440 px](../../assets/evidence/tb2-quality/browser-verification.json). |
| QA-07 | Mantenibilidad: integrar una mejora entre productos. | Separar responsabilidades por contexto y capas, usar contratos, pruebas, ramas feature, PR e integración en develop/main. | Repositorios, CI y PR relacionados en Sprint 4. |
| QA-08 | Trazabilidad: se solicita un informe después de actualizar un envío. | Obtener la copia persistida autorizada con fechas, rangos, lecturas, incidencias y procedencia. | Snapshot inmutable, pruebas de contenido del informe y descarga PDF. |
| QA-09 | Privacidad: el visitante consulta condiciones antes del registro o contacto. | Explicar datos y terceros; permitir leer términos sin perder el formulario y exigir aceptación comercial. | [Registro de navegador](../../assets/evidence/tb2-quality/browser-verification.json) y capturas de privacidad [ES](../../assets/evidence/tb2-quality/privacy-es.png) y [EN](../../assets/evidence/tb2-quality/privacy-en.png). |
| QA-10 | Disponibilidad: el proveedor de correo está sin configurar o el hosting queda inactivo. | Informar indisponibilidad sin afirmar una entrega inexistente; conservar los procedimientos de recuperación. | Capabilities, respuestas 503 y configuración de despliegue. |

## Alcance de las comprobaciones

El [registro técnico](../../assets/evidence/tb2-quality/technical-verification.json), la [integración](../../assets/evidence/tb2-quality/postgres-verification.json), el [navegador](../../assets/evidence/tb2-quality/browser-verification.json) y la [revisión de diseño](../../assets/evidence/tb2-quality/design-verification.json) identifican el método y los casos ejecutados. Las capturas con datos de demostración acreditan presentación; no demuestran reducción de pérdidas ni frecuencia de dificultades entre usuarios.

La revisión no declara certificación WCAG, disponibilidad comercial garantizada ni validación de sensores físicos. La entrega externa de correo depende de las credenciales del proveedor del equipo.

## Integración de mejoras del 29 de noviembre

El [registro de verificación](../../assets/evidence/tb2-integration-2026-11-29/verification.json) identifica las revisiones de código probadas. Se ejecutaron 36 pruebas unitarias de API, 76 comprobaciones con PostgreSQL, 42 pruebas de frontend, 11 de las reglas de despliegue y 9 de la landing. La publicación local de ASP.NET Core y la compilación de producción de Vue finalizaron correctamente.

Las [24 comprobaciones de navegador](../../assets/evidence/tb2-integration-2026-11-29/browser-verification.json) incluyen conservación del formulario tras un error, foco de consentimiento y confirmación de contraseña, enlaces de recuperación inválidos, reintento de disponibilidad y consulta de métricas cuando falla la auditoría. La [verificación de diseño](../../assets/evidence/tb2-integration-2026-11-29/design-verification.json) comprueba el foco del formulario comercial en ambos idiomas. La [integración PostgreSQL](../../assets/evidence/tb2-integration-2026-11-29/postgres-verification.json) comprueba los contratos OpenAPI y el uso único del token de recuperación en minúsculas. Estos registros corresponden al entorno aislado de integración; la versión pública conserva su recibo de despliegue independiente.

## Alta de cuentas por organización

El [registro de integración](../../assets/evidence/tb2-account-integration-2026-11-29/verification.json) identifica las revisiones que incorporan el alta protegida de clientes y coordinadores. Se comprobaron la validación HTTP del formulario, el recurso devuelto en `Location`, la autorización por rol y empresa y la unicidad del correo ante dos altas concurrentes. La [suite PostgreSQL](../../assets/evidence/tb2-account-integration-2026-11-29/postgres-verification.json) completó 83 comprobaciones.

Las [pruebas de navegador](../../assets/evidence/tb2-account-integration-2026-11-29/browser-verification.json) comprueban que un doble envío genere una sola solicitud, que se conserven los cambios de acceso sin guardar y que el cliente creado aparezca al programar un envío sin recargar la aplicación. También verifican el acceso de un coordinador nuevo y el formulario en móvil, español e inglés. Estos resultados corresponden al candidato local; las respuestas públicas de disponibilidad se registran en la [comprobación del servicio publicado](../../assets/evidence/tb2/release-consistency.json).

## Comprobación del foco del formulario comercial

En el formulario de demostración, un envío válido lleva el foco a la confirmación. Al elegir enviar otro mensaje, el foco vuelve al primer campo. El [PR de la landing](https://github.com/upc-pre-202620-1asi0730-8088-FrioTrackk/friotrack-website/pull/15) registra la corrección y la comprobación con teclado en español e inglés. Las [pruebas de la rama](https://github.com/upc-pre-202620-1asi0730-8088-FrioTrackk/friotrack-website/actions/runs/46301578072) verifican el commit `36588f9`. La comprobación corresponde a la rama de revisión y al formulario en modo demostración.
