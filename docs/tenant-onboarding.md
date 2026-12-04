# User guide: request and use a stream

**For application developers and tenant owners.** KaaS supplies governed event streams, scoped access, versioned event definitions and an operating agreement. Kafka carries events; Apicurio Registry stores their definitions; reviewed Git configuration and authorized manual Argo CD sync govern topics and access.

Start with the [four-role conversation example](customer-journey/conversation-example.md) and the [reviewed Orders/Warehouse onboarding and connection worksheet](customer-journey/orders-warehouse-onboarding-worksheet.md). Its status is **Reviewed for the bounded demonstration; deferred items remain open.**

**The Orders/Warehouse bounded sandbox example is tested and successful.** The earlier demo reconciled four events, 1,212 Kafka value bytes, in 10 seconds at offsets 6029→6033, with lag zero. The later [role-by-role tenant-A run](demos/orders-warehouse-demo-20261204-1844/README.md), `demo-20261204-1844`, separately reconciled **four events, 1,180 value bytes, 11 seconds and offsets 6033→6037**, with lag zero. Its report shows each role's action and links the journal, four receipts and hashes.

Two logical application roles share one executable/Pod in `kaas-demo`; Warehouse writes durable JSON receipts. Both runs reused existing tenant A and the tested image; neither exercised new tenant onboarding. The later run accepted the image's old `DEMO-a-<n>` order IDs; the newer source-only order-ID change still has not been image-built/run. The two earlier Jobs and the later run's Job are suspended in their recorded end states; checked-in templates remain disabled. This guide authorizes no new run or environment change.

## 1. Request your stream

For a new stream, the application team submits a pull request using the [request template](../tenants/template/request.yaml.template). Record ownership/contact, topic, retention, maximum value size, expected traffic/activity and schema reference. Unknown activity can remain explicit during exploratory planning; daily volume does not establish peak load. Ongoing workload requirements remain open for the bounded Orders/Warehouse example.

The responsibilities agreed for this example are:

- **Orders application team — contact to be assigned:** owns `OrderCreated` and producer behavior. **Warehouse application team — contact to be assigned:** reviews changes affecting consumption and owns processing adjustments. Both teams submit application requirements/change requests and protect credentials.
- **Architect / service owner — contact to be assigned:** owns service scope, operating agreement and service-level decisions.
- **Platform owner — contact to be assigned:** reviews technical configuration, authorizes manual Argo CD sync and owns network/trust configuration and controlled credential delivery plus authorized renewal/replacement.
- **Operations — contact to be assigned:** owns routine service observation, first response and incident coordination, involving Platform for service/access issues and application teams for processing issues.

The request is documentation, not a Kubernetes CRD or automated provisioning API. Platform prepares reviewed `KafkaTopic`/`KafkaUser` configuration using the [topic](../tenants/template/topic.yaml.template) and [user](../tenants/template/user.yaml.template) patterns. Only permitted personnel authorize and perform manual synchronization through the existing Argo owner. Role assignments grant no new permissions. Named contacts, support hours, backup, escalation and the exact request/approval route remain open.

The deployed tenant examples are [A](../environments/sandbox/tenants/a/resources.yaml) and [B](../environments/sandbox/tenants/b/resources.yaml). The tested example uses `kaas-sbx-a-events`, group `kaas-sbx-a-events-group` and separate `kaas-sbx-a-producer` / `kaas-sbx-a-consumer` identities. Warehouse belongs to A in this example; B is a separate alternative. New application names, access and quotas require review; do not share example credentials between teams.

## 2. Agree what the event means

Orders owns `OrderCreated`; Warehouse review is required for changes affecting consumption. The agreed meaning is: **Orders has successfully saved a new order and accepted it for further processing.** This does not assert payment completion, stock reservation or shipment readiness. Operations runs the service; application owners decide business meaning.

The [tested Avro definition](../examples/orders-warehouse/order-created-v1.avsc) has three string fields:

| Field | Agreed meaning |
|---|---|
| `eventId` | Unique per business event; preserve across retries, redelivery and replay. The bounded demo retains run-ID plus sequence generation with unique run IDs. Ongoing ID generation is deferred. |
| `orderId` | Identifies the order; different events for one order share its order ID and have distinct event IDs. Current demo source uses `DEMO-<tenant>-<runId>-<sequence>` so distinct run IDs represent new orders. This source update is not yet built into the recorded demo image or exercised by a run. |
| `occurredAt` | Time Orders successfully saved and accepted the order, in RFC3339 UTC; preserve across retries/replay. Publication and consumption times are separate. |

Preserve the original event when a later correction/cancellation occurs. Express that later transition as a separate event with a new event ID, the same order ID and its own transition time. These are agreed principles; correction/cancellation event types, schemas, linkage and Warehouse compensation are not implemented by the tested example.

Retain Registry group `orders-warehouse-sandbox`, artifact `order-created`, version `1`, its pinned content hash and artifact-only FULL validity/BACKWARD compatibility rules. The worksheet gives the exact hash. Orders proposes future changes; Warehouse reviews consumption impact; an authorized Registry writer publishes approved versions. Application owners coordinate schema-reference/code changes. Detailed rollout, compatibility validation and replay procedures remain open.

Keycloak/OIDC supplies Registry identity/roles. Kafka uses separate SCRAM identities and topic/group ACLs. Registry access grants no Kafka permissions; Registry rules do not automatically inspect Kafka values.

## 3. Receive your connection package

Platform supplies a reviewed connection document/configuration and secure credential references. This is a manual handoff, not an automatically generated download.

| Item | Tested sandbox reference |
|---|---|
| Placement and endpoint | Both roles in one Pod in `kaas-demo`; `kaas-dev-kafka-bootstrap.kaas-kafka.svc:9093` |
| Kafka security | `SASL_SSL`, SCRAM-SHA-512, supplied CA, certificate and hostname verification enabled |
| Topic and group | `kaas-sbx-a-events` / `kaas-sbx-a-events-group` |
| Credentials | Separate producer/consumer usernames and mounted password references; never secret values in Git |
| Schema access | Registry HTTPS API, exact group/artifact/version/hash and separate short-lived token files |
| Limits and support | Six-hour retention, one partition, RF2/minISR2, existing ACLs/quotas and the bounded demo envelope; role responsibilities above |

The [worksheet connection section](customer-journey/orders-warehouse-onboarding-worksheet.md#4-connection-and-credential-handoff) gives exact endpoint, Secret/ConfigMap and mounted-file references. Use the [disabled runtime template](../packaging/orders-warehouse/tenant-a.disabled.yaml) to inspect explicit Kafka and Registry trust paths; it does not enable execution.

Platform owns reachability, policy, certificate/trust configuration and controlled credential delivery. Application teams use supplied references, protect credentials and report failures; Operations coordinates investigation with Platform. Named custodians, access arrangements and rotation/revocation procedures remain open. The demo used just-in-time Registry tokens, with an observed 300-second lifetime and no automatic refresh loop. Separate token files used the same reader identity; they do not establish tenant-isolated Registry identities. Existing Secret names do not prove token validity.

Retain the existing approved network paths for the bounded example. Outside-cluster access and ongoing placement are separate decisions; the internal Kafka address is not an external endpoint. Keep certificate and hostname verification enabled. You do not need Kafka/OpenShift administrator access to use an approved client connection.

## 4. Publish Orders events

The tested source independently fetches exact v1 schema content for each role and verifies its hash. It serializes Avro into **`kaas-avro-envelope-v1`**, a JSON envelope containing the schema reference/hash and base64 Avro payload. The whole envelope is the Kafka value. This is the agreed demo format, not native Apicurio or Confluent serializer framing; standard serializer migration is a separate decision. Git and Registry do not carry the event data; clients send it directly to Kafka.

Retain the tested producer settings for the bounded demonstration: `acks=all`, producer idempotence disabled, zero native retries and one application send per event. Errors or ambiguous acknowledgements require reconciliation before a separately authorized retry. These are controlled-demo settings; ongoing buffering, retry and idempotence design remain deferred.

The bounded ceiling is four events totaling at most 16 KiB of Kafka values, within a 295-second Job deadline and maximum 300-second client-test envelope. The earlier demo values were 303 bytes each (1,212 total); the later role-by-role run used 295 bytes each (1,180 total). These are separate measured runs, not a changed traffic ceiling. This is not the broader up-to-2 MiB original-value envelope described by the sandbox profile. The demo producer has a 65,536-byte client ceiling; it does not exercise that larger envelope. Serialization/envelope overhead and effective client/broker limits must be considered for future size changes.

## 5. Consume and process in Warehouse

Retain the single-consumer, single-partition arrangement: exclusive use of an inactive, caught-up group and manual assignment to partition 0. Auto-commit and automatic offset storage are disabled. Warehouse verifies the envelope, decodes the event, writes and syncs a durable JSON receipt, then explicitly commits the next offset. Unexpected data stops processing. Ongoing partitioning, subscriptions, rebalances and scaling remain deferred.

Receipts are the demonstration's processing result. A real Warehouse database, automated recovery and exactly-once business processing remain separate designs. Preserve partial receipts, journal and offset evidence after interruption. Application owners reconcile outcomes, coordinated by Operations, before any separately authorized retry/replay. Do not overwrite receipts or reuse completed run directories.

The later run's [journal](demos/orders-warehouse-demo-20261204-1844/journey.jsonl) records schema resolution, four publication intents, broker ACKs, durable stores and explicit commits. An [exported Warehouse receipt](demos/orders-warehouse-demo-20261204-1844/demo-20261204-1844-0.warehouse.json) links its event ID/order ID to offset 6033; committed next offsets advanced through 6037. The [hash manifest](demos/orders-warehouse-demo-20261204-1844/SHA256SUMS) covers the journal and all four receipts. Historical offsets are results, not inputs for another run.

Six-hour retention can expire unread events. Budget pre-existing lag, outage and catch-up together. With RF2/minISR2 and `acks=all`, writes are unavailable when only one replica remains in sync. Neither retention nor offset commits alone guarantee no-loss or exactly-once business processing.

## 6. Change or get support

Application teams provide sanitized journal, receipts, errors and offset context. Operations combines this with service-health observations and coordinates investigation; Platform supplies relevant configuration, access and infrastructure findings. Include topic/group, event IDs, time range and business impact. Never include passwords or bearer tokens. External alert notifications are not configured; named responders/access and detailed support arrangements remain open.

In the [recorded role-by-role handoff](demos/orders-warehouse-demo-20261204-1844/README.md), Platform verified and replaced only the two expired Registry token Secrets through the delivery helper and reused CAs. The unique new Job ran once and was suspended after reconciliation; the two earlier Jobs' identities/resource versions/suspension were unchanged. Tokens were left to expire. These recorded actions are not authority for another replacement or run, nor a current credential-validity or health claim.

Retain demo journals/receipts on the existing evidence PVC, with exported copies and hashes in the shared workspace, under the minimum seven-day hold. Expiry does not authorize deletion. Named custodians, access arrangements, longer-term retention and telemetry remain open.

For topic/access/quota/retention changes, application teams submit reviewed Git requests and Platform authorizes manual sync through the existing owner. Keep this bounded example pinned to tested schema v1/hash; handle future schema changes through the ownership/review process above. No automatic retry, replay, credential replacement, resource change or new run is authorized by this guide.

The [operating contract](operating-contract.md) and [reviewed worksheet](customer-journey/orders-warehouse-onboarding-worksheet.md) provide the responsibility and deferred-item record. The [tested Orders/Warehouse example](../examples/orders-warehouse/README.md) provides source and disabled configurations. Its successful demonstration establishes the recorded bounded integration result; ongoing workload, production capacity and broader recovery remain separate work.
