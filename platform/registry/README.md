# Schema Registry component

Apicurio Registry stores schema definitions and versions; PostgreSQL persists Registry state; Keycloak/OIDC supplies Registry identity and roles. Application code retrieves schemas and serializes/validates events. Registry does not inspect arbitrary Kafka values or grant Kafka permissions. See the [sandbox configuration](../../environments/sandbox/registry/).

Platform owns Registry/identity integration, persistence, controlled access/trust delivery and technical configuration. Orders owns OrderCreated; Warehouse reviews changes affecting consumption. An authorized Registry writer publishes approved versions; Operations coordinates observation/incidents. Registry technical ownership/roles do not replace business ownership or consumer review.

The [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md) retains published v1/hash, FULL/BACKWARD artifact rules and custom JSON/base64-Avro framing. Standard serializer migration and detailed rollout/compatibility/replay remain deferred. Demo tokens are short-lived, with no automatic refresh; separate token files used the same reader identity.

Routes use edge TLS; backend route-to-service traffic is plaintext. Database connections use verified TLS. Single-instance PostgreSQL is not HA or an independent backup. See the [architecture](../../docs/architecture.md) and [contract](../../docs/operating-contract.md) for trust/recovery limitations and open contacts/custody/access. No schema recreation, credential operation, reinstall or run is authorized here.
