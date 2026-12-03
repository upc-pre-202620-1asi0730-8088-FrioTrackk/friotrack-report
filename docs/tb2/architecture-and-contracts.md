# Arquitectura y contratos del Sprint 4

El incremento mantiene los contenedores independientes de Landing Page, SPA, API ASP.NET Core y PostgreSQL. El adaptador HTTP de la SPA consume los recursos publicados por la API. El mapa interactivo utiliza OpenStreetMap bajo su atribución. Los datos de monitoreo siguen identificados como demostración.

## Conceptos aplicados

| Concepto de clase | Aplicación en FríoTrack |
| --- | --- |
| Bounded contexts | IAM agrupa acceso y recuperación; Monitoring recibe lecturas; Alert and Reporting consulta métricas, historial e informes. |
| Entidades, agregados y value objects | `UserAccount`, `Shipment`, `ShipmentMonitoring`, `Alert` y `ThermalRange` conservan estado, identidad e invariantes. |
| Separación por capas | Domain mantiene reglas; Application coordina casos de uso y define puertos; Infrastructure integra EF Core, SMTP y documentos; Interfaces expone recursos REST. |
| CQRS | `IAccountSecurityCommandService` e `IAccountAccessCommandService` separan modificaciones de `IAccountAccessQueryService` e `IOperationalQueryService` e `IShipmentQueryService`. |
| Controllers y recursos | Los controllers de cada contexto reciben recursos tipados, validan campos y devuelven los estados HTTP documentados. |
| Repository y unidad de trabajo | Los repositorios de agregados existentes y el `DbContext` coordinan persistencia; las operaciones de reserva y lotes confirman una transacción o la revierten. |
| Inyección de dependencias | Los controllers consumen contratos de aplicación; el composition root registra las implementaciones. |
| Integración externa mediante puertos | `IRecoveryMail` e `ICommercialContactMail` permiten configurar SMTP; `IReportDocumentRenderer` separa la representación del informe de su consulta autorizada. |
| EF Core y base relacional | El esquema publicado conserva 19 tablas y 33 claves foráneas. Las funciones de acceso reutilizan `password_reset_tokens` y sesiones; `subscription_orders` conserva las órdenes de suscripción con su periodo mensual o anual. |
| Pruebas y control de versiones | Casos de dominio, integración con PostgreSQL, navegador, GitFlow, Conventional Commits y versiones semánticas. |

Las guías Learning Center Platform y Study Guide proporcionadas en clase se utilizan como referencia de estructura. Los servicios, roles, recursos y reglas corresponden al transporte refrigerado de FríoTrack.

```mermaid
flowchart LR
  SPA["SPA Vue / PrimeVue"] -->|"HTTP + Bearer"| Controllers["Controllers REST por contexto"]
  Controllers --> Commands["Contratos de comandos IAM / Monitoring"]
  Controllers --> Queries["Contratos de consultas IAM / Reporting"]
  Commands --> Domain["Agregados y reglas del dominio"]
  Queries --> Projection["Proyecciones autorizadas por empresa y cliente"]
  Domain --> Persistence["Repositorios / EF Core / unidad de trabajo"]
  Projection --> Persistence
  Persistence --> PG[(PostgreSQL)]
  Commands --> MailPort["IRecoveryMail"]
  MailPort --> SMTP["Adaptador SMTP configurable"]
  Queries --> DocPort["IReportDocumentRenderer"]
  DocPort --> PDF["PDFsharp / fuente OFL"]
```

## Identidad y permisos

El Coordinador Logístico administra los recursos y accesos de su empresa. El Cliente de Carga consulta solo envíos asignados. Un cambio de rol o habilitación revoca sesiones. No se admite que el coordinador se bloquee a sí mismo ni que un cliente con envíos asignados cambie a coordinador. Las sesiones son opacas y se conservan mediante hashes; la recuperación no devuelve el token al solicitante HTTP.

```mermaid
classDiagram
  class UserAccount {
    +Id
    +OrganizationId
    +Role
    +Enabled
    +Update()
    +ChangePassword()
    +SetAccess()
  }
  class AuthSession {
    +TokenHash
    +UserId
    +ExpiresAt
  }
  class PasswordResetToken {
    +Id
    +UserId
    +TokenHash
    +ExpiresAt
    +UsedAt
  }
  UserAccount "1" --> "0..*" AuthSession : identifica
  UserAccount "1" --> "0..*" PasswordResetToken : recupera acceso
```

## Contratos incorporados

| Método | Recurso | Regla principal |
| --- | --- | --- |
| GET | `/api/analytics/monthly?month=YYYY-MM` | Proyección mensual de los envíos autorizados por su fecha de salida UTC. |
| GET | `/api/audit?month=YYYY-MM` | Historial sin duplicar acciones. Admite nombre de usuario `actor` e intervalo de hasta 366 días, con inicio incluido y fin excluido. |
| GET | `/api/analytics/quarterly?year=2026&quarter=4` | Indicadores de todos los envíos autorizados con salida en ese trimestre. |
| GET | `/api/shipments` | Filtros combinables `q`, `status`, `vehicleId`, `active`, `from` y `to`. |
| DELETE | `/api/vehicles/{id}`, `/api/drivers/{id}`, `/api/sensors/{id}` | Baja lógica idempotente; preserva historial y rechaza reservas activas. |
| POST | `/api/commercial-contacts` | Requiere `consent: true`. Devuelve 202 cuando el proveedor acepta la solicitud, 400 si falta consentimiento y 503 si el correo no está disponible. Límite de 3 solicitudes por minuto e IP. |
| GET | `/api/reports/monthly/pdf?month=YYYY-MM` | Resumen ejecutivo con periodo, rutas, lecturas y procedencia. |
| GET | `/api/reports/{id}/pdf` | Copia persistida de trazabilidad; aplica los permisos del envío. |
| POST | `/api/shipments/{id}/readings/batch` | 1–100 lecturas ordenadas; validación y confirmación atómica. |
| GET | `/api/accounts` | Solo el coordinador de la empresa; excluye credenciales. |
| POST | `/api/accounts` | Solo un coordinador crea clientes o coordinadores en su empresa. Devuelve `201` sin iniciar una sesión para la cuenta creada. |
| GET | `/api/accounts/{id}` | Consulta del recurso indicado en `Location`; requiere un coordinador de la misma empresa. |
| PUT | `/api/accounts/{id}/access` | Cambia rol o habilitación dentro de la empresa. Revoca las sesiones del afectado cuando cambia uno de esos valores. |
| POST | `/api/auth/forgot-password` | Solicitud genérica, sin revelar la existencia de la cuenta. |
| POST | `/api/auth/reset-password` | Token de un solo uso, 15 minutos y revocación de sesiones. |
| GET | `/api/capabilities` | Disponibilidad de funciones; no contiene secretos de configuración. |
| POST | `/api/auth/companies` | Registra una empresa independiente y su primer coordinador con una sesión; conserva la selección de plan y periodo. |
| GET | `/api/billing/plans` | Catálogo de planes, precios y medios disponibles. |
| POST | `/api/billing/orders` | Crea una orden para el coordinador de la empresa; calcula el importe del periodo desde el catálogo. |
| POST | `/api/billing/orders/{id}/confirmation` | Confirmación idempotente de la contratación; conserva importe y vigencia sin duplicar una orden aprobada. |
| GET | `/api/billing/orders` | Historial de órdenes de la empresa del coordinador. |

La especificación completa se consulta en [Scalar](https://friotrack-api-bce6db1b.azurewebsites.net/scalar/v1). El equipo registró la configuración del proveedor y el restablecimiento por correo; la prueba de entrega comercial se documenta por separado. La bitácora contiene eventos de los envíos autorizados. El intervalo explícito se expresa con `from` y `to`, por ejemplo desde `2026-10-01T00:00:00Z` hasta `2027-01-01T00:00:00Z`, y se usa cuando están presentes ambos parámetros. El trimestre agrega todas las lecturas registradas y evita promediar promedios mensuales redondeados. El reporte PDF ejecutivo corresponde al mes elegido. Las métricas conservan la procedencia de demostración.

## Cierre del modelo

La migración SubscriptionOrders incorpora la tabla `subscription_orders`, con referencias a la empresa y la cuenta creadora. El esquema actual conserva 19 tablas y 33 claves foráneas. La migración SubscriptionBillingPeriod incorpora la periodicidad de cada orden. Los importes proceden del catálogo del servidor y la confirmación conserva la vigencia de forma idempotente. La versión académica no realiza cargos; la constancia de suscripción es informativa y no tiene valor fiscal. Las [vistas vigentes](../../assets/architecture/current/README.md) describen la arquitectura y sus adaptadores.
