# TB2 — Sprint 4

El [informe principal](../../README.md#524-sprint-4--tb2) documenta el objetivo del sprint, el backlog, los productos, las pruebas y la revisión del incremento 0.5.0.

- [Arquitectura y contratos](architecture-and-contracts.md).
- [Cobertura de requisitos](requirements-coverage.csv).
- [Sprint Backlog 4](../../assets/annexes/sprint4-backlog.csv).
## Evidencias por entorno

| Alcance | Evidencia |
| --- | --- |
| Candidato técnico en un entorno aislado | [Integración con PostgreSQL](../../assets/evidence/tb2/postgres-verification.json) y [pruebas de navegador](../../assets/evidence/tb2/browser-verification.json). |
| Versión publicada | [Recibo de publicación](../../assets/evidence/tb2/deployment.json) y [comprobaciones públicas](../../assets/evidence/tb2/public-verification.json). |
| Publicación integrada del 30/11/2026 | [Despliegue 0.4.2](../../assets/evidence/tb2-publication-2026-11-30/deployment.json), [verificación pública](../../assets/evidence/tb2-publication-2026-11-30/public-verification.json), [cuentas](../../assets/evidence/tb2-publication-2026-11-30/account-verification.json) y [aceptación SMTP](../../assets/evidence/tb2-publication-2026-11-30/contact-verification.json). |
| Revisión de calidad | [Resumen técnico](../../assets/evidence/tb2-quality/technical-verification.json), que indica las revisiones de código del entorno público y los resultados del candidato local. |

## Investigación y diseño

El incremento reutiliza las 18 tablas y los datos existentes. El equipo registró la [recepción SMTP y el restablecimiento](../../assets/evidence/tb2/smtp-verification.json); la consulta pública de `/api/capabilities` del 29 de noviembre devuelve `passwordRecovery: true` y `commercialContact: true`. La landing publicada está conectada al receptor comercial; la prueba autorizada del 30 de noviembre obtuvo `202` tras la aceptación SMTP. Las evidencias audiovisuales conservan el hito al que pertenecen, sin sustituir las grabaciones finales de TB2 por registros anteriores.

- [Investigación y decisiones](research-traceability.md).
- [Atributos de calidad](quality-attributes.md).
- [Validación: fuentes, minutos, hallazgos y comprobación posterior](validation-review.md).

- [Consolidado de validaciones: participantes e intervalos](validation-consolidation.csv).
- [Videos publicados de TB2](video-resources.md).

El cierre publica suscripciones simuladas y descarga PDF de términos. La [prueba pública](../../assets/evidence/final/public-verification.json) verifica ambos perfiles y el recorrido de pago; el [recibo de publicación](../../assets/evidence/final/deployment.json) identifica los archivos publicados.
