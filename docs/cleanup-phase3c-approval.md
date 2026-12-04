# Phase 3C — disabled terminal Build Pod proposal

**Prepared for review; execution and deletion disabled, approval null.** Proposed scope remains one immutable namespace evidence archive, verified before removing exactly two terminal Build Pods. All 56 support objects, eight Builds, seven BuildConfigs and seven ImageStreams/tags/images remain protected, along with KaaS, credentials, required evidence and all PVCs/PVs.

## Exact proposed removals, not authorized

| Pod in kaas-demo | UID | Observed phase |
|---|---|---|
| kaas-r304-runner-20261201-1-build | 80795d73-9b30-4ed0-9de4-af9ab47eee64 | Failed |
| kaas-r304-runner-20261201-2-build | 8af888a8-2383-400b-a19f-3ee3383d0ed5 | Succeeded |

## C8-3C-LOG-01 — deletion hold

The original preparation incorrectly called six HTTP-200 response bodies archived container logs. Offline inspection found that every body is a 110-byte **unable-to-retrieve** message. They are failure diagnostics, not actual logs. The original sealed records are retained as history; the [correction](cleanup/phase3c-2026-12-04/log-coverage-correction.json) supersedes that claim.

Two real historical Build-output logs were found offline with matching copies in kaas-demo and the shared workspace, tied to the exact parent Build UIDs. The successful log matches its original integrity manifest; both outputs have byte-equal workspace copies. This covers historical Build output, **not four separately captured git-clone/manage-dockerfile logs**. Those four required-evidence dispositions remain open. No claim is made that they can currently be retrieved, nor that they are necessarily required for accepted service evidence.

Before any archive creation or Pod removal, resolve whether those missing init logs contain required unique evidence, or obtain explicit owner acceptance of the documented limitation. Do not rerun Builds or recreate Pods to recover logs. This publication does not grant that acceptance. The package is reviewable but **not ready for execution**.

## Evidence and preservation

[Disabled exact package](cleanup/phase3c-2026-12-04/approval.disabled.json), [support dispositions](cleanup/phase3c-2026-12-04/support-dispositions.json), [Build history](cleanup/phase3c-2026-12-04/build-history-review.json), [BuildConfigs](cleanup/phase3c-2026-12-04/BuildConfig-review.json), [image references](cleanup/phase3c-2026-12-04/image-reference-review.json), [parent terminal guards](cleanup/phase3c-2026-12-04/parent-Build-terminal-guard.json), [log-response ledger](cleanup/phase3c-2026-12-04/log-response-ledger.json) and [historical output provenance](cleanup/phase3c-2026-12-04/historical-Build-log-provenance.json).

A revised local compressed candidate now includes two historical outputs, diagnostic metadata and the explicit gap record. Its hash/size/name are pinned in the disabled package. It is not yet a sandbox copy. Raw archives, log bodies, metadata payloads and binaryData previews remain local; Git contains only sanitized metadata, provenance and hashes. Original preparation payloads remain unmodified; the old archive candidate does not satisfy the corrected evidence gate.

## Later procedure, only after the hold is resolved and exact approval

1. Refresh verified-TLS identity, exact Pod UID/resourceVersion/owner and all-container terminal status. Confirm parent Build UID/status/completion timestamp and failed-parent log snippet, no active/new work, ten service Application specs/pins/health, Kafka health, evidence replicas and protected credential/storage/support/image identities. Unknown drift, active work, finalizers or unique unarchived evidence means stop.
2. Finalize the approved archive with the accepted log disposition and verify its local payload. Create only its named immutable ConfigMap, with no owner/TTL/GitOps tracking; read it back byte-identically before either removal and record at least seven days custody from successful readback. No overwrite, new Pods, volume mounts or PVCs. If either archive step fails, preserve both Pods and any archive created.
3. Remove only the two named terminal Pods with fresh UID/resourceVersion preconditions and Orphan propagation. No force/grace override, parent Build deletion, finalizer removal, selectors, pruning, builds, image/tag deletion or credential changes. Stop on any unexpected result.
4. GET-only closeout verifies exact absences/no replacement Pod or Build, eight Builds/seven BuildConfigs/seven ImageStreams unchanged, all support resources, archives, KaaS/credential/PVC/PV identities preserved and evidence replicas zero. No tests or notifications.

Deleting a terminal Pod cannot restore its original UID, log endpoint or ephemeral filesystem. **No Pod recreation or Build rerun is allowed as rollback.** If unexpected effects occur, retain the second Pod and all evidence, then request a specific repair decision. No automatic rollback/cleanup executor is supplied.

The release-4.21 [Build controller source](https://github.com/openshift/openshift-controller-manager/blob/release-4.21/pkg/build/controller/build/build_controller.go), specifically handleBuild/shouldIgnore, skips terminal Builds when completion bookkeeping is populated; failed Builds also require their snippet. Saved parents meet those source conditions. This is a release-family source review, not installed-binary equivalence or a deletion test. [OpenShift 4.21 pruning guidance](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/building_applications/pruning-objects) describes broader operations that remain excluded. Sources reviewed December 4, 2026.

No cluster access, tests, changes, stops or notifications accompany publication. C0 remains coordination-only. Cleanup can stop now; use of KaaS does not depend on deleting these Pods.
