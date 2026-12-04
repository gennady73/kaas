# One tenant's journey: Orders publishes, Warehouse consumes

Current customer baseline: [reviewed worksheet](../../customer-journey/orders-warehouse-onboarding-worksheet.md) and [conversation example](../../customer-journey/conversation-example.md). **Reviewed for the bounded demonstration; deferred items remain open.** This walkthrough presents the recorded successful demo; it is optional supporting material, not the onboarding starting point. Current source uses run-specific order IDs but has not been image-built/run; screenshots, receipts and the existing PowerPoint retain the historical run. No deck rebuild or new runtime result is implied.

Orders needs to tell Warehouse that an order was accepted. KaaS supplies a managed stream, scoped access, an agreed event definition and an operating agreement so the two application teams can connect without administering Kafka.

**The schema-aware sandbox journey succeeded on 4 December 2026:** four events published, consumed, Avro-decoded, stored as durable Warehouse receipts and committed in a 10-second Job. All four records reconciled; no missing, duplicate or unresolved records remained. This guide follows that actual example and distinguishes the onboarding process from the steps exercised by the demo.

## The whole system

```mermaid
flowchart TB
    Team[Application teams agree the request] --> Git[Git: reviewed YAML and history]
    Git --> Argo[Argo CD: owner-authorized manual sync]
    Argo --> Operators[Operators reconcile topics and accounts]
    Operators --> Kafka[Kafka: tenant A event stream]
    KC[Keycloak: Registry identity and roles] --> Registry[Apicurio: OrderCreated v1]
    Registry -->|HTTPS schema lookup| Orders[Orders producer role]
    Registry -->|HTTPS schema lookup| Warehouse[Warehouse consumer role]
    Orders -->|TLS and producer SCRAM identity| Kafka
    Kafka -->|TLS and consumer SCRAM identity| Warehouse
    Warehouse --> Receipt[Durable Warehouse receipt]
    Receipt --> Commit[Commit next consumer offset]
    Kafka --> Ops[Platform monitoring and support]
```

Git records configuration intent. Argo CD applies an approved revision; operators manage the resources. Kafka carries events. Apicurio stores event definitions and versions. Keycloak supplies Registry identity and role claims, which Apicurio enforces. The application joins schema and stream by looking up the definition, serializing and decoding the records.

**Access boundaries:** Kafka uses TLS/SCRAM and topic/group ACLs, separately from Keycloak. Argo CD currently uses OpenShift SSO with an owner-admin group mapping. Tenant-specific Argo views using suitable SSO group claims remain a proposed addition; they are not part of this demonstrated flow. Registry reader/writer roles alone do not establish per-tenant artifact isolation.

**Demo shape:** Orders and Warehouse are two logical roles in one executable/Pod, with separate Kafka accounts. Warehouse writes durable JSON receipts instead of updating a real fulfillment database. The demo reused an existing tenant bundle; it did not exercise a new onboarding request or provision new topics.

## 1. Orders requests a stream

The developer asks: “When Orders accepts an order, Warehouse must receive its identifier and acceptance time and track how far it has processed.”

| Agree before connecting | Application owners provide | Service owner provides |
|---|---|---|
| Purpose and ownership | Event meaning, producer and consumer contacts | Named platform owner and change authority |
| Limits | Expected traffic, largest values and processing delay | Supported size/rate envelope, retention and access scope |
| Support | Business impact and application response | Contact route, support hours, maintenance and escalation agreement |

The developer receives a reviewed service description and a connection handoff. There is no installed self-service portal: the current path is a Git request and authorized owner action.

**Operating contract:** Orders owns event accuracy; Warehouse owns processing and replay behavior. The platform owner operates the agreed infrastructure. Daily volume does not define peak load. Support hours and response commitments must be agreed for the deployment, rather than inferred from a running cluster.

## 2. Orders and Warehouse agree the event definition

The producing team proposes the event and owns its definition. Warehouse and other affected consumers confirm its meaning and required fields. Architecture/data governance reviews applicable organizational standards. Platform owns Registry availability, access and policy configuration; Operations coordinates observation and incidents. Orders owns event meaning, with Warehouse review required for changes affecting consumption; no separate domain-owner approval is assigned.

The actual demo schema is Avro expressed as JSON:

```json
{
  "type": "record",
  "name": "OrderCreated",
  "namespace": "example.orders",
  "fields": [
    {"name": "eventId", "type": "string"},
    {"name": "orderId", "type": "string"},
    {"name": "occurredAt", "type": "string"}
  ]
}
```

`eventId` identifies the event, `orderId` identifies the order, and `occurredAt` uses the agreed UTC timestamp convention. Field types alone do not settle business semantics.

| Registry identifier | Demo value |
|---|---|
| Group / artifact / version | `orders-warehouse-sandbox` / `order-created` / `1` |
| Definition | `example.orders.OrderCreated` |
| Owner | `c5-writer`, Registry writer role |
| Rules | Validity `FULL`; compatibility `BACKWARD` |

![Published OrderCreated v1 definition used by both application roles](../../demos/orders-warehouse-owfix1-2026-12-04/screens/01-order-created-schema.jpg)

*Actual Registry capture: the definition used by this demo. This replaces the earlier ContinuityRecord illustration for the main journey.*

**Why schemas and versions matter:** clients must agree on field names, types and meaning before exchanging data. Versioned definitions let teams evolve events deliberately and retain the definitions needed to interpret older records. Compatibility rules help check permitted structural changes; they do not automatically upgrade applications or approve business changes. This demo resolved version 1 twice with the same pinned content hash; it did not test an OrderCreated v2 upgrade.

**Operating contract:** producer and affected consumers agree versions, meaning and upgrade/replay behavior. A writer account's ability to publish a definition is separate from business approval. Registry stores definitions and evaluates configured schema rules; it does not inspect every Kafka record automatically.

## 3. The service request becomes YAML in Git

The platform configuration uses Kubernetes YAML: `KafkaTopic` for the stream and `KafkaUser` for authentication, exact ACLs and quotas. Schema content remains a separate Avro JSON file. Secret references belong in configuration; secret values do not belong in Git.

This abbreviated declaration explains the existing tenant-A stream used in the demo:

```yaml
apiVersion: kafka.strimzi.io/v1
kind: KafkaTopic
metadata:
  name: kaas-sbx-a-events
  namespace: kaas-kafka
  labels:
    strimzi.io/cluster: kaas-dev
spec:
  partitions: 1
  replicas: 2
  config:
    retention.ms: 21600000
    min.insync.replicas: 2
```

The excerpt omits other existing fields and is not the complete tenant bundle. The actual topic name is `kaas-sbx-a-events`; no `orders-created` topic was created. Tenant B remains separate and is not the Warehouse reader of tenant A's stream.

**Operating contract:** application teams propose changes; permitted personnel approve the configuration and its impact. An authorized owner chooses a pinned Git revision and manually syncs it through Argo CD. Automatic sync remains disabled. Reverting YAML cannot restore expired Kafka records.

## 4. Argo CD shows whether the approved tenant bundle is applied

```mermaid
flowchart LR
    Git[Reviewed revision] --> Owner[Owner approves manual sync]
    Owner --> Argo[Argo CD compares and applies]
    Argo --> Operator[Operator reconciles]
    Operator --> Ready[Topic and account readiness]
```

The existing tenant bundle supplies topics and separate producer/consumer accounts. The demo reused those resources without changing Kafka settings, ACLs or quotas. A Healthy Application establishes resource health; the application receipts and offsets below establish the demonstrated delivery result.

**Operating contract:** developers need only the visibility and access agreed for their tenant. A future tenant Argo view would require project-scoped RBAC and correct SSO groups; a Registry login does not grant this access. Owner-only manual sync remains the current control.

## 5. The developer receives a usable connection handoff

| Item | Actual demo setting or delivery form |
|---|---|
| Kafka endpoint | `kaas-dev-kafka-bootstrap.kaas-kafka.svc:9093` |
| Topic / consumer group | `kaas-sbx-a-events` / `kaas-sbx-a-events-group` |
| Kafka producer / consumer | `kaas-sbx-a-producer` / `kaas-sbx-a-consumer`, separate TLS/SCRAM credentials |
| Registry definition | Group/artifact/version above, with pinned content hash |
| Registry access | Two separately issued short-lived tokens using the same existing `c5-reader` identity; separate mounted token files |
| Trust and secrets | Mounted CA ConfigMaps and credential Secrets; Kafka and Registry trust configured separately |
| Application settings | Versioned JSON configuration naming endpoints, identifiers, limits and mounted-file references |

The developer does not receive passwords in a Git document. The demo delivered tokens and trust just before execution. Registry tokens lasted 300 seconds and are not reusable credentials for another run. These two tokens do not represent independently scoped tenant identities.

**Operating contract:** define credential delivery, protection, expiry, refresh/revocation and ownership. The internal Kafka address is for this cluster; outside-cluster clients need an explicitly configured reachable listener and advertised broker addresses. No external endpoint or automated production credential rotation is implied.

## 6. Orders publishes and Warehouse processes

```mermaid
sequenceDiagram
    participant R as Apicurio Registry
    participant O as Orders
    participant K as Kafka
    participant W as Warehouse
    participant D as Durable receipts
    O->>R: Resolve OrderCreated v1 over HTTPS
    W->>R: Independently resolve the same version/hash
    O->>K: Publish Avro event in agreed envelope
    K-->>O: Broker acknowledgement and record offset
    W->>K: Fetch with its own account and group
    K-->>W: Event record
    W->>W: Verify bytes/schema and decode
    W->>D: Write and fsync receipt
    W->>K: Commit next offset
```

One event describes an order such as:

```json
{"eventId":"owfix1-20261204-115639-0","orderId":"DEMO-a-0","occurredAt":"2026-12-04T11:56:56Z"}
```

This JSON illustrates the decoded event from the recorded run. Its tenant/sequence-only order ID is historical. Current source uses `DEMO-<tenant>-<runId>-<sequence>` so new runs represent new orders; that source update has not been built or run. The transmitted value uses the explicit `kaas-avro-envelope-v1` application format: a JSON envelope containing the schema reference/hash and base64 Avro binary. It is not a native Apicurio or Confluent SerDes wire format.

**Operating contract:** distinguish broker acknowledgement, consumer receipt, durable application processing and committed offset. Warehouse commits only after its receipt is durable. Applications must still define retry, idempotency and replay behavior for a real database or business action; this small run is not an exactly-once business-transaction guarantee.

## 7. Show the completed journey and reconcile the result

![Completed Orders-to-Warehouse Pod](../../demos/orders-warehouse-owfix1-2026-12-04/screens/04-corrected-pod-completed.jpg)

*The actual corrected demo Pod completed. Completion alone is followed by the record-level proof below.*

![Application log showing the reconciled journey](../../demos/orders-warehouse-owfix1-2026-12-04/screens/05-journey-reconciled-log.jpg)

*The application reports “Journey reconciled.” The screenshots are visual aids; the exported journal, four receipts and offset records contain the complete evidence.*

| Order | Record offset | Committed next offset | Full Kafka value bytes |
|---|---:|---:|---:|
| `DEMO-a-0` | 6029 | 6030 | 303 |
| `DEMO-a-1` | 6030 | 6031 | 303 |
| `DEMO-a-2` | 6031 | 6032 | 303 |
| `DEMO-a-3` | 6032 | 6033 | 303 |

**Result:** four broker acknowledgements, four durable receipts and four offset commits; **1,212 value bytes** within the 16 KiB budget; **10 seconds** within the five-minute envelope. Final committed offset and log end both equal **6033**, lag **0**, consumer group empty with no members. No missing, duplicate or unresolved records remained.

The original failed attempt is retained separately; the successful corrected run is `owfix1-20261204-115639`. Both demo Jobs were suspended after completion/stop. These are recorded end-state facts, not a new live check or a request to rerun.

**Operating contract:** success means reconciling the agreed effects and progress, not just seeing a green Pod. Journal and receipts were written/fsynced on the existing evidence PVC and exported with hashes to the shared workspace. No new Pod independently remounted and reread that PVC after termination. Evidence has a minimum seven-day hold; expiry does not authorize deletion.

## 8. Operate the stream within its agreement

| Topic | Application responsibility | Platform responsibility and boundary |
|---|---|---|
| Rates and sizes | Bound retries/buffering; handle throttling; request changes before exceeding limits | Existing producer 64 KiB/s and consumer 256 KiB/s quota fields are broker/principal controls, not a tenant-global throughput SLA |
| Retention | Monitor lag and allow time for outage plus catch-up; archive business data when needed | Selected retention is six hours, not an archive or no-loss guarantee |
| Durability | Preserve processing state, handle duplicates/replay and commit after the agreed durable effect | RF2/minISR2/acks=all; writes are unavailable with only one in-sync replica |
| Support | Report topic/group, time, impact and last known progress without secrets | Sandbox owner is primary responder/approver/custodian, with no backup selected; external notifications disabled |
| Change | Agree schema changes with affected consumers | Review Git, impact and rollback; owner-authorized manual sync |
| Recovery | Reconcile business outcomes and offsets with the service owner | Reuse scoped recovery evidence; do not extend a follower-restart result to every storage/failure scenario |

The scoped sandbox handover is accepted with its recorded limitations. Production support hours, escalation, infrastructure-survival evidence and acceptance must be agreed for the target environment. This four-event demo does not establish 24-hour continuity, production 2 TB/20 TB capacity, independent application scaling, a real Warehouse database or tenant-specific Argo visibility.

## What the tenant gets

A stream with known access and operating rules, a discoverable event definition, a concrete client connection package and a support/change path. The successful demo joins those pieces: Orders uses the definition, Kafka accepts the events, and Warehouse proves processing progress. That integrated service experience is the value built around the Kafka operator.

## Evidence and presenter material

- [Successful run report](../../demos/orders-warehouse-owfix1-2026-12-04/README.md), [record reconciliation](../../demos/orders-warehouse-owfix1-2026-12-04/reconciliation.json) and [exported journal](../../demos/orders-warehouse-owfix1-2026-12-04/export/journey.jsonl).
- [Presenter guide](presenter-guide.md) for a short meeting and screen captions.
- Evidence/source publication: `kaas` commit `858eeeb65d6b5ccb0274b5c7034cfd70b1cd862c`. Historical build records correctly retain their original build-time source status.

Document update only; no cluster access, test, deployment or rerun accompanies this revision. Git publication does not authorize execution. The historical `kaas-demo` repository is unchanged.
