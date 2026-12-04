# Orders to Warehouse image and runtime package

**Reviewed for the bounded demonstration; deferred items remain open.** This package supports the [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md), [conversation example](../../docs/customer-journey/conversation-example.md), [application README](../../examples/orders-warehouse/README.md) and [execution handoff](../../examples/orders-warehouse/RUNBOOK.md). It contains image/build records, disabled runtime templates and access-delivery references. Reading or publishing these assets authorizes no build, credential operation, deployment, sync or run.

## Recorded result and current source

The earlier corrected sandbox demo passed with four events, 1,212 Kafka value bytes, 10 seconds, offsets 6029→6033, lag zero and no missing, duplicate or unresolved records. Its [results, reconciliation and screenshots](../../docs/demos/orders-warehouse-owfix1-2026-12-04/README.md) remain unchanged. The later [role-by-role tenant-A run](../../docs/demos/orders-warehouse-demo-20261204-1844/README.md), `demo-20261204-1844`, separately passed with **four events, 1,180 value bytes, 11 seconds, offsets 6033→6037 and lag zero**. The two earlier Jobs and later role-by-role Job are suspended in their recorded end states; no fresh live-state claim is made.

Current source generates order IDs as `DEMO-<tenant>-<runId>-<sequence>`, with unique run IDs so separate runs represent new orders. Event IDs remain run-ID plus sequence. This source update compiled offline but has not been executed or built into an image. Both successful runs reused the tested image and its expressly accepted tenant/sequence-only `DEMO-a-<n>` order IDs; neither exercised the current source format. Existing image pins/results remain unchanged: do not use the old image expecting the new order-ID behavior.

The immutable reference for the recorded successful image, retained in disabled templates, is:

```text
image-registry.openshift-image-registry.svc:5000/kaas-demo/kaas-orders-warehouse@sha256:08dac328512fd6547578ff4ec92c0face4e9363b765f144ed00082cce03883f5
```

Its build used the `e220547` baseline plus exact locally corrected source bytes; historical records retain that accurate uncommitted-at-build description. Later publication did not change the build's provenance. A future image must deliberately bind the chosen current source commit/hashes, binary, build inputs and immutable image digest; original locks are not locks for the new order-ID source.

## Responsibilities

| Role | Agreed package and runtime handoff |
|---|---|
| Architect / service owner | Owns service scope, operating agreement and service-level decisions. |
| Platform owner | Technical configuration review/manual-sync authorization, approved network/trust and controlled credential delivery plus authorized renewal/replacement. Supplies runtime/service readiness findings through approved access. |
| Orders application team | Owns `OrderCreated`, producer behavior and proposed event changes; obtains Warehouse review for consumption impact and supplies delivery evidence. |
| Warehouse application team | Owns processing adjustments and durable receipts. Application owners reconcile partial outcomes before separately authorized retry/replay. |
| Operations | Routine observation, first response and incident coordination; combines application evidence with service-health observations and Platform findings. |

Contacts, support hours, backup/escalation, named custodians, access arrangements and exact request/approval route remain open. These assignments grant no access or operational authority. There is no separate domain-owner approval role for this example.

## Assets and their status

| Asset | Purpose and boundary |
|---|---|
| [tenant A](tenant-a.disabled.yaml) / [tenant B](tenant-b.disabled.yaml) | Separate existing-tenant alternatives pinned to the recorded successful image. Both remain suspended, false-armed and execution-disabled, with authority/readiness/baselines absent and no `-execute` argument. B is not an automatic second run or access to A. |
| [approval README](approval/README.md), [approval template](approval/tenant-a.disabled.yaml), [approval scope](approval/approval.disabled.json) | Historical bounded tenant-A preparation: route policy, permissions/free-space guard and evidence-export wrapper. Saved readiness/offsets are historical, not future-run inputs. The top-level tenant template is not identical to this wrapper/guard variant. |
| [delivery plan](delivery/delivery-plan.disabled.json), [delivery contract](delivery-contract.disabled.json), [delivery helper](delivery/prepare-delivery.py) | Disabled just-in-time reader-token/CA delivery preparation, without credential values. Fixed-name collisions or expiry require reconciliation and explicit authority, not silent overwrite. Dated helper-validation labels describe their recorded preparation scope. |
| [corrected build inputs](corrections/ow-live-01/build-inputs.json), [corrected lock](corrections/ow-live-01/source-lock.json), [image verification](corrections/ow-live-01/image-content-verification.json) | Exact historical correction build/image records, not a current-source build lock or permission to rebuild. |
| [application source](../../examples/orders-warehouse/README.md) | Current Go source and disabled application profiles, including the source-only run-specific order-ID change. |
| [initial build report](IMAGE-BUILD.md), [initial image result](image-result.json) | Earlier image history, superseded by the corrected image for the successful recorded demo. |
| [schema and delivery report](SCHEMA-DELIVERY.md) | Dated publication/delivery preparation. V1/rules publication completed; successful-run records describe later actual delivery. Do not treat dated pending steps as a new instruction queue. |
| [original lock](source-lock.json), [Dockerfile](Dockerfile), [disabled build](build.disabled.yaml), [context helper](prepare_context.py) | Original commit/hash-pinned build recipe without automatic triggers. The helper reads the lock's source commit through `git show` and verifies source/binary hashes; it does not automatically include working-tree changes. |

Historical preparation/checksum/build documents retain their original snapshot fields. A saved `image_built=false` or `NOT_RUN` field is not a global statement that the later successful image/demo never existed. Conversely, that successful result does not validate current changed source or a future delivery/run.

## Bounded runtime contract

Reuse existing tenant A: `kaas-sbx-a-events`, group `kaas-sbx-a-events-group`, separate producer/consumer SCRAM identities, existing Kafka/Registry trust and approved network paths. Two logical roles share one Pod in `kaas-demo`; receipts use existing PVC `kaas-r2-native-evidence` under an isolated Orders/Warehouse directory. The package installs no Kafka, Registry, Keycloak, topic, user or new PVC by itself.

Orders owns event meaning: it successfully saved a new order and accepted it for further processing, without asserting payment, stock reservation or shipment readiness. Warehouse reviews changes affecting consumption. Retain published `orders-warehouse-sandbox/order-created/1`, its worksheet hash and FULL/BACKWARD artifact rules; no schema republication is required. Retain `kaas-avro-envelope-v1` custom JSON/base64-Avro framing, separate from native Apicurio/Confluent SerDes.

Retain the bounded producer settings (`acks=all`, idempotence disabled, zero native retries, one send/event) and one consumer manually assigned to partition 0 with exclusive inactive/caught-up group use. Sync a durable JSON receipt before explicit offset commit. These are controlled-demo settings, not general production recommendations. Real Warehouse database, automated recovery, exactly-once business processing, ongoing workload/buffering/scaling and standard serializer migration remain separate design decisions.

The envelope is four records, each full Kafka value at most 4,096 bytes and at most 16 KiB total value bytes, excluding keys and protocol/TLS/replication overhead. Process bounds are 240 seconds cooperative/285 seconds hard exit; Job deadline is 295 seconds within the maximum 300-second client-test envelope. Main-container request is 100m CPU/256 MiB and limit 500m/512 MiB; init-container resources are separate. These settings are not ongoing capacity evidence.

## Recorded role-by-role package use and evidence

The [run report](../../docs/demos/orders-warehouse-demo-20261204-1844/README.md) records reuse of the approval template and exact tested image above under one-run authority, without rebuilding. Platform verified readiness and group Empty/committed=end 6033, replaced only two verified-expired Registry token Secrets through the delivery helper, and reused CAs. Developers checked schema/hash, topic/group and mounted references in uniquely named armed ConfigMaps; Operations started one new Job. No shipped template, historical source lock or existing GitOps owner was modified.

The [journal](../../docs/demos/orders-warehouse-demo-20261204-1844/journey.jsonl), [first receipt](../../docs/demos/orders-warehouse-demo-20261204-1844/demo-20261204-1844-0.warehouse.json), other receipts in the [evidence folder](../../docs/demos/orders-warehouse-demo-20261204-1844/) and [SHA256SUMS](../../docs/demos/orders-warehouse-demo-20261204-1844/SHA256SUMS) support four ACKs, durable receipts and explicit commits. Job start/completion were `2026-12-04T16:47:02Z` / `2026-12-04T16:47:13Z`; client exit zero, final group Empty/members zero/end=commit 6037/lag zero, with no missing, duplicate or unresolved records. This 1,180-byte result is separate from the earlier 1,212-byte result; the 16 KiB ceiling is unchanged.

Platform suspended only `kaas-orders-warehouse-demo-20261204-1844` after reconciliation. Earlier Job UIDs/resource versions/suspension were unchanged; tokens were left to expire. No Kafka/topic/user/ACL/quota, Argo, Keycloak or Registry configuration change or offset reset occurred. Originals remain under `/orders-warehouse/demo-20261204-1844` on the existing evidence PVC, with committed exports/hashes and a shared-workspace copy. Export used bounded Pod-log frames from synced files, without an independent post-exit remount/readback.

The report records completed delivery/runtime actions rather than pending instructions or general token-replacement authority. Historical offsets, readiness and token status are not future-run inputs or current health/validity claims. Checked-in templates remain disabled; any new image build or run still needs the separate scope and handoffs below.

## Future build and execution handoff

Follow the [runbook](../../examples/orders-warehouse/RUNBOOK.md) only under separate applicable authority. For new order IDs, first prepare and review current source/image binding; do not blindly reuse old source locks or the historical pinned binary. Builds, image publication and runtime execution are distinct actions requiring their authorized scope. No binary, extracted filesystem, local build context or registry authentication data belongs in Git.

Any future run needs a unique Job/maps/run directory, exact one-run scope/stop owner, current service/network/trust readiness, fresh Empty/caught-up group offsets, exclusive use and just-in-time Registry reader tokens. Keep completed attempts suspended and shipped templates disabled. Review the effective chosen template, including resource/admission settings and receipt permissions/free space; do not infer all guards from another template. The approval variant checks at least 1 MiB free space. Keep fail-closed behavior rather than repair ownership or traverse protected archives. Destination-specific route policy may need a reviewed update when DNS/IP changes.

Platform controls approved secret/trust delivery; applications protect references; Operations coordinates failures. The demo used two short-lived tokens for the same existing reader identity, not independently isolated Registry users. Observed token lifetime was 300 seconds; preparation targets at least 240 seconds remaining. No refresh loop exists. Existing fixed Secret names do not establish token validity or replacement authority; the historical successful run's explicit refresh did not make silent overwrite a general procedure.

Preserve partial journal/receipts/offsets on interruption. Application owners reconcile, coordinated by Operations with Platform findings, before separately authorized retry/replay. Retain evidence on the existing PVC plus workspace exports/hashes under the minimum seven-day hold; expiry grants no deletion authority. Named custody/access and longer-term retention remain open. Do not reset offsets, overwrite receipts, reuse armed maps, restart stopped evidence endpoints or unsuspend completed Jobs as an implicit repair.

Six-hour retention and RF2/minISR2 are reference settings, not an archive or standalone no-loss guarantee; `acks=all` writes can be unavailable with only one in-sync replica. Account for pre-outage unread age, outage and catch-up. The [operating contract](../../docs/operating-contract.md) and [operations guide](../../docs/operations.md) preserve the recovery and evidence boundaries. No demo, environment or `kaas-demo` change follows from this README update/publication.
