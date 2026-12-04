# Phase 2 — evidence compute stopped, storage preserved

**Completed December 4, 2026:** the two existing evidence Deployments were scaled from one replica to zero after both archive copies were freshly verified. No service reinstall, test or later cleanup was performed. C8 executed the scoped change and returned its handoff to C0, who remains coordinator.

| Deployment in `kaas-demo` | Recorded UID | Replicas |
|---|---|---|
| `kaas-continuity-collector` | `03b0e229-7733-4d6f-93c8-dbf234842afb` | 1 → 0 |
| `kaas-r2-evidence` | `83db3eda-9250-404b-8283-36762b151c56` | 1 → 0 |

Current-object UID/resourceVersion/spec guards admitted only the replica field changes. Neither target had an Argo owner or autoscaler that would revert the change. Both settled at desired/actual/ready/available zero, with no evidence-serving Pods. Two Pods terminated normally through controller reconciliation; there were **no explicit DELETE requests**, force operations, finalizer changes or replacement workloads.

## Archive custody and access

Both copies were read and compared byte-for-byte at **08:01:29 Israel time (06:01:29 UTC)**, before scaling:

- Size: **15,236,120 bytes**.
- SHA-256: `7d70f8b4e4527edc383c49949f23b94c02a72a7f1e77838ee984f26064d47dba`.
- Workspace: `docs/reviews/kaas-cleanup-phase1-2026-12-03/phase1-archive.tar.gz` in the shared coordinator workspace.
- Sandbox: PVC `kaas-demo/kaas-r2-native-evidence`, file `/var/lib/r2/cleanup-archive/phase1-20261203-7d70f8b4e452.tar.gz`.
- Minimum sandbox hold remains **December 10, 2026, 18:07:54 Israel time** (`2026-12-10T16:07:54.936601+00:00`). It is not deletion authority.

The local hash matched again at closeout. After scale-down the sandbox data remains on its Bound PVC; it was not mounted or reread through a new Pod. The preserved Services currently have no evidence-serving Pods, so the evidence APIs are unavailable. Existing journals/exports were untouched. The full archive stays in its custody locations and is not copied into Git.

## Preservation at 08:04 Israel time (06:04 UTC)

- All **10 PVCs remained Bound** and all **10 PVs** retained their recorded identities/specifications.
- **8 Services**, **6 referenced ConfigMaps** and **69 Secret metadata records** were preserved. No Secret values were requested or persisted.
- **51 other resource fingerprints** were unchanged. Other Pod UIDs, container IDs and restart counts matched before/after.
- Kafka remained Ready; all **11 Argo Applications were Synced/Healthy** with unchanged identities/specifications/source pins. The seven clean service owners remain pinned to `328468f2ba7f7a41dfa61985d88e2362517a57f8`.
- No Jobs remained in the three inspected Job namespaces. Old build artifacts, support resources, topics/users, monitoring rules and notification routing were untouched.

These are saved execution observations, not a fresh cluster check made for publication. Existing evidence metrics may reflect zero available evidence replicas, as intended; they do not by themselves indicate a Kafka service outage. No HTTP/Kafka validation request was sent.

Derived scheduler requests released: **0.35 CPU and 256 MiB RAM**. This is reservation, not measured utilization or cloud-cost savings. All **3 GiB of evidence storage** remains allocated, and no storage was released.

## Reversible access restoration — not executed

Original state is one replica for each target, with images/templates/mounts/Services/credentials unchanged. A later explicitly authorized, UID/version-guarded change from zero to one can restore normal evidence access. Do not reapply an old test bundle, start helper workloads or use stale resourceVersions. No automatic restart or rollback occurred.

## Sanitized evidence

[Result](cleanup/phase2-2026-12-04/result.json), [archive verification](cleanup/phase2-2026-12-04/archive-verification.json), [scale receipts](cleanup/phase2-2026-12-04/scale-receipts.json), [preservation](cleanup/phase2-2026-12-04/preservation.json), [rollback record](cleanup/phase2-2026-12-04/rollback-not-executed.json) and [file fingerprints](cleanup/phase2-2026-12-04/sha256.json). Detailed sanitized execution receipts and the C8→C0 handoff remain in the shared workspace. The verified-TLS memory-only session was closed without persisting credentials.

**No later cleanup phase is authorized by this result.** Publishing it does not change replicas, data custody, live source pins or accepted A1–A7/production limitations. Future cleanup or evidence retrieval remains separately scoped work.
