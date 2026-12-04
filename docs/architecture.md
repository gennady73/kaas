# One streaming service

KaaS combines event transport, controlled access, versioned event definitions and operations into one service. Kafka carries events; Git and Argo CD govern service configuration; Apicurio Registry stores schemas; application code joins the schema and stream through serialization and processing.

The [Orders/Warehouse worksheet](customer-journey/orders-warehouse-onboarding-worksheet.md), version 0.13, is **Reviewed for the bounded demonstration; deferred items remain open.** Its [conversation example](customer-journey/conversation-example.md) follows the four roles through one customer journey. The sandbox example passed with four events, 1,212 Kafka value bytes, 10 seconds and final lag zero. It reused tenant A; new tenant onboarding remains a manual procedure rather than a demonstrated provisioning flow.

## Components and paths

```mermaid
flowchart TB
  ServiceOwner[Architect / service owner] -->|scope and operating agreement| Platform[Platform owner]
  Teams[Orders / Warehouse teams] -->|manual request / pull request| Git[Reviewed Git configuration]
  Platform -->|authorize manual sync| Argo[Argo CD]
  Git -->|pinned revision| Argo
  Argo --> Streams[Streams operator]
  Streams -->|topics / users / ACLs / quotas| Kafka[Kafka / KRaft / persistent storage]
  Orders[Orders producer role] -->|events over TLS / SCRAM| Kafka
  Kafka -->|fetch / offsets| Warehouse[Warehouse consumer role]
  Orders -. exact schema lookup .-> Registry[Apicurio Registry]
  Warehouse -. exact schema lookup .-> Registry
  Registry -->|verified database TLS| DB[PostgreSQL / persistent storage]
  IdP[Keycloak / OIDC] -->|Registry identity and roles| Registry
  Warehouse -->|sync receipt before offset commit| Receipts[Durable JSON receipts]
  Kafka -->|broker metrics| Monitor[OpenShift monitoring]
  Monitor --> Ops[Operations]
  Teams -->|sanitized journal / receipts / offsets| Ops
  Platform -->|configuration / access / infrastructure findings| Ops
```

Git carries configuration intent. Platform reviews technical changes and authorizes manual synchronization through existing component Applications; the Streams operator reconciles Kafka resources. The tenant request template is documentation, not an automated provisioning API or portal. Do not introduce a second owner or implicitly enable auto-sync, prune, force/replace or operator upgrades.

Events travel directly between applications and Kafka. Registry serves versioned definitions; it does not inspect arbitrary Kafka values automatically. PostgreSQL persists Registry state. Keycloak provides Registry identity and role claims. OpenShift monitoring supplies broker observations, while applications provide processing evidence; broker gauges alone do not establish business completion. External alert notifications are not configured.

## Responsibilities and service boundaries

| Role | Agreed responsibility and handoff |
|---|---|
| Architect / service owner | Owns service scope, operating agreement and service-level decisions. Maintains the boundaries used by Platform, Operations and application teams. |
| Platform owner | Owns technical configuration review and authorization of manual Argo CD sync, network reachability/policy, certificate/trust configuration and controlled credential delivery plus authorized renewal/replacement. Supplies connection references to applications and service findings to Operations. |
| Orders application team | Owns `OrderCreated`, producer behavior and proposed event changes. Obtains Warehouse review for consumption impact and supplies sanitized delivery evidence. |
| Warehouse application team | Reviews changes affecting consumption, owns processing adjustments and durable application outcomes, and supplies receipts/errors/offset context. Application owners reconcile outcomes before separately authorized retry/replay. |
| Operations | Owns routine observation, first response and incident coordination. Combines application evidence with service-health observations; involves Platform for infrastructure/configuration/access issues and applications for processing outcomes. |

Contacts, support hours, backup, escalation, exact request/approval route, named custodians and access arrangements remain open. Assigning responsibilities grants no new permissions.

The infrastructure boundary covers Kafka/KRaft, storage, listeners and failure-domain placement. The solution boundary covers reviewed tenant configuration, schema governance, GitOps and operational handoffs. These are service concerns, not separate event-data transport layers. Cruise Control is configured as a Kafka operational component; this guide creates no rebalance request or automatic rebalancing policy.

## The bounded application path

Orders owns the meaning of `OrderCreated`: it has successfully saved a new order and accepted it for further processing, without asserting payment completion, stock reservation or shipment readiness. Warehouse reviews changes affecting consumption. Event IDs and transition timestamps remain stable across retries/replay; later corrections/cancellations are separate events. Their implementation remains deferred.

Retain Registry `orders-warehouse-sandbox/order-created/1`, its worksheet content hash and artifact-only FULL validity/BACKWARD compatibility rules. Each role fetches exact schema content and checks the pin. The tested application uses `kaas-avro-envelope-v1`: a JSON envelope containing schema references/hash and base64 Avro payload. This is application framing, not native Apicurio or Confluent SerDes framing. Standard serializer migration and detailed rollout/compatibility/replay procedures remain separate decisions.

Both logical roles run in one executable/Pod in `kaas-demo`, using separate Kafka producer/consumer identities. The existing stream is `kaas-sbx-a-events`, group `kaas-sbx-a-events-group`; Warehouse belongs to tenant A, not tenant B. The producer retains `acks=all`, idempotence disabled, zero native retries and one send/event. The sole consumer manually assigns partition 0 with exclusive inactive/caught-up group use, persists and syncs a JSON receipt, then explicitly commits the next offset. The demo uses unique run IDs with sequence-based event IDs. Current source generates order IDs as `DEMO-<tenant>-<runId>-<sequence>` so different runs represent new orders. The prior successful image used tenant/sequence-only order IDs; this source update is not yet built into an image or run.

The bounded ceiling is four events totaling at most 16 KiB of Kafka values, within a 295-second Job deadline and maximum 300-second client-test envelope. A real Warehouse database, automated recovery, exactly-once business processing, ongoing workload, ID generation, buffering/retries, partitioning/subscriptions/rebalances and scaling remain separate design work. The demo does not establish these capabilities.

## Access trust and persistence

The actual service profile is in [environments/sandbox](../environments/sandbox/README.md). Existing names, namespaces, endpoints and image pins are the reference, rather than generic installation defaults. Kafka `kaas-dev` in `kaas-kafka` uses an internal TLS/SCRAM listener with namespace peers `kaas-kafka` and `kaas-demo`; exact topic/group ACLs provide Kafka authorization. Ongoing placement and outside-cluster access require separate decisions. NetworkPolicy plus ACLs does not establish full hostile Kubernetes tenant isolation.

Registry roles (`sr-admin`, `sr-developer`, `sr-readonly`) and artifact ownership/group checks are separate from Kafka SCRAM/ACLs. A role alone does not promise access to every artifact. Argo human access uses its approved identity/group-to-role mapping; tenant-scoped Argo delegation and Kafka OAuth are not supplied by these assets. The demo used two short-lived Registry token files issued to the same reader identity; this does not create independent tenant identities or automatic token refresh.

Registry API/UI Routes use edge TLS: clients reach HTTPS, while route-to-service traffic is plaintext inside the cluster. A requirement for end-to-end HTTPS needs reviewed backend-TLS/reencrypt configuration. Registry-to-PostgreSQL uses serving-certificate TLS with JDBC CA/hostname verification. Keep Kafka and Registry trust verification enabled; Platform owns controlled trust/credential delivery, applications protect supplied references and Operations coordinates failures. Rotation/revocation details and named custodians remain open.

The sandbox has three dual-role Kafka nodes with 20 Gi claims, RF2/minISR2 and six-hour retention; PostgreSQL is single-instance. These are existing sandbox settings, not production sizing or HA guarantees. With `acks=all`, writes can be unavailable with only one in-sync replica. Retention is not an archive or a no-loss guarantee: account for pre-outage lag age, outage and catch-up. The no-loss objective and documented three-hour recovery target retain their infrastructure-survival dependency and failure-scope requirements; the bounded application demonstration does not qualify broader storage/restart or database recovery.

Demo receipts/journals remain on the existing evidence PVC, with workspace exports and hashes under the minimum seven-day hold. Expiry grants no deletion authority. Application owners reconcile partial outcomes, coordinated by Operations, before separately authorized retry/replay. Custody/access, longer-term retention and telemetry, and appropriate independent backup/restore procedures remain open.

## Review status and further use

This architecture reflects the reviewed bounded demonstration and agreed responsibilities. New tenant requests use the manual journey; detailed instructions are in the [user guide](tenant-onboarding.md), [operating contract](operating-contract.md) and [operations guide](operations.md). The [installation guide](installation.md) describes reuse of the existing sandbox and its GitOps owners.

The worksheet's deferred items remain open. Recorded tests and configuration inspection are not a fresh health assessment or production acceptance. Both demo Jobs remain suspended in the recorded end state and runtime templates remain disabled. Document review/publication authorizes no new run, sync, credential operation, recovery action or environment change; `kaas-demo` remains unchanged.
