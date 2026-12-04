# Orders → Warehouse single demo — December 4, 2026

**INCOMPLETE: the single approved attempt stopped at consumer initialization, before publishing any Kafka event. No retry was run.** Issue OW-LIVE-01.

| Item | Result |
|---|---|
| Run | ow-20261204-113933; source9f6cfe9; one Job, one Pod |
| Duration | 16seconds Job start→Failed; main container approximately1second (saved API snapshots have0–1second resolution); within295second Job limit |
| Prepared traffic | Four events / <=16KiB values |
| Actual traffic | Zero publish intents, sends, ACKs, receipts and commits; zero Kafka value bytes |
| Group before/after | Empty, members0; committed=end6029, lag0; no offset movement |
| Storage | Init completed successfully; new run directory and fsynced journal created; no chown/chmod/delete command |
| Registry | Both roles retrieved exact OrderCreatedv1 schema; content hash matched |
| Stop | STOP consumer_init; client exit1, backoff0; terminal Job suspended afterwards |
| Evidence | Partial journal exported byte-for-byte from base64 Pod-log frame; original retained on PVC; four receipt files absent because no records were attempted |

This is not an end-to-end PASS. The four planned messages were not sent, not lost. No claim of business processing, delivery or no-loss qualification is made. Reconciliation and identities are in reconciliation.json, offset-before/after.json, runtime-status.json and pod-identity.json.

## What worked

Fresh namespace/PVC/Kafka/network/offset readiness was reused/refreshed narrowly. Exact Route destinations unchanged. Named narrow NetworkPolicy, immutable arming/runtime maps, suspended Job and just-in-time reader-token/CA delivery were deployed under owner approval. One unsuspend started the Job. A nonpersistent admission preview added OnRootMismatch ownership policy; admitted UID/GID/fsGroup1000770000. Original service/image/source/ACL/quota/topic settings were not changed. The pinned image pulled; the bounded init passed and created only the approved new directory. Both schema GETs succeeded through the approved HTTPS path with the delivered CA and tokens. The new log evidence wrapper exported the partial journal successfully.

## What failed and next smallest correction

The source returns the generic consumer_init label when native NewConsumer fails, losing its underlying diagnostic. Static inspection identifies a likely size-configuration inconsistency: fetch.max.bytes is explicitly65536 while native message.max.bytes is left at its default. The pinned Linux librdkafka archive contains the invariant `fetch.max.bytes must be >= message.max.bytes`. That is a candidate, not a verified causal diagnosis; no extra constructor test or live attempt was run to establish it.

Next: correct the consumer buffer configuration and expose only a sanitized native error code, build the revised image and request one bounded retry. Preserve this failed attempt and journal. Do not change broker/topic limits, credentials, Registry policy or quotas as an implicit fix. The existing token Secrets will expire and cannot be silently reused for a later run; replacement needs explicit scope. No source correction, rebuild or retry occurred in this task.

## Evidence and state

Original journal: kaas-demo/kaas-r2-native-evidence PVC at orders-warehouse/ow-20261204-113933/journey.jsonl. Workspace copy: export/journey.jsonl, SHA256 in reconciliation.json/export/export.json. The PVC file was not reread through a new Pod after exit. Export uses the exact bytes emitted by the running wrapper from the fsynced file. Preserve both copies for at least7days; no deletion scheduled. Raw kubeconfigs/passwords/tokens were never saved locally. Token/CA delivery receipts contain only names/UIDs/expiry/public CA hash.

Job kaas-orders-warehouse-a-e907775 is terminal Failed and suspended with no active Pod. Immutable maps retain this approved attempt's armed inputs as historical evidence. Public CA map, expiring token Secrets and narrow route policy remain; no cleanup/deletion was authorized. Old evidence services remain0, all PVC/PVs preserved; no old validation Job was recreated. Local source templates in kaas remain disabled/unchanged, and kaas-demo repository status/preexisting dirty-file hashes match the before snapshot. Memory-only session closed. No commit or push.

## Actual screenshots

Screenshots are original browser captures. They show actual service/run states, including failure; no successful Orders/Warehouse UI is fabricated. Some OpenShift views use a narrow existing browser viewport. No screenshot includes credentials.

1. [Kafka service before the run](screens/01-kafka-service-before.jpg).
2. [Published OrderCreated schema](screens/02-order-created-schema.jpg).
3. [No demo Jobs before deployment](screens/03-no-demo-jobs-before.jpg).
4. [New demo Job registered/started](screens/04-demo-job-started.jpg).
5. [Pod result: Error, zero restarts](screens/05-demo-pod-result.jpg).
6. [Application log: exit1 and exported partial journal](screens/06-application-stop-log.jpg).

![Published OrderCreated schema](screens/02-order-created-schema.jpg)

![Actual demo outcome](screens/05-demo-pod-result.jpg)

## Publication note

This directory publishes sanitized saved evidence and original screenshots. No live check or rerun accompanied publication. The source-workspace-seal.json retains the original workspace hashes; sha256.json covers this published copy, including its shortened readiness snapshot and clarified timestamp wording. The token/CA delivery receipt describes delivery before the Job was unsuspended; it contains only object identities and expiry times. No credential values are included.
