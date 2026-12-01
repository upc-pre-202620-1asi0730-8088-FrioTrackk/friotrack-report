# Esquema relacional de FríoTrack

19 tablas y 33 claves foráneas. El catálogo identifica columnas y relaciones del esquema PostgreSQL.

## alerts

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| shipment_id | character varying(100) | NO |
| type | character varying(2000) | NO |
| reading | numeric | YES |
| trigger_reading_id | character varying(100) | YES |
| at | timestamp with time zone | NO |
| last_deviation_at | timestamp with time zone | NO |
| severity | character varying(2000) | NO |
| status | character varying(2000) | NO |
| resolved_at | timestamp with time zone | YES |
| recovery_reading_id | character varying(100) | YES |

## auth_sessions

| Columna | Tipo | Nullable |
| --- | --- | --- |
| token_hash | character varying(100) | NO |
| user_id | character varying(100) | NO |
| expires_at | timestamp with time zone | NO |

## corrective_actions

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| alert_id | character varying(100) | NO |
| actor_id | character varying(100) | NO |
| note | character varying(2000) | NO |
| notify_client | boolean | NO |
| at | timestamp with time zone | NO |

## drivers

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| organization_id | character varying(100) | NO |
| name | character varying(2000) | NO |
| license | character varying(2000) | NO |
| enabled | boolean | NO |

## fleet_allocations

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| shipment_id | character varying(100) | NO |
| vehicle_id | character varying(100) | NO |
| driver_id | character varying(100) | NO |
| from | timestamp with time zone | NO |
| until | timestamp with time zone | NO |
| status | character varying(2000) | NO |
| released_at | timestamp with time zone | YES |

## incidents

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| shipment_id | character varying(100) | NO |
| actor_id | character varying(100) | NO |
| note | character varying(2000) | NO |
| at | timestamp with time zone | NO |

## notifications

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| shipment_id | character varying(100) | NO |
| recipient_id | character varying(100) | NO |
| type | character varying(2000) | NO |
| at | timestamp with time zone | NO |
| read_at | timestamp with time zone | YES |

## organizations

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| name | character varying(2000) | NO |

## password_reset_tokens

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| user_id | character varying(100) | NO |
| token_hash | character varying(100) | NO |
| expires_at | timestamp with time zone | NO |
| used_at | timestamp with time zone | YES |

## position_reports

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| monitoring_id | character varying(100) | NO |
| reading_id | character varying(100) | NO |
| latitude | numeric | NO |
| longitude | numeric | NO |
| at | timestamp with time zone | NO |

## sensor_readings

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| monitoring_id | character varying(100) | NO |
| temperature | numeric | NO |
| humidity | numeric | NO |
| at | timestamp with time zone | NO |
| within_range | boolean | NO |
| is_demonstration | boolean | NO |

## sensors

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| organization_id | character varying(100) | NO |
| serial_code | character varying(2000) | NO |
| vehicle_id | character varying(100) | YES |
| enabled | boolean | NO |

## shipment_history

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| shipment_id | character varying(100) | NO |
| actor_id | character varying(100) | NO |
| action | character varying(2000) | NO |
| note | character varying(2000) | NO |
| at | timestamp with time zone | NO |

## shipment_monitorings

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| shipment_id | character varying(100) | NO |
| min_temp | numeric | NO |
| max_temp | numeric | NO |
| min_humidity | numeric | NO |
| max_humidity | numeric | NO |
| tolerance_minutes | integer | NO |
| max_silence_minutes | integer | NO |
| signal_status | character varying(2000) | NO |
| started_at | timestamp with time zone | NO |
| stopped_at | timestamp with time zone | YES |
| last_reading_at | timestamp with time zone | YES |

## shipments

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| organization_id | character varying(100) | NO |
| coordinator_id | character varying(100) | NO |
| customer_id | character varying(100) | NO |
| vehicle_id | character varying(100) | NO |
| driver_id | character varying(100) | NO |
| cargo | character varying(2000) | NO |
| weight | numeric | NO |
| origin | character varying(2000) | NO |
| destination | character varying(2000) | NO |
| departure | timestamp with time zone | NO |
| arrival | timestamp with time zone | NO |
| status | character varying(2000) | NO |
| version | bigint | NO |
| min_temp | numeric | NO |
| max_temp | numeric | NO |
| min_humidity | numeric | NO |
| max_humidity | numeric | NO |
| tolerance_minutes | integer | NO |

## subscription_orders

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| organization_id | character varying(100) | NO |
| user_id | character varying(100) | NO |
| plan_id | character varying(100) | NO |
| method | character varying(2000) | NO |
| amount | numeric | NO |
| currency | character varying(2000) | NO |
| status | character varying(2000) | NO |
| simulation | boolean | NO |
| created_at | timestamp with time zone | NO |
| paid_at | timestamp with time zone | YES |
| valid_until | timestamp with time zone | YES |
| version | bigint | NO |

## thermal_reports

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| shipment_id | character varying(100) | NO |
| generated_by | character varying(2000) | NO |
| at | timestamp with time zone | NO |
| snapshot | jsonb | NO |

## users

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| organization_id | character varying(100) | NO |
| name | character varying(2000) | NO |
| email | character varying(2000) | NO |
| company_name | character varying(2000) | NO |
| role | character varying(2000) | NO |
| language | character varying(2000) | NO |
| password_hash | character varying(2000) | NO |
| password_salt | character varying(2000) | NO |
| enabled | boolean | NO |

## vehicles

| Columna | Tipo | Nullable |
| --- | --- | --- |
| id | character varying(100) | NO |
| organization_id | character varying(100) | NO |
| plate | character varying(2000) | NO |
| capacity | numeric | NO |
| enabled | boolean | NO |

## Relaciones

| Tabla hija | FK | Tabla padre | Referencia |
| --- | --- | --- | --- |
| drivers | organization_id | organizations | id |
| users | organization_id | organizations | id |
| vehicles | organization_id | organizations | id |
| auth_sessions | user_id | users | id |
| password_reset_tokens | user_id | users | id |
| sensors | organization_id | organizations | id |
| sensors | vehicle_id | vehicles | id |
| shipments | driver_id | drivers | id |
| shipments | organization_id | organizations | id |
| shipments | coordinator_id | users | id |
| shipments | customer_id | users | id |
| shipments | vehicle_id | vehicles | id |
| fleet_allocations | driver_id | drivers | id |
| fleet_allocations | shipment_id | shipments | id |
| fleet_allocations | vehicle_id | vehicles | id |
| incidents | shipment_id | shipments | id |
| incidents | actor_id | users | id |
| notifications | shipment_id | shipments | id |
| notifications | recipient_id | users | id |
| shipment_history | shipment_id | shipments | id |
| shipment_history | actor_id | users | id |
| shipment_monitorings | shipment_id | shipments | id |
| thermal_reports | shipment_id | shipments | id |
| thermal_reports | generated_by | users | id |
| sensor_readings | monitoring_id | shipment_monitorings | id |
| alerts | trigger_reading_id | sensor_readings | id |
| alerts | shipment_id | shipments | id |
| position_reports | reading_id | sensor_readings | id |
| position_reports | monitoring_id | shipment_monitorings | id |
| corrective_actions | alert_id | alerts | id |
| corrective_actions | actor_id | users | id |
| subscription_orders | organization_id | organizations | id |
| subscription_orders | user_id | users | id |
