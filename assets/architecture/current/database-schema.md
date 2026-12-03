# Relational database catalog

Source: read-only `information_schema` and PostgreSQL index catalog queries of the published application, 3 December 2026. The business schema contains 19 tables, 19 primary keys and 33 foreign keys. `__EFMigrationsHistory` is an infrastructure table.

PK: primary key; FK: foreign key; UQ: unique index; nullable: YES permits SQL NULL. Cardinality is derived from the FK nullability and uniqueness.

## alerts

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `shipment_id` | `varchar(100)` | NO | FK | — |
| `type` | `varchar(2000)` | NO | — | — |
| `reading` | `numeric` | YES | — | — |
| `trigger_reading_id` | `varchar(100)` | YES | FK | — |
| `at` | `timestamptz` | NO | — | — |
| `last_deviation_at` | `timestamptz` | NO | — | — |
| `severity` | `varchar(2000)` | NO | — | — |
| `status` | `varchar(2000)` | NO | — | — |
| `resolved_at` | `timestamptz` | YES | — | — |
| `recovery_reading_id` | `varchar(100)` | YES | — | — |

- `FK_alerts_shipments_shipment_id`: `shipment_id` → `shipments.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

- `FK_alerts_sensor_readings_trigger_reading_id`: `trigger_reading_id` → `sensor_readings.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

## auth_sessions

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `token_hash` | `varchar(100)` | NO | PK | — |
| `user_id` | `varchar(100)` | NO | FK | — |
| `expires_at` | `timestamptz` | NO | — | — |

- `FK_auth_sessions_users_user_id`: `user_id` → `users.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

## corrective_actions

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `alert_id` | `varchar(100)` | NO | FK | — |
| `actor_id` | `varchar(100)` | NO | FK | — |
| `note` | `varchar(2000)` | NO | — | — |
| `notify_client` | `bool` | NO | — | — |
| `at` | `timestamptz` | NO | — | — |

- `FK_corrective_actions_users_actor_id`: `actor_id` → `users.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_corrective_actions_alerts_alert_id`: `alert_id` → `alerts.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

## drivers

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `organization_id` | `varchar(100)` | NO | FK | — |
| `name` | `varchar(2000)` | NO | — | — |
| `license` | `varchar(2000)` | NO | UQ | — |
| `enabled` | `bool` | NO | — | — |

- `FK_drivers_organizations_organization_id`: `organization_id` → `organizations.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- Unique index `IX_drivers_license`: `license`.

## fleet_allocations

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `shipment_id` | `varchar(100)` | NO | FK, UQ | — |
| `vehicle_id` | `varchar(100)` | NO | FK | — |
| `driver_id` | `varchar(100)` | NO | FK | — |
| `from` | `timestamptz` | NO | — | — |
| `until` | `timestamptz` | NO | — | — |
| `status` | `varchar(2000)` | NO | — | — |
| `released_at` | `timestamptz` | YES | — | — |

- `FK_fleet_allocations_drivers_driver_id`: `driver_id` → `drivers.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_fleet_allocations_shipments_shipment_id`: `shipment_id` → `shipments.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

- `FK_fleet_allocations_vehicles_vehicle_id`: `vehicle_id` → `vehicles.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- Unique index `IX_fleet_allocations_shipment_id`: `shipment_id`.

## incidents

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `shipment_id` | `varchar(100)` | NO | FK | — |
| `actor_id` | `varchar(100)` | NO | FK | — |
| `note` | `varchar(2000)` | NO | — | — |
| `at` | `timestamptz` | NO | — | — |

- `FK_incidents_users_actor_id`: `actor_id` → `users.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_incidents_shipments_shipment_id`: `shipment_id` → `shipments.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

## notifications

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `shipment_id` | `varchar(100)` | NO | FK | — |
| `recipient_id` | `varchar(100)` | NO | FK | — |
| `type` | `varchar(2000)` | NO | — | — |
| `at` | `timestamptz` | NO | — | — |
| `read_at` | `timestamptz` | YES | — | — |

- `FK_notifications_users_recipient_id`: `recipient_id` → `users.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_notifications_shipments_shipment_id`: `shipment_id` → `shipments.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

## organizations

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `name` | `varchar(2000)` | NO | — | — |

## password_reset_tokens

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `user_id` | `varchar(100)` | NO | FK | — |
| `token_hash` | `varchar(100)` | NO | UQ | — |
| `expires_at` | `timestamptz` | NO | — | — |
| `used_at` | `timestamptz` | YES | — | — |

- `FK_password_reset_tokens_users_user_id`: `user_id` → `users.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

- Unique index `IX_password_reset_tokens_token_hash`: `token_hash`.

## position_reports

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `monitoring_id` | `varchar(100)` | NO | FK | — |
| `reading_id` | `varchar(100)` | NO | FK, UQ | — |
| `latitude` | `numeric` | NO | — | — |
| `longitude` | `numeric` | NO | — | — |
| `at` | `timestamptz` | NO | — | — |

- `FK_position_reports_shipment_monitorings_monitoring_id`: `monitoring_id` → `shipment_monitorings.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

- `FK_position_reports_sensor_readings_reading_id`: `reading_id` → `sensor_readings.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

- Unique index `IX_position_reports_reading_id`: `reading_id`.

## sensor_readings

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `monitoring_id` | `varchar(100)` | NO | FK | — |
| `temperature` | `numeric` | NO | — | — |
| `humidity` | `numeric` | NO | — | — |
| `at` | `timestamptz` | NO | — | — |
| `within_range` | `bool` | NO | — | — |
| `is_demonstration` | `bool` | NO | — | — |

- `FK_sensor_readings_shipment_monitorings_monitoring_id`: `monitoring_id` → `shipment_monitorings.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

## sensors

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `organization_id` | `varchar(100)` | NO | FK | — |
| `serial_code` | `varchar(2000)` | NO | UQ | — |
| `vehicle_id` | `varchar(100)` | YES | FK, UQ | — |
| `enabled` | `bool` | NO | — | — |

- `FK_sensors_organizations_organization_id`: `organization_id` → `organizations.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_sensors_vehicles_vehicle_id`: `vehicle_id` → `vehicles.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- Unique index `IX_sensors_serial_code`: `serial_code`.

- Unique index `IX_sensors_vehicle_id`: `vehicle_id`.

## shipment_history

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `shipment_id` | `varchar(100)` | NO | FK | — |
| `actor_id` | `varchar(100)` | NO | FK | — |
| `action` | `varchar(2000)` | NO | — | — |
| `note` | `varchar(2000)` | NO | — | — |
| `at` | `timestamptz` | NO | — | — |

- `FK_shipment_history_users_actor_id`: `actor_id` → `users.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_shipment_history_shipments_shipment_id`: `shipment_id` → `shipments.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

## shipment_monitorings

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `shipment_id` | `varchar(100)` | NO | FK, UQ | — |
| `min_temp` | `numeric` | NO | — | — |
| `max_temp` | `numeric` | NO | — | — |
| `min_humidity` | `numeric` | NO | — | — |
| `max_humidity` | `numeric` | NO | — | — |
| `tolerance_minutes` | `int` | NO | — | — |
| `max_silence_minutes` | `int` | NO | — | — |
| `signal_status` | `varchar(2000)` | NO | — | — |
| `started_at` | `timestamptz` | NO | — | — |
| `stopped_at` | `timestamptz` | YES | — | — |
| `last_reading_at` | `timestamptz` | YES | — | — |

- `FK_shipment_monitorings_shipments_shipment_id`: `shipment_id` → `shipments.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

- Unique index `IX_shipment_monitorings_shipment_id`: `shipment_id`.

## shipments

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `organization_id` | `varchar(100)` | NO | FK | — |
| `coordinator_id` | `varchar(100)` | NO | FK | — |
| `customer_id` | `varchar(100)` | NO | FK | — |
| `vehicle_id` | `varchar(100)` | NO | FK | — |
| `driver_id` | `varchar(100)` | NO | FK | — |
| `cargo` | `varchar(2000)` | NO | — | — |
| `weight` | `numeric` | NO | — | — |
| `origin` | `varchar(2000)` | NO | — | — |
| `destination` | `varchar(2000)` | NO | — | — |
| `departure` | `timestamptz` | NO | — | — |
| `arrival` | `timestamptz` | NO | — | — |
| `status` | `varchar(2000)` | NO | — | — |
| `version` | `bigint` | NO | — | — |
| `min_temp` | `numeric` | NO | — | — |
| `max_temp` | `numeric` | NO | — | — |
| `min_humidity` | `numeric` | NO | — | — |
| `max_humidity` | `numeric` | NO | — | — |
| `tolerance_minutes` | `int` | NO | — | — |

- `FK_shipments_users_coordinator_id`: `coordinator_id` → `users.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_shipments_users_customer_id`: `customer_id` → `users.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_shipments_drivers_driver_id`: `driver_id` → `drivers.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_shipments_organizations_organization_id`: `organization_id` → `organizations.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_shipments_vehicles_vehicle_id`: `vehicle_id` → `vehicles.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

## subscription_orders

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `organization_id` | `varchar(100)` | NO | FK | — |
| `user_id` | `varchar(100)` | NO | FK | — |
| `plan_id` | `varchar(100)` | NO | — | — |
| `method` | `varchar(2000)` | NO | — | — |
| `amount` | `numeric` | NO | — | — |
| `currency` | `varchar(2000)` | NO | — | — |
| `status` | `varchar(2000)` | NO | — | — |
| `simulation` | `bool` | NO | — | — |
| `created_at` | `timestamptz` | NO | — | — |
| `paid_at` | `timestamptz` | YES | — | — |
| `valid_until` | `timestamptz` | YES | — | — |
| `version` | `bigint` | NO | — | — |
| `period` | `varchar(2000)` | NO | — | `'month'::character varying` |

- `FK_subscription_orders_organizations_organization_id`: `organization_id` → `organizations.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_subscription_orders_users_user_id`: `user_id` → `users.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

## thermal_reports

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `shipment_id` | `varchar(100)` | NO | FK | — |
| `generated_by` | `varchar(2000)` | NO | FK | — |
| `at` | `timestamptz` | NO | — | — |
| `snapshot` | `jsonb` | NO | — | — |

- `FK_thermal_reports_users_generated_by`: `generated_by` → `users.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- `FK_thermal_reports_shipments_shipment_id`: `shipment_id` → `shipments.id`; ON DELETE CASCADE; ON UPDATE NO ACTION.

## users

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `organization_id` | `varchar(100)` | NO | FK | — |
| `name` | `varchar(2000)` | NO | — | — |
| `email` | `varchar(2000)` | NO | UQ | — |
| `company_name` | `varchar(2000)` | NO | — | — |
| `role` | `varchar(2000)` | NO | — | — |
| `language` | `varchar(2000)` | NO | — | — |
| `password_hash` | `varchar(2000)` | NO | — | — |
| `password_salt` | `varchar(2000)` | NO | — | — |
| `enabled` | `bool` | NO | — | — |

- `FK_users_organizations_organization_id`: `organization_id` → `organizations.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- Unique index `IX_users_email`: `email`.

## vehicles

| Column | PostgreSQL type | Nullable | Key | Default |
| --- | --- | --- | --- | --- |
| `id` | `varchar(100)` | NO | PK | — |
| `organization_id` | `varchar(100)` | NO | FK | — |
| `plate` | `varchar(2000)` | NO | UQ | — |
| `capacity` | `numeric` | NO | — | — |
| `enabled` | `bool` | NO | — | — |

- `FK_vehicles_organizations_organization_id`: `organization_id` → `organizations.id`; ON DELETE RESTRICT; ON UPDATE NO ACTION.

- Unique index `IX_vehicles_plate`: `plate`.
