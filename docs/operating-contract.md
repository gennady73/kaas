# Operating contract

This contract records the responsibilities and service boundaries agreed in the [Orders/Warehouse worksheet](customer-journey/orders-warehouse-onboarding-worksheet.md), version 0.14: **Reviewed for the bounded demonstration; deferred items remain open.** The [conversation example](customer-journey/conversation-example.md) shows the handoffs; the [user guide](tenant-onboarding.md) and [operations guide](operations.md) explain application use and incident handling.

The scope is the tested bounded demonstration on the existing sandbox, reusing tenant A. The earlier demo reconciled four events, 1,212 Kafka value bytes, in 10 seconds at offsets 6029→6033, with lag zero. The later [role-by-role tenant-A run](demos/orders-warehouse-demo-20261204-1844/README.md), `demo-20261204-1844`, separately reconciled **four events, 1,180 value bytes, 11 seconds and offsets 6033→6037**, with lag zero. Orders and Warehouse are two logical roles in one executable/Pod, using durable JSON receipts.

This agreement does not establish ongoing application capacity, a production SLA or qualification of another environment. The two earlier Jobs and later role-by-role Job are suspended in their recorded end states; shipped templates remain disabled. No fresh live-state observation is asserted. Both successful runs reused the tested image and its old `DEMO-a-<n>` order IDs; the newer run-specific order-ID source still has not been image-built/run.

## Accountable roles

| Role | Agreed ownership | Required handoff |
|---|---|---|
| Architect / service owner | Service scope, operating agreement and service-level decisions. | Maintain the agreed responsibilities and boundaries for Platform, Operations and applications. |
| Platform owner | Technical configuration review and authorization of manual Argo CD sync; service network reachability/policy, certificate/trust configuration and controlled credential delivery plus authorized renewal/replacement. | Supply reviewed settings and secure credential references to applications, and configuration/access/infrastructure findings to Operations. |
| Orders application team | `OrderCreated` definition and producer behavior; application requirements/change requests. | Propose event changes, obtain Warehouse review for consumption impact, protect credentials and provide sanitized delivery evidence. |
| Warehouse application team | Consumption-impact review and processing adjustments; durable application outcome and progress. | Supply receipts/errors/offset evidence and participate with Orders in reconciliation before separately authorized retry/replay. |
| Operations | Routine service observation, first response and incident coordination. | Combine application evidence with service-health observations; involve Platform for infrastructure/configuration/access issues and application owners for processing outcomes. Coordinate reconciliation. |

All roles have contacts to be assigned. Named custodians, access arrangements, support hours, backup, escalation and the exact request/approval route remain open. Role assignments grant no new permissions. Authorized Registry writers publish approved schema versions; that technical capability does not replace Orders ownership or Warehouse review.

## Service and application agreements

| Subject | Agreement for the bounded demonstration | Deferred or conditional boundary |
|---|---|---|
| Provisioning and changes | Reuse existing tenant-A topics/users/ACLs/quotas. Applications submit Git requests; Platform reviews configuration and authorizes manual sync of a pinned revision through the existing Argo owner. | Requests are manual documentation, not an automated provisioning API or portal. No auto-sync, prune, force/replace or duplicate ownership is implied. |
| Event meaning | `OrderCreated` means Orders successfully saved a new order and accepted it for further processing. It asserts no payment completion, stock reservation or shipment readiness. Orders owns the event; Warehouse reviews changes affecting consumption. | Later correction/cancellation is a separate event with new event ID, same order ID and its own transition time. Event types, schemas, linkage and compensation implementation remain open. |
| IDs and time | Preserve event ID and business-transition time across retries/redelivery/replay. Different business events have different event IDs; events for one order share its order ID. Retain run-ID/sequence event IDs and unique run IDs; current demo source uses `DEMO-<tenant>-<runId>-<sequence>` order IDs to represent new orders per run (source-only change, not yet image-built/run); `occurredAt` is RFC3339 UTC. | Ongoing ID generation is deferred. Demo timestamps and synthetic orders do not prove integration with an actual Orders database. |
| Schema and serialization | Retain tested Registry `orders-warehouse-sandbox/order-created/1`, its worksheet content hash, FULL validity/BACKWARD compatibility rules and `kaas-avro-envelope-v1` JSON/base64-Avro framing. Each role independently checks exact schema content. | Standard serializer migration, detailed rollout, compatibility validation and replay procedures remain separate design work. Registry does not inspect arbitrary Kafka values automatically. |
| Access and placement | Retain one Pod in `kaas-demo`, internal Kafka TLS/SCRAM with exact topic/group ACLs, and Registry HTTPS via existing approved paths. Platform supplies controlled credentials/trust; applications protect and use references; Operations coordinates failures. | Registry OIDC and Kafka SCRAM permissions are separate. Demo Registry tokens are short-lived with no automatic refresh loop. Named custody, access and rotation/revocation procedures remain open; ongoing placement and outside-cluster access are separate decisions. |
| Rates and sizes | Four events totaling at most 16 KiB of Kafka values; 295-second Job deadline within the maximum 300-second client-test envelope. Keep existing quotas and client/broker limits. | Ongoing traffic, maximum event size, processing delay, peak/concurrency envelope and production sizing remain open. The tiny demo does not exercise the broader up-to-2 MiB original-value envelope. |
| Delivery and processing | Producer `acks=all`, idempotence disabled, zero native retries and one application send/event. Single consumer manually assigns partition 0 with exclusive inactive/caught-up group use. Sync the durable JSON receipt before explicit offset commit; unexpected data stops processing. | These are controlled-demo settings, not general production recommendations. Ongoing buffering/retries/idempotence, subscriptions/rebalances/scaling, real Warehouse database, automated recovery and exactly-once business processing remain separate designs. |
| Incidents and reconciliation | Preserve partial journal, receipts, ACK/commit context and offsets. Application owners reconcile outcomes, coordinated by Operations; Platform supplies service findings. Reconcile before any separately authorized retry/replay. | No automatic offset reset, receipt overwrite, completed-run-directory reuse, credential replacement or disruptive repair is authorized. Detailed ongoing recovery procedures remain open. |
| Monitoring and evidence | Applications provide sanitized journal/receipts/errors/offsets; Operations joins these with service health. Retain receipts/journals on the existing evidence PVC and exported copies/hashes in the shared workspace under the minimum seven-day hold. | Broker gauges alone do not prove business completion. External alert notifications are not configured. Named custodians/access, longer-term telemetry/retention and workload-based thresholds remain open. Hold expiry grants no deletion authority. |

Existing sandbox quota fields include producer 64 KiB/s and consumer 256 KiB/s rates at broker/principal scope; they are not tenant-global throughput guarantees. Serialized envelope/batch overhead, effective client/broker limits and quota windows matter for any later size/rate change. The worksheet records the exact configuration references.

## Recorded role-by-role result and evidence

The [run report](demos/orders-warehouse-demo-20261204-1844/README.md) records the roles acting under separate one-run authority: Platform checked readiness and replaced only the two verified-expired Registry token Secrets through the delivery helper, reusing CAs; developers checked schema/topic/group/mounted references and unique runtime inputs; Operations started the new Job once. Orders published with `acks=all`; Warehouse decoded, synced receipts and explicitly committed. Reconciliation matched four ACKs, receipts and commits, with final group Empty/members zero/end=commit 6037/lag zero and no missing, duplicate or unresolved records. Platform then suspended only the new Job; the two earlier Jobs retained their identities, resource versions and suspended state. Tokens were left to expire.

The [journal](demos/orders-warehouse-demo-20261204-1844/journey.jsonl), [example receipt](demos/orders-warehouse-demo-20261204-1844/demo-20261204-1844-0.warehouse.json), remaining receipts in the [evidence folder](demos/orders-warehouse-demo-20261204-1844/) and [SHA256SUMS](demos/orders-warehouse-demo-20261204-1844/SHA256SUMS) provide the exported record-level evidence. Keep this result distinct from the earlier demo; historical offsets are outcomes, not another run's baseline. The source/image/schema references and exact run resources are recorded in the report.

Evidence originals remain on the existing PVC under `/orders-warehouse/demo-20261204-1844`, with committed exports/hashes and a shared-workspace copy under the agreed minimum seven-day hold. Export used bounded Pod-log frames emitted from synced files; no independent post-exit PVC remount/readback was performed. Hold expiry grants no deletion authority. Named custody/access and longer-term retention remain open.

The run reused existing tenant/schema/configuration and did not exercise new tenant onboarding, schema evolution, fault recovery or a real Warehouse database. No Kafka/topic/user/ACL/quota, Argo, Keycloak or Registry configuration change, offset reset or image rebuild occurred. The token replacement and unique runtime creation/start/suspension were expressly authorized for that run; the report and this contract grant no authority to repeat them.

## Retention durability and recovery

The sandbox profile uses RF2/minISR2, six-hour retention and TLS/SCRAM. With `acks=all`, writes can be unavailable when only one replica is in sync. Keep this conditional availability consequence explicit; do not weaken ISR/acknowledgements as an implicit repair.

Six-hour retention is not an archive or a zero-loss guarantee. Application owners must account for pre-outage unread age, outage/recovery and catch-up within retained history. Platform preserves the agreed replication/ISR/storage configuration and identifies inherited infrastructure persistence responsibilities. Applications handle ACK outcomes, durable processing and replay correctly; Operations coordinates observation and reconciliation.

The no-loss objective and documented three-hour recovery target are retained. Their failure scope, inherited storage-survival evidence and operational procedures must be explicit for the target; the four-event result does not qualify them. Existing scoped evidence includes one controlled quiescent follower-process restart. Broader restart/storage recovery, Registry/database restore, 24-hour continuity and production capacity remain unqualified. PVC retention and workspace exports are not independently verified backups across failure domains.

## New tenant agreement to complete

Copy and complete this section for a new tenant, retaining a reviewed version with the environment’s tenant records and linking the [tenant request](../tenants/template/request.yaml.template). Use **OPEN** for unresolved entries. These are fields to agree manually, not a provisioning API. Do not copy the demo’s credentials, names, quotas, sizing or support commitments as defaults. This unfilled section grants no access, deployment or execution authority.

| Agreement item | New tenant entry | Accountable role / review |
|---|---|---|
| Tenant, environment and service mode | OPEN — tenant identifier; environment; shared or dedicated service; business purpose. | Service owner and Platform. |
| Owners and contacts | OPEN — producer/consumer teams, event owner, service owner, Platform approver, Operations responder, backup and contact routes. | Participating teams; service owner maintains the record. |
| Event contract | OPEN — business trigger/exclusions; event/order identity and time semantics; corrections/cancellations; event owner and affected-consumer reviewers. | Producer/event owner with affected consumer review. |
| Schema and wire contract | OPEN — format/framing; Registry URL/group/artifact/version; compatibility policy; publication authority; rollout/replay agreement. | Application owners and authorized Registry writer; Platform operates Registry. |
| Topic and consumer groups | OPEN — exact topic/group names, partitioning/key/ordering/concurrency, replication/ISR and effective auto-creation policy. | Applications request; Platform reviews and configures. |
| Workload and limits | OPEN — measured/estimated/unknown activity; concurrent/peak envelope; sizes including serialization/batch overhead; quotas/backpressure and storage/resource budget. | Applications supply needs; Platform reviews capacity/limits. |
| Retention and replay | OPEN — retention and expiry behavior, maximum unread age/delay, outage plus catch-up budget, required business archive. | Applications and Platform; service owner reviews commitments. |
| Placement, access and trust | OPEN — application networks/listeners/routing; Kafka identities/ACLs; Registry authorization; trust; secret references and controlled delivery/renewal/revocation ownership. No secret values. | Platform with application owners. |
| Application delivery and effects | OPEN — ACK/retry/idempotence/ambiguous-outcome policy; durable producer buffering; consumer persistence/commit/deduplication/replay behavior. | Application owners. |
| Availability, no loss and recovery | OPEN — objectives, supported failure categories, timing boundaries, inherited persistence owner/evidence, backup/restore responsibilities and accepted limitations. | Service owner, Platform and application owners; Operations coordinates response. |
| Observation and support | OPEN — signals/queries, existing versus missing recording/alert coverage, application evidence, thresholds, notification route, support hours, escalation and response commitments. | Operations coordinates; Platform/applications supply their observations. |
| Evidence and data custody | OPEN — locations, named custodians/access, retention/hold, export/backup and separately authorized disposal. | Service owner with Operations and application owners. |
| Change and approval | OPEN — request route, technical approver, Git repository/path/Argo owner, manual-sync authority, change window and rollback/reconciliation plan. | Applications request; Platform authorizes configuration; service owner owns service-level agreement. |
| Review and acceptance | OPEN — agreement version/date, decisions accepted by which roles, deferred items, acceptance criteria/evidence and next review trigger. | Service owner and participating teams. |

For another tenant, no-loss and recovery commitments require explicit failure scope, dependencies and application responsibilities. Record an unresolved agreement as OPEN rather than silently weakening an objective or promoting the bounded demo result to acceptance. Tenant onboarding requires completion of applicable handoffs, not familiarity with historical qualification archives.

## Open handoffs and authority

The bounded-demonstration review is complete. Contacts/custodians, support/access/approval arrangements, detailed operational procedures and longer-term evidence policy remain open. Ongoing workload, application persistence/recovery, scaling and serializer evolution remain deferred rather than prerequisites for documenting the tested example.

For another environment or ongoing production use, the service owner and participating teams must complete the applicable support, access, resource, backup, retention and failure-scope agreements. Do not silently inherit sandbox settings as guarantees.

Document review and publication authorize no new run, deployment, sync, traffic, credential operation, recovery action, deletion or recurring automation. The environment and `kaas-demo` remain unchanged by this contract update.
