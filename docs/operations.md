# Operations guide

Operate the existing KaaS service using the responsibility split in the [reviewed Orders/Warehouse worksheet](customer-journey/orders-warehouse-onboarding-worksheet.md) and [conversation example](customer-journey/conversation-example.md). The worksheet is **Reviewed for the bounded demonstration; deferred items remain open.** This guide describes observation, handoffs and controlled procedures; it authorizes no new run, sync, credential operation or environment change.

The earlier Orders/Warehouse bounded demo reconciled four events, 1,212 Kafka value bytes, 10 seconds and offsets 6029→6033, with lag zero. The later [role-by-role tenant-A run](demos/orders-warehouse-demo-20261204-1844/README.md), `demo-20261204-1844`, separately reconciled **four events, 1,180 value bytes, 11 seconds and offsets 6033→6037**, with lag zero. Both use two logical roles in one executable/Pod and durable JSON receipts as the Warehouse result.

The two earlier Jobs and the later role-by-role Job are suspended in their recorded end states; checked-in templates remain disabled. These are saved outcomes, not a fresh health assessment. The later run reused the specified tested image and its accepted `DEMO-a-<n>` order IDs; the newer run-specific order-ID source still has not been image-built/run. Ongoing workload, real database, automated recovery and broader production qualification remain separate work.

## Ownership and handoffs

| Role | Agreed responsibility | Handoff |
|---|---|---|
| Operations | Routine service observation, first response and incident coordination, including connectivity/certificate/access failures. | Combine application evidence with service-health observations; involve Platform for infrastructure/configuration/access issues and application owners for processing outcomes. Coordinate reconciliation. |
| Platform owner | Technical configuration review and authorization of manual Argo CD sync; network reachability/policy, certificate/trust configuration and controlled credential delivery plus authorized renewal/replacement. | Supply configuration, access and infrastructure findings to Operations and approved settings/credential references to applications. |
| Orders / Warehouse application teams | Orders owns `OrderCreated`; Warehouse reviews consumption-impacting changes and owns processing adjustments. Teams operate clients, protect credentials and own business outcomes. | Provide sanitized journal, receipts, errors and offset context. Reconcile outcomes before separately authorized retry/replay. |
| Architect / service owner | Service scope, operating agreement and service-level decisions. | Maintain agreed boundaries and responsibility assignments across the roles. |

Contacts, support hours, backup, escalation, exact request/approval route, named custodians and access arrangements remain open. Role assignments grant no new permissions. Do not infer a staffed support commitment from the running sandbox. The [operating contract](operating-contract.md) records broader service obligations; the worksheet records the bounded-demo agreements and deferred details.

## Normal observation

Operations observes broker/KRaft availability, ISR/offline partitions, storage use/latency, CPU/memory, Registry/PostgreSQL availability and certificate expiry, working with Platform on component issues. Application teams supply delivery/processing errors, lag and remaining replay margin. Broker gauges alone do not establish business completion.

The [monitoring configuration](../platform/monitoring/README.md) includes exporter collection, PodMonitor and recording rules, with explicit sandbox-principal Produce/Fetch/Request mappings. External alert routing is not configured; recording rules do not deliver notifications. Dashboard/query access, application telemetry access, longer-term retention and workload-based thresholds remain open.

### Recording rule coverage

The repository’s [broker recording rules](../environments/sandbox/monitoring/recording-rules/resources.yaml) define six recorded series. This is source coverage, not a claim that every observation listed above has a rule or that the live series are currently healthy. Existing OpenShift monitoring may offer additional raw metrics; confirm availability and access rather than assume it.

| Observation | Recording rule in this repository | Additional observation needed |
|---|---|---|
| Broker scrape health / expected metric families | `kaas:broker_scrape_problem`, `kaas:broker_family_missing` | These detect scrape/family problems against the three-broker reference; they are not a full service-health check. |
| Under-minimum ISR / under-replicated partitions | `kaas:broker_under_min_isr`, `kaas:broker_under_replicated` | Correlate with partition/broker state and client outcomes. |
| Offline partitions / active controllers | `kaas:broker_offline_partitions`, `kaas:broker_active_controllers` | Controller-count observation alone does not establish full KRaft quorum health or recovery. |
| Full KRaft quorum health / controller progress | None beyond the controller-count proxy above. | Platform’s approved status/diagnostic path; do not infer quorum health from count alone. |
| Storage use and latency; CPU and memory | None. | Platform infrastructure/workload monitoring, with access and queries still to be established. |
| Registry/PostgreSQL availability; certificate expiry | None. | Platform component health and certificate inventory/expiry observations. |
| Client lag / oldest unread age / replay margin | None. | Application/group progress and retained-offset/time observations. |
| Delivery/processing errors, ACKs, durable receipts and commits | None. | Application journal/receipts/errors/offset context and reconciliation. |
| Principal quota rates / throttling / request time | None. The [exporter configuration](../environments/sandbox/monitoring/collection/resources.yaml) supplies raw metric mappings rather than recording rules for these. | Approved raw-metric queries; configured mappings do not prove current samples or client impact. |

No alert rule is defined in these component manifests. Recording rules and exporter mappings do not provide notification routing. Workload thresholds, queries/access and longer-term coverage remain open; this table creates no monitoring configuration.

For the example, retain existing one-Pod placement in `kaas-demo`, the internal Kafka TLS/SCRAM endpoint and Registry HTTPS through approved paths. Platform owns those network/trust settings. Registry authorization and Kafka authorization are separate: a Registry role grants no Kafka read/write permission. Demo Registry tokens were delivered just in time, with an observed 300-second lifetime and no automatic refresh loop. Existing Secret names establish neither token validity nor authority to read or replace credentials. Named custodians and rotation/revocation procedures remain open.

## Demo boundaries and processing evidence

Use the [worksheet](customer-journey/orders-warehouse-onboarding-worksheet.md) for exact topics, groups, credential references, image and schema pins. Keep the tested schema v1/content hash and `kaas-avro-envelope-v1` framing for this example. Orders owns event meaning; Operations does not redefine it during an incident.

The producer uses `acks=all`, idempotence disabled, zero native retries and one application send per event. Warehouse manually assigns partition 0, requires exclusive inactive/caught-up group use, disables auto-commit/store and syncs its receipt before committing the next offset. These are retained bounded-demo settings, not general production recommendations. The example does not implement automated crash resume, group balancing or exactly-once business processing.

The demo ceiling is four events totaling at most 16 KiB of Kafka values, within a 295-second Job deadline and maximum 300-second client-test envelope. A successful four-event result is not ongoing capacity evidence. No rerun, unsuspension, offset reset, new consumer or credential refresh follows from reading this guide.

### Recorded role-by-role handoff

The [run report](demos/orders-warehouse-demo-20261204-1844/README.md) follows the acting roles from readiness to suspension. Platform verified readiness and Empty/caught-up group state at offset 6033, replaced only the two verified-expired Registry token Secrets through the delivery helper, and reused CAs. Developers checked the schema pin, topic/group and mounted references for the unique run configuration. Operations started the new Job once; Orders published and Warehouse synced receipts before explicit commits.

The [journal](demos/orders-warehouse-demo-20261204-1844/journey.jsonl) records four publication intents, broker ACKs, durable stores and offset commits, followed by reconciliation. The [first receipt](demos/orders-warehouse-demo-20261204-1844/demo-20261204-1844-0.warehouse.json) links its event/order/schema/hash to offset 6033; next commits progressed through 6037. All four receipts are available in the [evidence folder](demos/orders-warehouse-demo-20261204-1844/), and [SHA256SUMS](demos/orders-warehouse-demo-20261204-1844/SHA256SUMS) covers the five exported files. Job start/completion were `2026-12-04T16:47:02Z` / `2026-12-04T16:47:13Z`; client exit was zero, final group Empty/members zero/end=commit 6037/lag zero, with no missing, duplicate or unresolved records.

After reconciliation, Platform suspended `kaas-orders-warehouse-demo-20261204-1844`. The two earlier Jobs retained their UIDs, resource versions and suspended state; tokens were left to expire. No Kafka/topic/user/ACL/quota, Argo, Keycloak or Registry configuration change, offset reset or image rebuild occurred. These recorded actions do not authorize future token replacement/start or establish current credential validity, component health or recording-rule coverage. Historical offsets are not another run's baseline.

## Incident and recovery

1. **Operations establishes impact.** Record time range, business impact, topic/group/schema and remaining retention margin; coordinate a hold on unrelated promotion. Application teams supply sanitized errors, event IDs, ACK/receipt/commit context and offset observations. Never include passwords or bearer tokens.
2. **Platform supplies service findings.** Correlate infrastructure, Kafka, Registry/database, configuration/source pins, trust and access observations with application evidence. Check storage availability and the inherited persistence dependency before assuming restart can recover data. Do not automatically delete Pods/PVCs, rebind volumes, reconstruct cluster identity, restart the whole service or expand permissions.
3. **Preserve uncertain outcomes.** Retain partial journal, receipts and offsets. A send failure may follow Kafka acceptance; receipt persistence may precede an uncertain commit. Do not overwrite receipts, reuse completed run directories, reset offsets or commit past unexpected data as an implicit repair.
4. **Application owners reconcile, coordinated by Operations.** Match intended IDs/hashes and ACK offsets to durable receipts, committed next offsets and retained log offsets. Distinguish missing, duplicate, ambiguous and expired records. Obtain separate authorization for the exact retry, replay or service-recovery action; automated recovery is not implemented by the demo.
5. **Record the outcome and custody.** Preserve source/image/schema identities, available process/exit information and evidence hashes. Report reconciled progress and remaining uncertainty; check stability through the approved observation path. A green Pod or Healthy Argo Application alone does not prove delivery.

Six-hour retention is not an archive or a zero-loss guarantee. Account for pre-outage unread age, outage/recovery and catch-up together. RF2/minISR2 with `acks=all` can make writes unavailable when only one replica is in sync; do not lower ISR or weaken acknowledgements as an automatic repair. The no-loss objective and documented three-hour recovery target require explicit failure scope and inherited infrastructure persistence responsibilities. The target alone does not guarantee that already-old unread records survive recovery and catch-up.

Existing scoped evidence includes one controlled quiescent follower-process restart. It does not establish leader/full/infrastructure restart, storage-media survival, Registry/database restore or production durability. The bounded application package is an integration demonstration, not an automated fault/recovery service. Detailed recovery, compatibility validation and replay procedures remain open as separate design work.

## Change and upgrade

Applications submit topic/access/quota/retention requests; Platform reviews the exact diff, effective permissions and impact, pins an approved commit and authorizes manual sync through the existing owning Application. Observe resulting readiness. Do not implicitly enable auto-sync, prune, force/replace or a second owner. Named approval contacts and the exact maintenance/change route remain open. Retention, partitions, credentials, storage and metadata/binary changes require explicit consequence and rollback review; Git revert alone cannot reverse every effect.

For future schema changes, Orders proposes the definition and Warehouse reviews consumption impact. An authorized Registry writer publishes approved versions; application owners coordinate schema-reference/code changes. Retain tested v1/hash for the bounded example. Registry BACKWARD compatibility is not business approval or proof of application rollout/replay behavior. Standard serializer migration remains a separate decision.

Keep operator InstallPlans/manual upgrades under explicit approval. Verify installed-version compatibility and support paths before a broker/operator/metadata change. Source versions/digests do not authorize upgrades or downgrades. Air-gap planning must include operator dependencies and related images.

## Evidence retention backup and retirement

Retain demo journals and receipts on the existing `kaas-demo/kaas-r2-native-evidence` PVC, with exported copies and hashes in the shared workspace, under the minimum seven-day hold. Expiry grants no deletion authority. Named custodians, access arrangements and longer-term evidence/telemetry retention remain open. Preserve existing locations; no new storage, evidence service or automation is selected.

For the role-by-role run, originals remain under `/orders-warehouse/demo-20261204-1844` on that PVC; [committed exports and hashes](demos/orders-warehouse-demo-20261204-1844/README.md#evidence) are also available in the repository and shared workspace. Export used bounded Pod-log frames emitted from synced files, without an independent post-exit PVC remount/readback. Keep that evidence boundary explicit when using the result.

Retained Kafka claims and the database PVC are not independent backups. Before ongoing production use, establish inherited infrastructure evidence and appropriate Registry/PostgreSQL/identity backup-and-restore ownership and procedures. Workspace exports support the agreed demo custody arrangement; do not treat them as an independently verified failure-domain backup.

For reversible configuration regressions, prepare a reviewed revert and obtain authorization for narrow manual sync after checking data compatibility and safe rollback points. Reverting YAML does not restore expired/deleted events or database state, and metadata downgrades must not be assumed safe.

Retirement requires an inventory, ownership/data-retention decision and separate deletion authorization. Historical cleanup is not a normal service-use prerequisite or permission for further deletion. Stopped historical evidence endpoints need not be restarted to use the service; any retrieval or restart requires its own authorized scope. Preserve the suspended demo Jobs and existing artifacts. See [sandbox readiness](sandbox-readiness.md) for preparation inputs if a later bounded run is separately requested; neither that document nor this guide authorizes execution.
