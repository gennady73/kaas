# Orders to Warehouse schema aware example

**Reviewed for the bounded demonstration; deferred items remain open.** Follow the [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md) and [conversation example](../../docs/customer-journey/conversation-example.md) for the agreed roles, settings and handoffs. This directory contains application source and disabled profiles; [packaging](../../packaging/orders-warehouse/README.md) contains the image/runtime references. Neither document review nor publication authorizes execution.

## Tested result and current source

The earlier bounded sandbox demo passed with four schema-aware events, 1,212 Kafka value bytes, 10 seconds and offsets 6029→6033, with lag zero and no missing, duplicate or unresolved records. Its [recorded results, receipts and screenshots](../../docs/demos/orders-warehouse-owfix1-2026-12-04/README.md) remain unchanged. The later [role-by-role tenant-A run](../../docs/demos/orders-warehouse-demo-20261204-1844/README.md), `demo-20261204-1844`, separately passed with **four events, 1,180 value bytes, 11 seconds, offsets 6033→6037 and lag zero**. The two earlier Jobs and the later run's Job are suspended in their recorded end states; shipped runtime/approval templates remain disabled. No fresh live-state claim is made here.

Current source generates `orderId` as `DEMO-<tenant>-<runId>-<sequence>`, for example `DEMO-a-demo-20261204-01-0`. Unique run IDs make separate runs represent new orders; event IDs remain run-ID plus sequence. This source change compiled offline with Go 1.27.3, but was not executed or built into an image. Both successful runs reused the tested image and its accepted tenant/sequence-only `DEMO-a-<n>` order IDs; neither exercised the new source format. Existing image pins and historical results remain unchanged. A future image needs a reviewed source lock/build before a separately authorized run; original preparation/checksum/build records describe their historical snapshots.

Orders and Warehouse are two logical roles in one executable/Pod in `kaas-demo`, using separate Kafka accounts and separate Registry-token files. Warehouse's business effect is a durable JSON receipt, not an inventory database. The demo reuses tenant A and creates no Kafka cluster, topic, user, Registry or identity provider. It did not exercise new tenant onboarding.

The role-by-role [report](../../docs/demos/orders-warehouse-demo-20261204-1844/README.md) records readiness, explicit replacement of only two verified-expired Registry token Secrets, reused CAs, uniquely named runtime/arming maps and one new Job. Its [journal](../../docs/demos/orders-warehouse-demo-20261204-1844/journey.jsonl) records schema resolution plus four intent/ACK/durable-store/commit sequences; the [first receipt](../../docs/demos/orders-warehouse-demo-20261204-1844/demo-20261204-1844-0.warehouse.json) connects its event/order/schema/hash to offset 6033. All receipts are in the [evidence folder](../../docs/demos/orders-warehouse-demo-20261204-1844/); [SHA256SUMS](../../docs/demos/orders-warehouse-demo-20261204-1844/SHA256SUMS) covers the five exported files.

Operations reconciled four ACKs/receipts/commits to final end=commit 6037, lag zero, Empty group/members zero and client exit zero, with no missing, duplicate or unresolved records. Platform suspended only the new Job afterwards; the old Jobs' UIDs, resource versions and suspension were unchanged. Tokens were left to expire. Originals remain on the existing PVC under `/orders-warehouse/demo-20261204-1844`; exports used bounded Pod-log frames from synced files without an independent post-exit remount/readback. These recorded actions and offsets authorize no future run or token replacement.

## Responsibilities

| Role | Agreed responsibility |
|---|---|
| Orders application team | Owns `OrderCreated` and producer behavior; proposes changes and obtains Warehouse review for consumption impact. |
| Warehouse application team | Reviews consumption impact and owns processing adjustments and durable receipts. Application owners reconcile outcomes before separately authorized retry/replay. |
| Platform owner | Technical configuration review and authorization of manual Argo CD sync; network/trust configuration; controlled credential delivery and authorized renewal/replacement. |
| Operations | Routine observation, first response and incident coordination; combines application evidence with service health and involves Platform/applications as needed. |
| Architect / service owner | Service scope, operating agreement and service-level decisions. |

Contacts, named custodians, support hours, backup/escalation, access arrangements and the exact request/approval route remain open. Role assignments grant no new permissions. Applications protect supplied credentials and provide sanitized journal, receipts, errors and offsets; Platform supplies service/configuration findings to Operations.

## Assets

| Asset | Purpose and status |
|---|---|
| [main.go](main.go), [client_init.go](client_init.go), [go.mod](go.mod), [go.sum](go.sum) | Publisher, schema codec, consumer, bounded coordinator, durable receipts and sanitized initialization diagnostics. Dependency pins remain Kafka Go SDK 2.14.0 / hamba Avro 2.31.0. |
| [order-created-v1.avsc](order-created-v1.avsc) | Agreed v1 definition: eventId, orderId, occurredAt. |
| [registry-publication.disabled.json](registry-publication.disabled.json) | Historical disabled publication request bodies. V1 and artifact rules were published; this is not an instruction to publish again. |
| [sandbox-a.disabled.json](sandbox-a.disabled.json) | Existing tenant-A topic/group/accounts, schema pin and credential-file references; execution remains false with authority/readiness/baselines absent. |
| [sandbox-b.disabled.json](sandbox-b.disabled.json) | Separate tenant-B alternative, also disabled; not Warehouse access to A or an automatic second run. |
| [RUNBOOK.md](RUNBOOK.md) | Role handoffs, future-run prerequisites and stop/reconciliation procedure, requiring separate authorization. |
| [preparation-record.json](preparation-record.json), [sha256.json](sha256.json) | Historical preparation/checksum snapshots, not a current build lock or runtime-readiness assertion. |

No Job is installed or enabled by these files. The [runtime package](../../packaging/orders-warehouse/README.md) supplies suspended templates and historical image/build records; do not apply them as part of reading this example.

## Event and wire contract

`OrderCreated` means Orders has successfully saved a new order and accepted it for further processing. It asserts no payment completion, stock reservation or shipment readiness. Orders owns this meaning; Warehouse reviews changes affecting consumption. No separate domain-owner approval role is assigned.

`eventId` identifies one business event and stays stable across retries/redelivery/replay. `orderId` identifies the order; its different business events have distinct event IDs. `occurredAt` means the saved-and-accepted transition time in RFC3339 UTC, separate from publication/consumption time. The synthetic demo constructs its timestamp locally; it does not integrate with a real Orders database. Corrections/cancellations preserve the original event and use separate events/new event IDs, the same order ID and their own transition time; their implementation remains deferred.

Retain Registry group `orders-warehouse-sandbox`, artifact `order-created`, version `1`, artifact-only FULL validity/BACKWARD compatibility and content hash `f08db9122ec7daca094ec164403f1611af554a792779922f326ff43a36084c50`. V1/rules publication is complete. Each role independently retrieves exact v1 content once at startup and verifies its Go JSON decode/re-encode hash. This is an application content pin, not Avro parsing canonical form or a Registry signature. No schema auto-registration or `latest` lookup occurs.

The full Kafka value uses the agreed `kaas-avro-envelope-v1` format:

```json
{"format":"kaas-avro-envelope-v1","schema":{"group":"orders-warehouse-sandbox","artifact":"order-created","version":"1","canonical_schema_sha256":"<agreed-hash>"},"payload":"<base64 Avro binary>"}
```

The application serializes/deserializes and validates the record; Registry does not inspect arbitrary Kafka writes. JSON/base64 overhead counts against the value budget. This is not native Apicurio or Confluent SerDes framing. Standard serializer migration and detailed rollout/compatibility/replay procedures remain separate decisions. Orders proposes future versions; an authorized Registry writer publishes approved versions after the required consumer review.

## Bounded processing path

```mermaid
sequenceDiagram
  participant R as Existing Registry v1
  participant O as Orders role
  participant K as Tenant A Kafka stream
  participant W as Warehouse role
  participant D as Durable receipts
  Note over O,W: Agreed schema and published rules; independent schema reads
  O->>R: HTTPS GET v1 and check content hash
  W->>R: HTTPS GET v1 and check same hash
  O->>K: TLS/SCRAM send agreed Avro envelope
  K-->>O: ACK with partition and offset
  W->>K: Fetch expected record from partition 0
  W->>W: Verify envelope, decode and validate event
  W->>D: Exclusive receipt write, file and directory sync
  W->>K: Explicitly commit next offset
  Note over O,D: Journal intent, ACK, receipt and commit for reconciliation
```

Retain `acks=all`, producer idempotence disabled, zero native retries and one application send per event. Retain one consumer manually assigned to partition 0, with exclusive inactive/caught-up group use, auto-commit/store disabled and no offset reset. Fresh group/baseline checks are not a distributed lock; the responsible owner must arrange exclusivity. Unexpected records or ambiguous results stop processing for reconciliation, not automatic retry.

Kafka TLS/SCRAM credentials and Registry OIDC permissions remain independent. The successful demo used two short-lived tokens issued to the same existing reader identity; separate files do not imply independently scoped tenant identities. Tokens are used at startup; no refresh loop is implemented. Platform controls approved delivery, trust and network reachability; the executable does not retrieve Kubernetes Secrets. Ongoing placement and outside-cluster access remain separate decisions.

## Limits evidence and deferred work

Retain four events, each full Kafka value at most 4,096 bytes and at most 16,384 total value bytes, excluding keys and Kafka/TLS/replication overhead. This tiny demo does not exercise the broader up-to-2 MiB original-value envelope. Ongoing workload, ID generation, buffering/retry/idempotence, partitioning/subscriptions/rebalances/scaling, real business persistence and automated recovery remain deferred.

The process has a 240-second cooperative deadline and 285-second hard exit; the Job deadline is 295 seconds within the maximum 300-second client-test envelope. A hard exit can interrupt evidence writes and requires reconciliation. Setup, image build, publication and human/export work are outside the client execution cap. No steady traffic, scheduler, fault injection or notification is selected.

Keep receipts and `journey.jsonl` on the existing evidence PVC, with exported copies and hashes in the shared workspace, under the minimum seven-day hold. Expiry grants no deletion authority. Preserve partial outcomes; application owners reconcile, coordinated by Operations, before separately authorized retry/replay. Do not reuse completed run directories or overwrite receipts. Named custody/access and longer-term telemetry/retention remain open.

Six-hour retention, RF2/minISR2 and existing quotas remain reference settings, not no-loss or availability guarantees. `acks=all` writes can be unavailable with one in-sync replica. Account for unread age, outage and catch-up. A green Job or Healthy Argo Application alone does not establish delivery; the recorded successful result reconciled ACKs, decoded receipts and commits. Real database transactions, exactly-once business processing, broader recovery and production capacity are not established by this demonstration. See the [operating contract](../../docs/operating-contract.md) and [operations guide](../../docs/operations.md).
