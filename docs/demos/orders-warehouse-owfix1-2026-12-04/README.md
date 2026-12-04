# Orders → Warehouse demo completed — December 4, 2026

**PASS for the bounded schema-aware sandbox journey:** four events published, consumed, Avro-decoded, stored durably and committed; no missing, duplicate or unresolved records.

| Result | Measured |
|---|---|
| Run / Job | owfix1-20261204-115639 / kaas-orders-warehouse-a-owfix1 |
| Job elapsed | 10seconds, within295second limit |
| Traffic | Four records ×303 value bytes = **1212bytes**, below16KiB budget |
| Schema | Registry orders-warehouse-sandbox/order-created/1, exact content hash pinned and resolved independently twice |
| Offsets | Start6029 → final end/commit6033; lag0 |
| Group after | Empty, members0 |
| Evidence | Journal + four Warehouse receipts exported with hashes; originals retained on existing PVC |
| End state | Both demo Jobs suspended; no active demo Pod; prior failure preserved |

## What the tenant journey did

1. The existing reviewed tenant-A topic, producer identity, consumer identity, ACLs and quotas were reused. No new Kafka topic/user or broker setting was needed.
2. Existing Keycloak reader credentials supplied two new short-lived API tokens. Expired tokens in the two approved Secrets were refreshed while retaining their object identities; no role, client, realm or lifetime change. The existing matching CA map and narrow Route policy were reused.
3. Orders and Warehouse independently retrieved OrderCreatedv1 from Apicurio over verified HTTPS and checked the agreed schema hash. Kafka access used separate TLS/SCRAM credentials.
4. Orders serialized each synthetic OrderCreated event as Avro in the agreed application envelope, published once with acks=all, and recorded its broker ACK and offset.
5. Warehouse read the exact expected record, verified bytes/reference and decoded the schema, wrote and fsynced its receipt, then committed the next offset. All four synthetic order receipts match the journal and broker offsets.
6. The wrapper exported fixed run files into bounded Pod-log frames. Workspace extraction preserved file bytes/hashes without restarting old collectors or deploying an exporter. Final metadata readback confirmed end=commit6033 and no group members.

| Warehouse order | Kafka record offset | Committed next offset | Full Kafka value bytes |
|---|---:|---:|---:|
| DEMO-a-0 | 6029 | 6030 | 303 |
| DEMO-a-1 | 6030 | 6031 | 303 |
| DEMO-a-2 | 6031 | 6032 | 303 |
| DEMO-a-3 | 6032 | 6033 | 303 |

The demonstration uses two logical application roles inside one Pod; Warehouse's business effect is a durable JSON receipt. It is not a production inventory database, capacity test, exactly-once database transaction or broad production acceptance. The explicit JSON/base64 Avro envelope is unchanged. Message IDs, receipts and per-stage hashes are in reconciliation.json and export/.

## Build and correction provenance

New immutable image: `image-registry.openshift-image-registry.svc:5000/kaas-demo/kaas-orders-warehouse@sha256:08dac328512fd6547578ff4ec92c0face4e9363b765f144ed00082cce03883f5`.

Binary SHA256: `965b3a376a445b5762d1cc24ca4d23faf8127ec6cb9a48132283aee3dd16e0c7`.

The source is base Git e220547 plus the local uncommitted OW-LIVE-01 correction. build-inputs.json and the source-lock embedded in the image pin the exact Go/module bytes; no nonexistent source commit is claimed. The already compiled corrected binary was reused, built into the pinned base with network disabled, inspected without application execution, then published through the existing TLS-verified registry tunnel and read back by digest. No new compilation/unit-test campaign was run in this build/run task.

OW-LIVE-01 is closed for this bounded live path: corrected consumer initialization and the full four-event journey passed. The original discarded constructor error cannot be recovered; this result does not alter the earlier failed attempt or claim sole historical causality.

## Evidence, custody and preserved state

Originals: kaas-demo/kaas-r2-native-evidence PVC, orders-warehouse/owfix1-20261204-115639/. Workspace second copy: export/, containing journal and four receipts plus export hashes. The source files were emitted from the container after fsync; no new Pod directly reread the PVC after termination. Preserve both copies at least7days; expiry is not deletion authority. Context binaries/extracted files remain local under *.local and are excluded from the report inventory intended for publication.

No Kafka/Registry schema/configuration/ACL/quota/resource budget changes, extra demo run, old collector restart or deletion occurred. Old failed Job is still suspended with original UID; new completed Job was suspended after capture. Immutable run maps retain the approved execution inputs. Refreshed tokens expire after300seconds; no credentials are stored in logs, screenshots or local evidence. Session/tunnel closed. The historical kaas-demo repository status and preexisting dirty-file hashes were preserved. No Git commit/push occurred.

## Screenshots

Actual browser captures show the schema, preserved prior attempt, new Job registration, completed Pod and completion log. Some OpenShift views use the existing narrow viewport. No successful UI was fabricated.

![Published schema](screens/01-order-created-schema.jpg)

![Completed corrected Pod](screens/04-corrected-pod-completed.jpg)

![Journey completion log](screens/05-journey-reconciled-log.jpg)

## Publication scope

This copy publishes the exact journal, receipts, log and screenshots, plus sanitized saved control-plane records. source-workspace-seal.json preserves the workspace inventory; sha256.json covers this published directory. Build records correctly describe the source as uncommitted at build time; this publication includes those exact corrected source bytes. No binary/context/registry-auth material is included. No cluster access or rerun accompanied publication.
