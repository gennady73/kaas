# Phase 3C result — terminal Build Pods retired

**Completed December 4, 2026, 10:08:46 Israel / 08:08:46 UTC**, under explicit owner approval of `4d803b8`. C8 executed; C0 remains coordination-only. This publication reuses saved execution observations; no fresh cluster query or cleanup is performed.

## Exact changes

Created immutable archive `kaas-demo/kaas-build-pod-archive-20261204-5c95ceac`, UID `af483d6c-d8a7-44fe-a42c-9bdb8e90f854`. API read-back matched all 8,947 compressed bytes, SHA256 `5c95ceac6e6124b3cf9c257272670d7f518487445c3c22e204c8675b61a24386`, and full decompressed local payload **before either Pod removal**. Both original terminal Pods were still present/identical at the barrier.

Removed only `kaas-r304-runner-20261201-1-build` (UID `80795d73-9b30-4ed0-9de4-af9ab47eee64`, Failed) and `kaas-r304-runner-20261201-2-build` (UID `8af888a8-2383-400b-a19f-3ee3383d0ed5`, Succeeded), in kaas-demo. Each DELETE used fresh UID/resourceVersion preconditions and Orphan propagation, with no force/grace override or finalizer edit. Absences verified; parent Builds unchanged and no replacement/new Pod or Build.

## Evidence custody

Minimum archive hold **December 11, 2026, 09:05:52.453662 UTC / 11:05:52 Israel**, at least seven days after successful read-back with margin. No automatic expiry or deletion authority. Archive has no owner/finalizer/GitOps tracking. Raw local original stays at shared-workspace `docs/reviews/c8-3c-log-disposition-2026-12-04/private-evidence/archive.json.gz`; only the explicitly approved namespace custody copy is remote. **No raw archive, log body or binaryData preview is in Git.**

The archive preserves actual historical main Build outputs, source/context/status/image records, Pod diagnostics and the closed not-required disposition for four successful-init transcripts. Those missing transcripts remain unavailable, not recovered; six retrieval-error responses remain classified as errors. Earlier failures/verdicts, Phase 1/3B archives and custody remain intact. The old PVC archive was not remounted/reread.

## Preserved at closeout

Ten required Applications Synced/Healthy with full source/specs unchanged; Kafka Ready. All 176 prior resource fingerprints and other Pod UIDs/container IDs/restart counts/readiness preserved, plus the new archive. All ten PVCs Bound, ten PVs unchanged, 69 fresh Secret metadata records unchanged, no Secret values read. Both evidence Deployments remain zero with complete restoration dependencies. Existing observer credentials/ACLs remain.

All eight Builds, seven BuildConfigs, seven ImageStreams/status/tag/digest references and 56 support SA/RBAC/NetworkPolicy objects retained. No image/registry/pruning action; blob contents were not independently reread. Previous 28 ConfigMaps remain, final support count 29 including this archive.

**Expected metadata effect:** Orphan deletion detached six generated CA/config ConfigMaps from the two deleted Pod owner UIDs. Strict comparison verified unchanged UIDs, contents and all other metadata; only owner references, resourceVersions and managedFields changed. This was server-side orphan preservation, not an extra executor patch, trust/credential change or ConfigMap deletion. Dangling owner references were not restored.

## Disclosed readiness exceptions

One pre-mutation GET subprocess timeout was followed by one bounded successful readiness refresh. Thirty-two platform pull-Secret versions had already renewed at 07:45 UTC through the named OpenShift controller, with unchanged identities/ServiceAccount owners; metadata review resolved the difference before mutation. The fresh before/after versions matched. A temporary read-only helper variable-shadowing error was corrected locally. The strict closeout metadata comparison also paused on the six expected orphan detachments; exact full-object comparison resolved those differences before completion. No unknown drift was ignored and no tests/product repair were performed.

## Records and limits

[Result](cleanup/phase3c-result-2026-12-04/result.json), [archive read-back](cleanup/phase3c-result-2026-12-04/archive-readback-receipt.json), [phase barrier](cleanup/phase3c-result-2026-12-04/phase-barrier.json), [guarded Pod removals](cleanup/phase3c-result-2026-12-04/deletion-receipts.json), [orphan metadata details](cleanup/phase3c-result-2026-12-04/expected-orphan-ConfigMap-metadata.json), [preservation fingerprints](cleanup/phase3c-result-2026-12-04/preservation.json) and [source seals](cleanup/phase3c-result-2026-12-04/source-records.json). The [preparation package](cleanup-phase3c-approval.md) remains historical and disabled, not re-enabled for another run.

One archive create and two exact terminal-Pod deletes were the only execution writes. No tests/Kafka data, workload stops/starts/restarts, notifications, source sync/prune, Build/image/credential/PVC/PV changes or later cleanup. Memory-only TLS session closed. Original repositories and sealed evidence were preserved by execution. This publication changes documentation only, leaves kaas-demo unchanged and does not advance live source pins. Cleanup can stop; see [service use readiness](sandbox-readiness.md).
