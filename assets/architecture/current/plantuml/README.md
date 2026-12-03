# Diagramas de arquitectura y diseño

Las vistas describen la aplicación web de FríoTrack: landing estática, SPA Vue, API ASP.NET Core y PostgreSQL. C4 representa contexto, contenedores y componentes; UML presenta las clases C# y los módulos JavaScript; los diagramas relacionales muestran las tablas y sus restricciones.

Cada figura incluye una fuente PlantUML editable, una imagen SVG y una imagen PNG. Los identificadores, tipos y relaciones corresponden al código y al esquema de la versión documentada.

| Vista | SVG | PNG | Fuente editable |
| --- | --- | --- | --- |
| System context | [Ampliar](c4-context.svg) | [Imagen](c4-context.png) | [PlantUML](c4-context.puml) |
| Containers and configured connections | [Ampliar](c4-containers.svg) | [Imagen](c4-containers.png) | [PlantUML](c4-containers.puml) |
| REST API components | [Ampliar](c4-api-components.svg) | [Imagen](c4-api-components.png) | [PlantUML](c4-api-components.puml) |
| Vue Web Application components | [Ampliar](c4-spa-components.svg) | [Imagen](c4-spa-components.png) | [PlantUML](c4-spa-components.puml) |
| Landing Page components | [Ampliar](c4-landing-components.svg) | [Imagen](c4-landing-components.png) | [PlantUML](c4-landing-components.puml) |
| Shipment Management components | [Ampliar](c4-shipments-components.svg) | [Imagen](c4-shipments-components.png) | [PlantUML](c4-shipments-components.puml) |
| Monitoring and Telemetry components | [Ampliar](c4-monitoring-components.svg) | [Imagen](c4-monitoring-components.png) | [PlantUML](c4-monitoring-components.puml) |
| Fleet and Resources components | [Ampliar](c4-fleet-components.svg) | [Imagen](c4-fleet-components.png) | [PlantUML](c4-fleet-components.puml) |
| Alert and Reporting components | [Ampliar](c4-alerts-components.svg) | [Imagen](c4-alerts-components.png) | [PlantUML](c4-alerts-components.puml) |
| Subscriptions components | [Ampliar](c4-billing-components.svg) | [Imagen](c4-billing-components.png) | [PlantUML](c4-billing-components.puml) |
| Identity and Access Management components | [Ampliar](c4-iam-components.svg) | [Imagen](c4-iam-components.png) | [PlantUML](c4-iam-components.puml) |
| Shipment Management | C# domain model | [Ampliar](classes-shipments.svg) | [Imagen](classes-shipments.png) | [PlantUML](classes-shipments.puml) |
| Monitoring and Telemetry | C# domain model | [Ampliar](classes-monitoring.svg) | [Imagen](classes-monitoring.png) | [PlantUML](classes-monitoring.puml) |
| Fleet and Resources | C# domain model | [Ampliar](classes-fleet.svg) | [Imagen](classes-fleet.png) | [PlantUML](classes-fleet.puml) |
| Alert and Reporting | C# domain model | [Ampliar](classes-alerts.svg) | [Imagen](classes-alerts.png) | [PlantUML](classes-alerts.puml) |
| Identity and Access Management | C# domain model | [Ampliar](classes-iam.svg) | [Imagen](classes-iam.png) | [PlantUML](classes-iam.puml) |
| Subscriptions | C# domain model | [Ampliar](classes-billing.svg) | [Imagen](classes-billing.png) | [PlantUML](classes-billing.puml) |
| Subscription confirmation across layers | [Ampliar](classes-billing-services.svg) | [Imagen](classes-billing-services.png) | [PlantUML](classes-billing-services.puml) |
| Company accounts and recovery across layers | [Ampliar](classes-access-services.svg) | [Imagen](classes-access-services.png) | [PlantUML](classes-access-services.puml) |
| Vue access and checkout modules | [Ampliar](classes-web-gateway.svg) | [Imagen](classes-web-gateway.png) | [PlantUML](classes-web-gateway.puml) |
| Relational overview · Keys and foreign key relationships | [Ampliar](database-overview.svg) | [Imagen](database-overview.png) | [PlantUML](database-overview.puml) |
| Identity and Access Management | [Ampliar](database-iam.svg) | [Imagen](database-iam.png) | [PlantUML](database-iam.puml) |
| Shipment Management | [Ampliar](database-shipments.svg) | [Imagen](database-shipments.png) | [PlantUML](database-shipments.puml) |
| Monitoring and Telemetry | [Ampliar](database-monitoring.svg) | [Imagen](database-monitoring.png) | [PlantUML](database-monitoring.puml) |
| Fleet and Resource Management | [Ampliar](database-fleet.svg) | [Imagen](database-fleet.png) | [PlantUML](database-fleet.puml) |
| Alert and Reporting | [Ampliar](database-alerts.svg) | [Imagen](database-alerts.png) | [PlantUML](database-alerts.puml) |
| Subscriptions | [Ampliar](database-billing.svg) | [Imagen](database-billing.png) | [PlantUML](database-billing.puml) |

## Regeneración

Requiere Java y PlantUML 1.2026.2. Desde la raíz del repositorio:

```powershell
java '-Djava.awt.headless=true' -jar '<ruta-plantuml-1.2026.2.jar>' -charset UTF-8 -tsvg 'assets/architecture/current/plantuml/*.puml'
java '-Djava.awt.headless=true' -jar '<ruta-plantuml-1.2026.2.jar>' -charset UTF-8 -tpng 'assets/architecture/current/plantuml/*.puml'
python scripts/check-report.py
```

La [especificación y sus hashes](manifest.json) identifica los archivos y las revisiones de los tres productos. El [catálogo PostgreSQL](../database-schema.md) conserva columnas, nulabilidad, índices y reglas de referencia.

Notación: [C4](https://c4model.com/diagrams), [clases UML](https://plantuml.com/class-diagram) y [relaciones de ingeniería de información](https://plantuml.com/ie-diagram).
