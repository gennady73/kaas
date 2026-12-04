# Orders to Warehouse onboarding and connection worksheet

Worksheet, version 0.14, December 4, 2026. Application owners, the platform owner and operations can use this together to complete the handoff for the existing sandbox. Companion: [customer conversation example](conversation-example.md).

**Review status: Reviewed for the bounded demonstration; deferred items remain open.** User confirmed this status on December 4, 2026. This closes the bounded-demonstration document review and authorizes no new run or environment change.

**Scope SET by user: bounded demonstration only.** Ongoing application workload requirements remain OPEN and deferred; they are not prerequisites for documenting this tested example. Future-use decisions below remain explicit discussion items rather than requirements to extend the demonstration.

**The bounded Orders/Warehouse example is tested and successful.** The earlier recorded demo reconciled four events, 1,212 Kafka value bytes and offsets 6029→6033 in 10 seconds, with lag zero. The later [role-by-role tenant-A run](../../docs/demos/orders-warehouse-demo-20261204-1844/README.md), `demo-20261204-1844`, reconciled four events, **1,180 Kafka value bytes**, offsets **6033→6037** and lag **0** in **11 seconds**. Its report follows the role handoffs and links the journal, four receipts and hashes.

Both runs used two logical application roles in one executable/Pod and the existing tested image. The later run expressly reused its old `DEMO-a-<n>` order IDs; the newer run-specific order-ID source still has not been image-built/run. This worksheet reuses existing tenant-A settings and authorizes no further topic, identity, deployment or run.

Status labels: **SET** = existing repository configuration or documented procedure; **TESTED** = exercised by the successful bounded example; **OPEN** = decision or named handoff still required for ongoing application use. SET values describe the sandbox reference, not a fresh health observation.

## 1 Service ownership and purpose

| Item | Current entry | Status and accountable role |
|---|---|---|
| Business need | Orders announces that it has successfully saved a new order and accepted it for further processing; Warehouse independently records processing progress. | SET by user. |
| Tenant boundary | Both roles use tenant A. Tenant B is a separate alternative, not Warehouse's access to tenant A. | SET. Platform owner. |
| Orders application owner | Orders application team — contact to be assigned. | **SET by user — Application developer/tenant (Orders) role. OPEN — contact assignment.** |
| Warehouse application owner | Warehouse application team — contact to be assigned. | **SET by user — Application developer/tenant (Warehouse) role. OPEN — contact assignment.** |
| Event/domain owner | Orders application team owns `OrderCreated`; Warehouse review is required for changes affecting consumption. | **SET by user**, including the event meaning below. Correction/cancellation principles are agreed below; implementation details remain OPEN. |
| Service owner | Architect / service owner — contact to be assigned. Owns service scope, operating agreement and service-level decisions. | **SET by user. OPEN — contact assignment.** |
| Configuration approver | Platform owner — contact to be assigned. Owns technical configuration review and authorization of manual Argo CD sync. Orders/Warehouse application teams submit requirements and change requests. | **SET by user. OPEN — contacts and exact request/approval route.** Role assignment grants no new permissions. |
| Operations responder | Operations — contact to be assigned. Owns routine service observation, first response and incident coordination; involves Platform for infrastructure/configuration issues and Orders/Warehouse for application issues. | **SET by user. OPEN — contact route, support hours, backup and escalation.** External alert notifications are not configured. |

Handoff: the service owner gives both application owners an agreed ownership and support record. The application teams supply business impact and contacts.

## 2 Event and processing agreement

| Item | Sandbox setting or behavior | Remaining agreement |
|---|---|---|
| Event definition | Avro record `example.orders.OrderCreated`, string fields `eventId`, `orderId`, `occurredAt`. `OrderCreated` records that Orders has successfully saved a new order and accepted it for further processing. It does not assert payment completion, stock reservation or shipment readiness. | **SET by user — business trigger and exclusions.** Correction/cancellation principles are agreed below. |
| Corrections and cancellations | Preserve the original `OrderCreated`. Express a later correction or cancellation as a separate business event with a new `eventId`, the same `orderId`, and `occurredAt` for that later transition. Orders owns the definitions; Warehouse reviews changes affecting consumption and defines adjustments to its processing. | **SET by user — principles. OPEN — event names, schemas, linkage to corrected events, ordering and Warehouse compensation behavior.** These event types and behaviors are not implemented by the tested example. |
| Event ID | Orders assigns a unique `eventId` to each business event and preserves it across retries, redelivery and replay. A different business event receives a new ID. For the bounded demonstration, retain tested run-ID plus sequence generation and require unique run IDs. | **SET by user — rules and bounded-demo generation. OPEN/deferred — ongoing application ID format/generator.** |
| Order ID | `orderId` identifies the order. Multiple events concerning the same order retain that order ID and have distinct event IDs. Current demo source generates synthetic order identifiers as `DEMO-<tenant>-<runId>-<sequence>`, so unique run IDs represent new orders across runs. This source update has not been run; the prior successful image used tenant/sequence-only order IDs. | **SET by user.** Ongoing ID generation remains deferred. |
| Event time | `occurredAt` records when Orders successfully saved and accepted the order, in RFC3339 UTC. Preserve it across retries and replay; publication and consumption times are separate. | **SET by user — OrderCreated business-transition time.** |
| Registry reference | Group `orders-warehouse-sandbox`, artifact `order-created`, version `1`. | SET and TESTED. |
| Schema content pin | `f08db9122ec7daca094ec164403f1611af554a792779922f326ff43a36084c50` | TESTED. Go JSON decode/re-encode hash; not Avro parsing canonical form. |
| Artifact rules | FULL validity; BACKWARD compatibility. Retain the tested v1 schema and content hash for the bounded demonstration. | **SET by user for the bounded example.** Orders proposes future changes; Warehouse reviews consumption impact. Detailed rollout, compatibility validation and replay procedures remain OPEN as separate design work. |
| Wire format | `kaas-avro-envelope-v1`: JSON containing schema group/artifact/version/hash plus base64 Avro payload. The entire envelope is the Kafka value. | **TESTED and SET by user — retain for the Orders/Warehouse example.** Standard serializer migration remains a separate design decision. |
| Schema lookup | Each role independently retrieves and checks exact v1 content at startup. No auto-registration or `latest` lookup. | TESTED. Registry validates schema publication; application code validates event content. |
| Warehouse effect | Exclusive per-event JSON receipt, file and directory sync, then explicit next-offset commit. | **TESTED and SET by user for the bounded demonstration.** Real Warehouse database, automated recovery and exactly-once business processing remain separate design decisions. |
| Ordering and concurrency | Retain a single consumer and single partition for the bounded demonstration. Manually assign partition 0 and require exclusive use of an inactive, caught-up group. | **TESTED and SET by user for the bounded demonstration. OPEN/deferred — ongoing partitioning, subscriptions, rebalances and scaling design.** |

Definition: [order-created-v1.avsc](../../examples/orders-warehouse/order-created-v1.avsc). Implementation: [main.go](../../examples/orders-warehouse/main.go).

Handoff: Orders owns and approves the event meaning and wire contract, with Warehouse review required for changes affecting consumption. An authorized Registry writer manages approved versions. Platform provides Registry operation and access; no separate domain-owner approval role is assigned.

## 3 Tenant request and service configuration

| Setting | Existing sandbox value | Meaning for the application |
|---|---|---|
| Kafka cluster / namespace | `kaas-dev` / `kaas-kafka` | Existing service; application workloads use `kaas-demo`. |
| Tenant GitOps owner | `openshift-gitops/kaas-sbx-tenants-a` | Reviewed changes use the existing Application and authorized manual sync. |
| Catalog source | `environments/sandbox/tenants/a/resources.yaml` | Existing topic/user definitions; no second owner. |
| Events topic | `kaas-sbx-a-events` | Assigned Orders/Warehouse example stream. |
| Consumer group | `kaas-sbx-a-events-group` | Exact literal group authorized for this consumer. |
| Partitions / replicas / minimum ISR | `1` / `2` / `2` | With `acks=all`, writes are unavailable if only one replica is in sync. |
| Retention / cleanup | `21600000` ms = six hours / `delete` | Budget existing unread age + outage + catch-up within retained history. |
| Topic/broker record ceiling | `3145728` bytes = 3 MiB | Protocol/batch ceiling; not a promise of 3 MiB application values. |
| Broker replica fetch ceiling | `4194304` bytes = 4 MiB | Replication setting; applications still need compatible client limits. |
| Automatic topic creation | `false` | Request topic changes through reviewed Git. |
| Producer identity | `kaas-sbx-a-producer` | Existing Write/Describe access to A events and audit; cluster IdempotentWrite permission. |
| Consumer identity | `kaas-sbx-a-consumer` | Existing Read/Describe access to A events/audit and their literal groups. |
| Producer quota fields | Producer byte rate `65536`, consumer byte rate `65536`, request percentage `5`. | Preserve existing principal settings; not a tenant-global rate guarantee. |
| Consumer quota fields | Producer byte rate `65536`, consumer byte rate `262144`, request percentage `5`. | Same boundary; do not infer application throughput from configured quotas. |

**SET by user — retain the bounded demonstration scope. OPEN and deferred — ongoing traffic/activity, maximum serialized value size, tolerable processing delay and peak/concurrent envelope.** The tested example used four 303-byte values. Its bounded ceiling is four values totaling at most 16 KiB, within a 295-second Job deadline and maximum 300-second client-test envelope; the broader sandbox guide describes an up-to-2 MiB original-value envelope. Neither sets a business workload requirement. The example producer itself has a 65,536-byte client ceiling and is not configured to exercise 2 MiB values. The existing one-partition tenant-A bundle is the demonstration reference; ongoing sizing and suitability remain open.

For a new stream, the application team submits [request.yaml.template](../../tenants/template/request.yaml.template); platform fills partitions, groups, ACLs, quotas and placement as needed using the [topic](../../tenants/template/topic.yaml.template) and [user](../../tenants/template/user.yaml.template) templates. This is a manual PR/review procedure, without a provisioning portal. The present example reuses the existing bundle.

Handoff: platform confirms approved identifiers, limits and readiness, then supplies the connection package below. Sources: [tenant-A configuration](../../environments/sandbox/tenants/a/resources.yaml), [Kafka configuration](../../environments/sandbox/kafka/resources.yaml).

## 4 Connection and credential handoff

All object references below are names and paths, never credential values. Mount references are in the disabled [tenant-A runtime template](../../packaging/orders-warehouse/tenant-a.disabled.yaml).

| Item | Sandbox connection setting or mounted reference | Status / responsibility |
|---|---|---|
| Bootstrap | `kaas-dev-kafka-bootstrap.kaas-kafka.svc:9093` | TESTED internal address. Platform supplies reachability. |
| Kafka security | `SASL_SSL`; `SCRAM-SHA-512`; certificate and hostname verification enabled. | TESTED. Developer preserves verification. |
| Kafka CA | `kaas-demo` ConfigMap `kaas-r2-cluster-ca`, key `ca.crt` → `/credentials/kafka-ca/ca.crt` | Runtime reference. Platform owns trust delivery and renewal. |
| Producer password | `kaas-demo` Secret `kaas-sbx-a-producer`, key `password` → `/credentials/kaas-sbx-a-producer/password` | Runtime reference. Separate producer username as above. |
| Consumer password | `kaas-demo` Secret `kaas-sbx-a-consumer`, key `password` → `/credentials/kaas-sbx-a-consumer/password` | Runtime reference. Separate consumer username as above. |
| Registry API | `https://kaas-c5-registry-api.apps.ocp.rddgh.sandbox3088.opentlc.com/apis/registry/v3` | TESTED. Separate HTTPS trust and authorization from Kafka. |
| Registry CA | ConfigMap `kaas-orders-warehouse-registry-ca`, key `ca.crt` → `/credentials/registry-ca/ca.crt`, in `kaas-demo` | Runtime template supplies this explicit path; standalone disabled JSON leaves the override empty. Use explicit approved trust in the completed handoff. |
| Orders Registry token | Secret `kaas-orders-warehouse-orders-registry-token`, key `token` → `/credentials/registry-orders/token`, in `kaas-demo` | Two separately issued demo tokens use the same existing `c5-reader` identity with read role/API audience; they are not independent tenant identities. |
| Warehouse Registry token | Secret `kaas-orders-warehouse-warehouse-registry-token`, key `token` → `/credentials/registry-warehouse/token`, in `kaas-demo` | Same boundary. Short-lived tokens used at startup. |
| Network placement | Retain both logical roles in one Pod in `kaas-demo`, using Kafka’s internal TLS endpoint, the Registry HTTPS route and existing approved network paths. Kafka internal listener permits namespace peers `kaas-kafka` and `kaas-demo`. | **SET by user for the bounded demonstration.** Ongoing application placement and outside-cluster access remain separate decisions. |
| Network and trust ownership | Platform owner owns network reachability, policy and certificate/trust configuration. Application teams use supplied endpoints and trust settings. Operations coordinates connectivity or certificate incidents with Platform. | **SET by user for the bounded demonstration.** No new access or resource change is authorized by this assignment. |

The bounded example used just-in-time Registry token delivery. Observed token lifetime was 300 seconds; delivery preparation targets at least 240 seconds remaining. No automatic refresh loop is implemented. Kafka SCRAM credentials and Registry OIDC tokens are independent; Registry permission does not grant Kafka access.

**SET by user — credential responsibility for the bounded demonstration:** Platform owner owns controlled credential/trust delivery and any authorized renewal or replacement. Orders/Warehouse application teams use the supplied references, protect credentials and report access failures. Operations coordinates access-failure investigation with Platform. This responsibility split grants no credential access or change authority.

**OPEN — named custodians, detailed rotation/revocation procedures and the documented approved retrieval/delivery method; ongoing application behavior on expiry or trust changes is deferred.** Define a supported noninteractive identity flow if ongoing applications require one; none is invented here. Existing Secret names do not establish current token validity.

Handoff: platform gives developers a reviewed settings document and access to only their approved secret references. Developers acknowledge trust, expiry and reconnect requirements without copying credentials into Git.

## 5 Application integration and tested behavior

| Concern | Tested example behavior | Ongoing application decision |
|---|---|---|
| Producer delivery | Retain `acks=all`, disabled producer idempotence, zero native retries and one application send per event. Errors or ambiguous acknowledgements require reconciliation before a separately authorized retry. | **TESTED and SET by user for the bounded demonstration. OPEN/deferred — ongoing buffering, retry and idempotence design.** These controlled-demo settings are not general production recommendations. |
| Consumer progress | Auto-commit/store disabled; decode and persist receipt before committing next offset. Unexpected data stops processing. | **OPEN — failed-record handling, deduplication and safe replay/resume with the actual Warehouse store.** |
| Reconnect / concurrency | Retain the tested short-lived, exclusive single-consumer/single-partition arrangement for the bounded demonstration; no subscription-based group balancing or concurrent consumers are demonstrated. | **SET by user for bounded scope. OPEN/deferred — ongoing partitioning, subscriptions, rebalances, reconnect/backoff and scaling design.** |
| Processing visibility | Local journal links intent, ACK, receipt and commit to stable event IDs. Application teams provide sanitized journal, receipts, errors and offset context. Operations combines application evidence with service-health observations and coordinates investigation; Platform supplies relevant configuration, access and infrastructure findings. | **SET by user for the bounded demonstration.** Retain existing evidence locations. **OPEN — named custodians, access arrangements and longer-term telemetry design.** |

The immutable tested image reference is:

```text
image-registry.openshift-image-registry.svc:5000/kaas-demo/kaas-orders-warehouse@sha256:08dac328512fd6547578ff4ec92c0face4e9363b765f144ed00082cce03883f5
```

The demo stores receipts on existing PVC `kaas-demo/kaas-r2-native-evidence`, under an isolated Orders/Warehouse directory mounted at `/evidence/orders-warehouse`. **SET by user — retain durable JSON receipts as the bounded demonstration’s Warehouse processing result.** Preserve partial receipts, journal and offset evidence after an interruption. Application owners reconcile outcomes, coordinated by Operations, before any separately authorized retry or replay. Do not reuse a completed run directory or overwrite receipts. Real Warehouse database, automated recovery and exactly-once business processing remain separate design decisions.

**SET by user — evidence arrangement for the bounded demonstration:** retain receipts and journals on the existing evidence PVC, with exported copies and hashes in the shared workspace, under the existing minimum seven-day hold. Hold expiry does not authorize deletion. Named custodians, access arrangements and longer-term retention policy remain OPEN. No new storage, evidence service or automation is selected.

The earlier successful demo reconciled four ACKs/receipts/commits at offsets 6029→6033. The later role-by-role run separately reconciled four ACKs/receipts/commits at **6033→6037**, with no missing, duplicate or unresolved records. Its [journal](../../docs/demos/orders-warehouse-demo-20261204-1844/journey.jsonl), [example receipt](../../docs/demos/orders-warehouse-demo-20261204-1844/demo-20261204-1844-0.warehouse.json) and [hash manifest](../../docs/demos/orders-warehouse-demo-20261204-1844/SHA256SUMS) provide the exported evidence; all four receipts are listed in the [run folder](../../docs/demos/orders-warehouse-demo-20261204-1844/README.md).

For the later run, Platform verified/deleted only the two expired Registry token Secrets and delivered fresh reader tokens, reusing CAs; the new armed maps/Job used a unique run ID. The new Job was started once and suspended after reconciliation; the two earlier Jobs retained their UIDs, resource versions and suspended state. Tokens were left to expire. These are saved run facts, not permission for future replacement/start or a fresh validity/health claim. Historical offsets are not inputs for another run; checked-in runtime templates remain disabled.

Handoff: developers supply client configuration, processing/replay design and telemetry to operations. The tested example is an integration reference; it does not implement a production inventory transaction or automated crash resume.

## 6 Normal operation changes and incidents

| Situation | Application action | Platform / operations action | Decision to complete |
|---|---|---|---|
| Normal operation | Observe send failures, durable processing, lag and oldest unread age. | Observe broker/KRaft availability, ISR, offline partitions, resource/storage pressure, Registry/database health and certificate expiry. | Application evidence ownership is agreed above for the bounded demonstration. **OPEN — named custodians, dashboard/query and evidence access arrangements, longer-term telemetry design.** |
| Lag or throttling grows | Bound buffering/retries; report topic/group, impact and remaining replay margin. | Review quotas, resource health and retention exposure; coordinate admission or reviewed changes. | **OPEN — thresholds and action owners based on the agreed workload.** |
| Schema changes | Keep the bounded demonstration pinned to tested v1 and its content hash. Orders proposes future changes; Warehouse reviews consumption impact. Application owners coordinate changes to schema references and code. | An authorized Registry writer publishes approved versions; Platform operates Registry access and persistence. | **SET by user for the bounded example. OPEN — contacts, detailed rollout, compatibility validation and replay procedures.** |
| Topic/access/quota changes | Submit a reviewed Git request with impact and desired settings. | Authorized owner reviews diff, pins commit and manually syncs the existing owning Application. | **OPEN — named approver and maintenance/change route.** |
| Incident | Supply time range, event IDs, sanitized errors, topic/group and ACK/receipt/commit context; preserve uncertain outcomes. | Diagnose service dependencies; coordinate supported recovery and record reconciliation with application owners. | **OPEN — responder/backup/escalation and application replay authority.** |

Six-hour retention is not an archive. The no-loss objective requires correct ACK handling, durable processing and replay responsibilities alongside service/infrastructure persistence. The documented three-hour recovery target does not guarantee unread events will survive without accounting for their pre-outage age and catch-up time. Recovery scope, dependency ownership and support commitments must be explicit for ongoing use.

Current service monitoring includes exporter collection, PodMonitor and recording rules. External alert delivery is not configured. Operations must arrange observation responsibility rather than assume dashboard rules send notifications. [Operations guide](../../docs/operations.md).

## 7 Review and next handoff

The bounded-demonstration review is complete. Agreed decisions and remaining deferred handoffs are summarized below; the roles above retain responsibility for their parts:

1. Role ownership is agreed above; assign contacts, support hours, backup, escalation and the request/approval route.
2. Event meaning, ID/time rules, correction/cancellation principles and the existing v1 wire contract for this example are agreed above. Ongoing ID format/generator, correction/cancellation implementation details and any standard serializer migration remain open; bounded-demo identifiers use unique run IDs; current source additionally includes the run ID in each order ID, pending a future image build and separately authorized run.
3. Bounded demonstration scope is agreed. Defer ongoing workload/latency/retention requirements and assessment of the existing one-partition tenant-A bundle for ongoing use.
4. Credential responsibility split is agreed for the bounded demonstration; named custodians and rotation/revocation procedures remain open. Bounded-demonstration placement and network/trust ownership are agreed; defer ongoing placement, outside-cluster access and credential lifecycle design.
5. Durable demo receipts, reconciliation before separately authorized retry/replay, evidence retention and telemetry/incident responsibility splits are agreed. Real database, automated recovery, exactly-once business processing and detailed ongoing procedures remain deferred.

**Reviewed for the bounded demonstration; deferred items remain open.** Remaining contacts, operational handoffs and future-use implementation details stay explicitly open. Review completion does not authorize another run, deployment, sync, traffic, credential refresh, environment change or change to `kaas-demo`. The two earlier Jobs and later role-by-role Job are suspended in their recorded end states; no new live-state claim is made.

## Source and validation record

Prepared from local `kaas` commit `2657bee731158f323bb90549cd9aa683cdcdde8a`: customer guides, operating contract, tenant templates, sandbox Kafka/tenant-A manifests, Orders/Warehouse source and disabled runtime package. Successful example: December 4, 2026; [saved reconciliation](../../docs/demos/orders-warehouse-owfix1-2026-12-04/reconciliation.json). The later role-by-role result and five exported evidence files plus hashes were published in `kaas` commit `eba60bcd66400661fce1eec11b8a31da9558151e`. Keep its 1,180 bytes/11 seconds/6033→6037 distinct from the earlier 1,212 bytes/10 seconds/6029→6033 result. These links support the tested status; historical reports are not onboarding prerequisites.

Validation: offline source/configuration and saved-result inspection, with local document/link checks. No current health, reachability, Secret validity or free-capacity check is asserted. No new test, environment change or `kaas-demo` change. User authorized Git publication of this worksheet and the conversation example. Unresolved decisions are explicitly marked OPEN above.
