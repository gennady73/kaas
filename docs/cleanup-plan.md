# Sandbox cleanup plan — review only

**Phase 1 completed under explicit owner approval:**56 inactive Jobs and22 owned terminal Pods removed after archiving; KaaS, evidence services and all PVCs preserved. See the [execution result and December 4 refresh](cleanup-phase1-result.md). **Phase 2 also completed December 4:** both archive copies verified, then only the two evidence Deployments scaled to zero; all storage preserved. See the [Phase 2 result](cleanup-phase2-result.md).

The remaining support/storage work is proposed only; the separately approved three-object Phase 3 Argo retirement is now complete as recorded below. The original planning inventory below used read-only API requests and executed no cleanup; the later Phase 1 authority/result is recorded separately. Publication does not authorize further stopping, deletion, testing or notifications.

## Original inventory before Phase 1

| Resource group | Observed | Proposed treatment |
|---|---:|---|
| Test Jobs | **56**, all inactive; 40 suspended | Archive required execution evidence, then retire an explicitly approved list with owned terminal Pods |
| Existing Job-owned Pods | 22 across the test namespaces | Included with their Job after any unique logs/emptyDir evidence is accounted for |
| Evidence compute | 2 Deployments, 2 Services, 2 running Pods | Reversible stop after export review; keep data PVCs |
| Evidence storage | 2 PVCs, 3 GiB total | **Keep**; separate retention/storage-release decision later |
| Argo Applications | 11 | **Keep 10** service/platform dependencies; review only `kaas-r3-config-observer` for retirement |
| Build/image history | 8 Builds, 7 BuildConfigs, 7 ImageStreams | Later review only; 2 build Pods are distinct from Job Pods; no image pruning in the first cleanup |

The separate `kaas-r3-negative-peer` namespace contains one additional suspended security-test Job, explaining why earlier primary-namespace snapshots counted 55. There are no CronJobs in the inspected namespaces. Exact names, UIDs, phase gates and metadata-only support inventory are in [the cleanup inventory](cleanup-inventory-2026-12-03.json). This is not an executable delete list.

## Keep the service and its owners

**Protect all 26 active service objects** from the new `kaas` source at full pin `328468f2ba7f7a41dfa61985d88e2362517a57f8`, and their generated broker/controller/entity-operator/CruiseControl, Registry/PostgreSQL, networking, credential/trust and storage dependencies.

Keep these 10 Argo Applications:

- `kaas-demo-kafka`, `kaas-c5-postgres`, `kaas-c5-registry`;
- `kaas-demo-observability`, `kaas-dashboard-recordings`;
- `kaas-sbx-tenants-a`, `kaas-sbx-tenants-b`;
- `kaas-demo-operator`, `kaas-c5-operator`, **`kaas-demo-monitoring-platform`**.

The last three still supply required operator/monitoring infrastructure from the old repository. A name containing `demo`, `r3` or a path under `qualification/` does not make a resource disposable. In particular, keep the active broker-monitor grant and broker recording-rule writer in `kaas-kafka`. Keycloak/realm/clients/users, GitOps operators, platform monitoring, namespace CAs, default RBAC and pull credentials and all service PVCs/PVs are outside this cleanup. No whole namespace deletion is proposed.

All 10 protected Applications were Synced/Healthy at closeout, and Kafka was Ready. The plan does not change their source pins, desired resources or permissions.

## Evidence preservation

The agreed policy is **at least seven days in the sandbox, plus a shared-workspace exported copy**. Local byte checks confirmed the successful R2 event export, the sealed R3-04 payload retest, R3-05 quota follow-up and R3-07 recovery artifacts against their recorded hashes. Existing raw failures/INCONCLUSIVE verdicts, accounting/seals and acceptance limits must remain intact; no test is rerun to reproduce a file.

**This review did not enumerate every file on either live evidence PVC or account for every Job's unique logs.** Before removing an affected Job/Pod, map its authoritative plan/source/results/export and preserve any still-needed Pod-only log/emptyDir material. Never-started Jobs require their manifests/state, not invented PASS evidence. A complete per-run archive ledger is a cleanup gate, not another behavioral qualification campaign. Do not dump Secret values into that archive.

Sandbox evidence can remain on retained PVCs after execution objects disappear. Do not impose a new blanket seven-day lifetime on Job objects, but do not destroy the only required sandbox copy while removing a Pod. If the copy is only in a Pod, preserve it appropriately or hold that Pod/Job.

| Evidence set on native evidence PVC | Known custody boundary |
|---|---|
| Successful R2 run | Existing explicit minimum was December 3, 17:12:05 Israel time; expiry of this run does **not** release the shared PVC |
| R3-04 payload retest | At least until December 8, 21:30:13 Israel time, based on its export |
| R3-05 quota follow-up | At least until December 9, 16:15:26 Israel time, based on its export |
| R3-07 recovery | At least through **December 10**, at/after the applicable final record/export timestamp |

The 1 GiB `kaas-r2-native-evidence` PVC holds multiple generations; use the latest applicable custody deadline, not the original R2 date. The 2 GiB `kaas-continuity-collector-data` PVC holds earlier continuity evidence; its own complete run/export index must be reconciled before release. R3-08 being suspended does not authorize deleting historical evidence. These dates are lower bounds, not automatic deletion times; newer/unlisted records extend the hold.

**Both evidence PVs use reclaim policy `Delete`.** Deleting the PVC can delete its backing storage. Keep PVCs/PVs, do not remove protection finalizers, and never include them in a broad selector cleanup. The same caution applies to protected Kafka/Registry/monitoring storage. The workspace export is not an independent failure-domain backup; the accepted sandbox limitation remains explicit.

## Phased proposal

### 1. Completed — execution artifacts archived and retired

The following was the reviewed procedure. It completed for all 56 approved Jobs and22 owned Pods; their absence is now expected. Do not recreate or remove additional resources to repeat this phase.

Prepare the exact approved subset of 56 inactive Jobs and their owned Pods, retaining UIDs, outcomes, resource/image/source references, required sanitized logs, journals, receipts, offsets, seals and export verification. Recheck no active Job/Pod or pending controller operation immediately before a later action. Existing suspended and terminal state is preserved until approval. Keep all evidence Deployments/Services/PVCs in this first phase.

This phase removes the bulk of console clutter without changing Kafka, Registry, tenant configuration, storage or Argo source ownership. If a particular archive is incomplete, hold that item; it does not require repeating successful tests.

### 2. Completed — evidence compute stopped, storage retained

The separately approved action below completed for both targets. Services/configuration/credentials and PVCs remain, with normal evidence API access unavailable until a later authorized scale-up. The following describes the reviewed scope, not a new instruction to repeat it.

After confirming no producer/consumer/probe needs either endpoint and the export ledger is sufficient, a separately approved action can scale **only** `kaas-demo/kaas-continuity-collector` and `kaas-demo/kaas-r2-evidence` to zero. Retain their Services, configuration/trust/credentials, original replicas/images and PVCs initially, so evidence access can be restored by a narrowly approved scale-up. No test is required or started by a scale-up for retrieval.

Derived reservation release if both are stopped: **0.35 CPU and 256 MiB RAM requests** (limits total 1.5 CPU / 768 MiB). This is scheduler reservation, not measured utilization or a cloud-cost saving. Keep the 3 GiB of evidence storage. Final Deployment/Service/config removal is later, after custody/access needs and owner approval; do not remove their ServiceAccounts, Secrets or network policies while a Pod still depends on them.

### 3. Argo retirement completed; support-resource review deferred

Only after dependencies are retired, review the listed run ConfigMaps, test ServiceAccounts, delivery Secrets/trust references, test network policies and narrow image-pull Role/RoleBinding. Preserve default namespace resources, shared credentials and any object referenced by a kept workload. Removing network policies can broaden access: do not remove a boundary while dependent workloads remain. No cluster-wide RBAC or image/registry pruning.

The separately approved Argo-only part is complete: `kaas-r3-config-observer` Application was retired without cascading, then unused `kaas-r3-security-observer` and `kaas-c5-realm` AppProjects were removed. Exact identities, dependency checks and preservation results are in the [Phase 3 result](cleanup-phase3-result.md). The observer KafkaUser and its credentials/ACLs remain; it is no longer Argo-managed. The actual Keycloak realm/users/clients were untouched. Keep the default project and every project used by the ten protected Applications. No further support-resource removal or credential revocation is authorized.

The six previously retained legacy objects remain separate decisions: four smoke topics, smoke user, and `kaas-demo/kaas-dashboard-evidence-platform`. They are not a part of the 26 active service definitions. Do **not** delete Kafka topics/users while merely cleaning up Jobs. The evidence rule can be retired after its sink is retired; keep `kaas-dashboard-recordings` and its active broker rules. Only the obsolete writer grant in `kaas-demo` is then reviewable; the identically named grant in `kaas-kafka` remains required.

### 4. Consider storage release last

After the latest custody deadline, a complete live/exported index, any remaining audit/retrieval need and explicit owner data-destruction approval, consider each evidence PVC individually. Keep its bound PV/reclaim policy/UID recorded. No automatic expiry, PVC/PV deletion, namespace deletion or media wipe is part of this plan. Restore from lost storage is not promised; scaling a Deployment back up cannot undo PVC destruction.

## Stop conditions and next approval

Stop a later cleanup on new/active work, UID/owner mismatch, a protected dependency, incomplete unique evidence/export, an unexpired custody hold, unexpected cascade/finalizer behavior or a service health/source change. Use read-only health/ownership checks, not producer/consumer tests, to confirm preservation.

**Phases 1 and 2 are complete.** Both evidence Deployments remain at zero. No later cleanup, test, source sync, data deletion, endpoint restart or external notification is enabled by this document. Keep retained Services/configuration/credentials and every PVC/PV; archive minimum custody remains December 10, 18:07:54 Israel time. [Phase 2 result and access-restoration boundary](cleanup-phase2-result.md). The narrow Phase 3 Argo retirement is completed in the result below; all other further work needs its own explicit instruction.

## Narrow Phase 3 completed; broader support cleanup deferred

The separately approved [three-object Phase 3 result](cleanup-phase3-result.md) records observer Application retirement without cascading and removal of two unused AppProjects. All service/evidence resources, observer credentials and PVCs/PVs were retained. The [original disabled package](cleanup-phase3-approval.md) is preserved as preparation history. The broader support inventory remains review-only; no additional deletion or access/storage change is enabled.

## Phase 3B completed — no further cleanup enabled

The owner-approved [Phase 3B result](cleanup-phase3b-result.md) records two namespace-local immutable archives created/byte-read back before 47exact ConfigMap removals.26 heldmaps, all credentials and service/evidence dependencies and every PVC/PV preserved; final 28 maps/net 45reduction. Raw payloads remain local plus approved namespace custody copies, not Git. Original disabled preparation is retained as history. [Remaining items](cleanup-remaining.md) are optional reviews and intentional holds, not deployment prerequisites. No further creation/removal/sync/workload action is authorized by publication.

## Phase 3C prepared — evidence disposition closed, no execution authority

The [two-terminal-Build-Pod proposal](cleanup-phase3c-approval.md) retains every support/Build/BuildConfig/ImageStream object. C8-3C-LOG-01 corrects HTTP-200 retrieval-error bodies previously called logs. Two historical Build outputs, original source/status/image receipts and four successful init statuses supply the required scoped evidence. Missing init transcripts remain unavailable but their not-required dispositions are closed offline; no evidence waiver is needed. Exact owner approval, fresh readiness and finalized archive readback still precede any creation/removal. Raw payloads stay local.
