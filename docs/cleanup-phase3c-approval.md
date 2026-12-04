# Phase 3C — historical disabled preparation

**Execution update:** the owner subsequently approved 4d803b8. The exact archive-and-two-Pod scope completed December 4; see the [Phase 3C result](cleanup-phase3c-result.md). Text below describes preparation history; it is not authority to repeat cleanup. The original disabled controls remain unchanged.

**Prepared for review; execution and deletion disabled, approval null.** Proposed scope remains one immutable namespace evidence archive, verified before removing exactly two terminal Build Pods. All 56 support objects, eight Builds, seven BuildConfigs and seven ImageStreams/tags/images remain protected, along with KaaS, credentials, required evidence and all PVCs/PVs.

## Exact proposed removals, not authorized

| Pod in kaas-demo | UID | Observed phase |
|---|---|---|
| kaas-r304-runner-20261201-1-build | 80795d73-9b30-4ed0-9de4-af9ab47eee64 | Failed |
| kaas-r304-runner-20261201-2-build | 8af888a8-2383-400b-a19f-3ee3383d0ed5 | Succeeded |

## C8-3C-LOG-01 — closed by offline evidence disposition

The original six HTTP-200 bodies remain classified as log-retrieval errors, not actual logs. No missing transcript has been recovered. The [offline disposition](cleanup/phase3c-2026-12-04/init-log-disposition.json) closes all four required-evidence decisions as **not required for this exact cleanup**; no owner evidence waiver is needed.

All four saved init statuses are Completed with exit code zero and exact identities/times. Both historical Build outputs, corresponding Build UID/status records, source/context submissions and image-verification record match nine original integrity-manifest entries and byte-identical shared copies. The failed main build output identifies the Dockerfile-checksum failure; its status snippet corroborates the checksum failure. The successful output/status/source/binary/import-check record pins the pushed image, which also matches the saved later retest image reference. No accepted result relies on the missing successful-helper stdout.

The applicable retention contract preserves required unique evidence, not every successful build-init transcript. The reviewed SRS, scoped handover and cleanup guard contain no per-init-stdout retention criterion. The old logs might contain additional diagnostic detail; this is not a complete forensic archive or proof of their exact contents. Their absence stays recorded, and a newly supplied specific retention/investigation hold must be evaluated before execution. This is a documented scope classification, not an invented success or a broader retention-policy waiver.

The final local archive now includes the four status dispositions, both real Build outputs, source/context/status/image evidence, Pod diagnostics and the explicitly classified retrieval failures. Its updated name/hash/size are pinned in the disabled package. Previous candidates remain historical and must not be substituted.

**One owner decision remains:** approve the exact final one-archive/two-terminal-Pod cleanup, or retain the Pods. Execution/deletion stay false and approval null; fresh readiness and sandbox archive create/readback still precede either removal. No fresh live state is asserted by this offline review.

## Evidence and preservation

[Disabled exact package](cleanup/phase3c-2026-12-04/approval.disabled.json), [support dispositions](cleanup/phase3c-2026-12-04/support-dispositions.json), [Build history](cleanup/phase3c-2026-12-04/build-history-review.json), [BuildConfigs](cleanup/phase3c-2026-12-04/BuildConfig-review.json), [image references](cleanup/phase3c-2026-12-04/image-reference-review.json), [parent terminal guards](cleanup/phase3c-2026-12-04/parent-Build-terminal-guard.json), [log-response ledger](cleanup/phase3c-2026-12-04/log-response-ledger.json) and [historical output provenance](cleanup/phase3c-2026-12-04/historical-Build-log-provenance.json) and [offline evidence review](cleanup/phase3c-2026-12-04/offline-evidence-review.json).

A revised local compressed candidate now includes two historical outputs, diagnostic metadata and the explicit gap record. Its hash/size/name are pinned in the disabled package. It is not yet a sandbox copy. Raw archives, log bodies, metadata payloads and binaryData previews remain local; Git contains only sanitized metadata, provenance and hashes. Original preparation payloads remain unmodified; the old archive candidate does not satisfy the corrected evidence gate.

## Later procedure, only after exact approval

1. Refresh verified-TLS identity, exact Pod UID/resourceVersion/owner and all-container terminal status. Confirm parent Build UID/status/completion timestamp and failed-parent log snippet, no active/new work, ten service Application specs/pins/health, Kafka health, evidence replicas and protected credential/storage/support/image identities. Unknown drift, active work, finalizers or unique unarchived evidence means stop.
2. Verify the finalized archive with the recorded not-required init-log dispositions and its exact pinned local payload. Create only its named immutable ConfigMap, with no owner/TTL/GitOps tracking; read it back byte-identically before either removal and record at least seven days custody from successful readback. No overwrite, new Pods, volume mounts or PVCs. If either archive step fails, preserve both Pods and any archive created.
3. Remove only the two named terminal Pods with fresh UID/resourceVersion preconditions and Orphan propagation. No force/grace override, parent Build deletion, finalizer removal, selectors, pruning, builds, image/tag deletion or credential changes. Stop on any unexpected result.
4. GET-only closeout verifies exact absences/no replacement Pod or Build, eight Builds/seven BuildConfigs/seven ImageStreams unchanged, all support resources, archives, KaaS/credential/PVC/PV identities preserved and evidence replicas zero. No tests or notifications.

Deleting a terminal Pod cannot restore its original UID, log endpoint or ephemeral filesystem. **No Pod recreation or Build rerun is allowed as rollback.** If unexpected effects occur, retain the second Pod and all evidence, then request a specific repair decision. No automatic rollback/cleanup executor is supplied.

The release-4.21 [Build controller source](https://github.com/openshift/openshift-controller-manager/blob/release-4.21/pkg/build/controller/build/build_controller.go), specifically handleBuild/shouldIgnore, skips terminal Builds when completion bookkeeping is populated; failed Builds also require their snippet. Saved parents meet those source conditions. This is a release-family source review, not installed-binary equivalence or a deletion test. [OpenShift 4.21 pruning guidance](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/building_applications/pruning-objects) describes broader operations that remain excluded. Sources reviewed December 4, 2026.

No cluster access, tests, changes, stops or notifications accompany publication. C0 remains coordination-only. Cleanup can stop now; use of KaaS does not depend on deleting these Pods.

## Offline review record

[Disposition validation](cleanup/phase3c-2026-12-04/offline-disposition-validation.json), [source provenance and fingerprints](cleanup/phase3c-2026-12-04/offline-review-provenance.json) and [final local archive descriptor](cleanup/phase3c-2026-12-04/final-archive-descriptor.json) accompany this update. Validation describes the original offline review; publication is not a test, fresh readiness check or cleanup approval. Raw archives remain local, and execution/deletion stay disabled.
