> Current source uses `DEMO-<tenant>-<runId>-<sequence>` order IDs with unique run IDs. Existing image pins and saved results predate this source-only update. Do not run the old image expecting the new format; a reviewed rebuild and separate execution authorization are required.

> **Current status:** schema v1/rules publication is complete. Use the [schema/delivery update](../../packaging/orders-warehouse/SCHEMA-DELIVERY.md) for prepared token/CA delivery and remaining runtime steps; older publication instructions below are reproduction guidance. Runtime remains disabled.

# Future execution handoff — held

**Preparation only. Do not execute from this document without a later scoped owner instruction.** Both profiles ship with `execution_enabled=false`; the binary also requires an explicit `-execute` flag before reading configuration or constructing clients. Authority/run ID, baseline offsets, fresh readiness time and exclusive-use approval are intentionally absent. No deployment/image is supplied.

## Inputs still required before a bounded demonstration

1. Application owners accept the proposed OrderCreated v1 semantics and the explicit JSON-envelope/Avro wire format. This proposes a fresh named schema; it does not repurpose ContinuityRecord.
2. Approve the small artifact publication and bounded tenant-A application run. B is an optional alternative, not required to demonstrate Orders→Warehouse. No quota, ACL, broker or topic change is proposed.
3. Obtain fresh service/Argo health (including disposition of the previously observed repository checkout warning; its historical record is in the shared coordinator workspace at `docs/walkthroughs/service-capture-2026-12-04/`), Registry trust/permissions, inactive group/offsets and an exclusive no-other-writer window. Populate exact baseline offsets and RFC3339 readiness time no more than two minutes before client start. A missing/dead group stops this implementation; do not silently loosen the gate or invent an offset.
4. Publish schema/rules through an approved Registry writer session using the disabled request document as a reviewable plan. On any name collision, stop for review. GET exact version as writer/reader, verify the canonical hash and unchanged relevant policies. No DELETE, global-rule or Keycloak change.
5. Supply two approved short-lived Registry API tokens as read-only files, with sufficient remaining validity for the bounded run. Separate Orders and Warehouse token files express separate access responsibilities. Existing c5-writer/c5-reader identities are possible sandbox references; no automated noninteractive grant is assumed. Choose an approved token-delivery method without posting tokens in chat/Git/logs. No new Keycloak users or privileges are needed by this source.
6. Deliver existing Kafka CA and tenant producer/consumer passwords to the configured files. Saved candidate references: `kaas-demo/kaas-r2-cluster-ca` ConfigMap key `ca.crt`, and same-namespace `kaas-sbx-a-producer` / `kaas-sbx-a-consumer` Secret key `password` (or B equivalents). Verify current source/destination/trust separately at execution time. Do not assume a shell on this workstation resolves internal Kafka DNS; execution placement must be in the approved application network. Future image/runtime build, digest pin, admission, DNS/egress and Registry-route reachability remain to be prepared, without changing existing ACLs.
7. Supply a persistent, writable state directory with enough space (propose >=1 MiB), outside protected archive paths, and an approved export/custody location. Directory parent must exist. No PVC is created or mounted, and neither stopped evidence Deployment is restarted by this package. Any such deployment/resource action needs separate scope. Build a target-compatible image/binary before deployment; the local Linux compilation alone is not an image.

## Later controlled order

- Record the accepted schema/wire contract, image/source pin, authority, traffic ceiling, stop owner/window and baseline evidence.
- Publish/read back the schema/rules first. Fill a separate private run-config copy; never enable the shipped disabled profiles or put credentials in configuration.
- Confirm the existing events group is Empty, committed=end, topic has one partition, no backlog and exclusive ownership. No group/offset reset.
- Prepare one candidate runtime with only selected tenant credentials, two Registry tokens, Kafka CA and isolated persistent state. Review its effective diff/permissions/budget before deployment. No Kubernetes manifest in this directory is applied automatically.
- Execute once only under the later approval. The executable's interfaces are `-config <private-run-config>` and `-execute`; they are described here, not invoked during preparation.
- Preserve exit code, process/image identity, start/end times, stage journal, four receipts and pre/post offsets. Reconcile all four intended IDs, wire hashes, ACK offsets and committed next offsets. Expected final end and commit = initial end+4, no unrelated records, missing/duplicate/uncertain outcomes zero. Capture current group state after process exit. Preserve/export a second copy with hashes.
- A successful scoped demo demonstrates agreed-schema serialization, publication, deserialization and durable example receipts. It is not production acceptance or exactly-once business processing. Do not run a second time merely to replace an inconclusive result.

## Stop and recovery

Stop on unavailable/mismatched schema or CA, denied/expired token, nonempty group, changed baseline, foreign records, receipt/evidence failure, ambiguous ACK/commit, time limit or owner stop. The process handles SIGTERM/SIGINT cooperatively and has a hard exit. It sends no further application records after an observed error; a previously enqueued delivery can still complete. No automatic retry or deletion occurs.

Keep the partial run directory and offset evidence. Determine which sends reached Kafka and which receipts were persisted before approving any replay. Do not skip unread data, commit past a failure, delete a receipt, reset the group, change a password, enlarge quotas or touch protected archives as an implicit repair. The example refuses run-directory reuse; a separate reviewed recovery/resume change is needed after an interrupted run.

## End-user screenshot sequence for a future approved run

| Stage | What to show | What it means |
|---|---|---|
| Request | Existing tenant YAML + manual Argo application tree | Reviewed topic/access operating contract; no new provisioning claimed |
| Agree | OrderCreated artifact, v1 content and artifact rules in Registry | Shared event definition and controlled evolution |
| Authenticate | Registry role/realm mapping, with no tokens/credentials visible | Keycloak authorizes schema access; Kafka SCRAM is separate |
| Publish | Journal schema pin, publish intent and broker ACK | Orders used the agreed schema and Kafka acknowledged an event |
| Process | Warehouse JSON receipt plus matching event ID/offset | Warehouse deserialized and stored its example business effect |
| Complete | Offset commit, final reconciliation and process exit evidence | Bounded journey completed within its stated limits |

Current service screenshots remain reference material only. No screenshot of an application run exists yet; do not label the qualification ContinuityRecord schema as OrderCreated.
