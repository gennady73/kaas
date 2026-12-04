# Operations guide

This guide is a concise runbook for the intended service. No command here has been executed against a cluster by the local preparation task.

## Normal ownership and observation

A named platform owner operates Kafka/KRaft, Registry/PostgreSQL, trust, GitOps changes and monitoring. Application owners operate clients and business processing. Keep contact/escalation/backup and evidence-retention choices in the environment record, not embedded in reusable manifests. The sandbox reference has no external alert routing; dashboard recording rules do not deliver notifications.

Observe broker/KRaft availability, ISR/offline partitions, storage use/latency, CPU/memory, Registry/database availability, certificate expiry and client lag/errors. The copied exporter retains the existing explicit sandbox-principal Produce/Fetch/Request mappings and prior scoped observations; no generic principal-matching change is introduced. Client-ID entities remain excluded by anchored matching. Broker gauges are not proof of all-message delivery.

## Change and upgrade

Review the exact environment diff and effective permissions. Pin a reviewed commit, manually sync only the named Application and observe resulting readiness. Do not enable auto-sync, prune, force/replace or a second owner for existing objects implicitly. Changes to retention, partition counts, credentials, metadata/binary versions and storage may be irreversible; a Git revert is not a complete rollback plan.

Keep operator InstallPlans/manual upgrades under explicit approval. Recheck the installed version compatibility/support path before any broker/operator/metadata upgrade. The source version/digests are traceability inputs, not permission to auto-upgrade or downgrade. Air-gap mirrors must include operator dependencies and related images, not just the four explicit service images.

## Incident and recovery

1. Identify impact, time, affected topic/group/schema and remaining retention margin. Freeze unrelated promotion. Preserve sanitized logs, configuration/source pins, ACK/receipt/commit accounting and offset observations.
2. Check underlying storage availability and inherited persistence contract before assuming a Kafka restart can recover data. No automatic Pod/PVC deletion, volume rebinding, cluster-ID reconstruction or full restart is prescribed here.
3. Choose a separately approved recovery action for the exact failure category. Restore normal service through supported mechanisms; preserve ambiguous outcomes and do not blindly repeat disruptive actions.
4. Reconcile acknowledged IDs/checksums against durable processing/commits and retained log offsets. Report missing/ambiguous/expired records distinctly. Observe stability and retain evidence under the environment custody policy.

The old sandbox passed one controlled quiescent follower-process restart. It does not prove leader failover, abrupt/full/infrastructure restart, VSAN/ODF media survival, database/Registry restore, uninterrupted client availability or production durability. No recovery driver, evidence sink, fault Job or test runner is part of this clean service repository.

## Rollback, backup and retirement

For a reversible configuration regression, prepare a reviewed revert to the known-good configuration and authorize a narrow manual sync. Evaluate data compatibility and the latest safe rollback point first. Never blindly downgrade Kafka metadata or assume reverting YAML restores expired/deleted events or database state.

Retained Kafka claims and the database PVC are not independent backups. Before production, establish the inherited infrastructure evidence plus appropriate Registry/PostgreSQL/identity backup-and-restore ownership, references and procedure. An export in the same workspace is not a separate failure-domain backup.

Retirement and cleanup require an explicit resource inventory, ownership/data-retention decision and separate deletion authorization. The original source preparation left existing resources unchanged. The later approved Phase 1 retired obsolete test Jobs/owned Pods while preserving the service and Argo Applications; its execution record is linked below.


## Historical-resource cleanup

[Phase 1 completed](cleanup-phase1-result.md): 56 inactive Jobs and 22 owned terminal Pods archived and removed. [Phase 2 completed](cleanup-phase2-result.md): both evidence Deployments at zero after archive verification; Services/configuration/credentials and all PVCs/PVs remain. Evidence APIs are unavailable while scaled down. The [remaining cleanup plan](cleanup-plan.md) and original inventory do not authorize further cleanup or data release.

[Phase 3 completed](cleanup-phase3-result.md): observer Application retired without cascading and both unused AppProjects removed. Observer credentials, all service/evidence dependencies and every PVC/PV retained. Other support/access/storage disposition remains outside this completed scope.

[Phase 3B completed](cleanup-phase3b-result.md):two immutable archives created/read back before 47exact ConfigMap removals. All26 heldmaps, service/evidence/credential/storage dependencies retained. Raw archives remain local plus approved namespace custody copies, not Git. [Remaining housekeeping](cleanup-remaining.md) is optional; no automatic follow-on action.

[Phase 3C completed](cleanup-phase3c-result.md): archive verified before two terminal Build Pod removals. Build/image/credential/evidence/storage resources retained; expected orphan ConfigMap metadata effects recorded. Cleanup is complete for current scope. For the next bounded integration/test, use [sandbox readiness](sandbox-readiness.md); no test is authorized by this document.
