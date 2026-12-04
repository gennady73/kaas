# Phase 1 cleanup — completed

**On December 3, the approved 56 inactive test Jobs and 22 owned terminal Pods were removed after their required evidence was archived. KaaS, evidence services and all PVCs were preserved.** A December 4 read-only refresh confirmed the result. No tests were rerun.

## Scope and result

| Item | Recorded outcome |
|---|---|
| Approved Job removal | 56 UID-matched Jobs removed across `kaas-demo` and `kaas-r3-negative-peer` |
| Owned Pod removal | 22 recorded terminal Pods removed; no other resource kinds deleted |
| Deletion method | UID/resourceVersion preconditions, Orphan propagation; no force, zero-grace override or finalizer removal |
| Preserved service/control objects | 50 recorded resource fingerprints unchanged; all 11 Argo Applications retained with existing identities/specifications/source pins |
| Storage |All 10 inspected PVCs and their 10 PVs retained; no storage object deleted |
| Evidence services |`kaas-continuity-collector` and `kaas-r2-evidence` remain at one available replica each |
| Remaining test artifacts |Two old Build-owned Pods remain; builds/images/support resources are outside Phase 1 |
| Execution controls |R3-08 suspended; no new Job/Pod, Kafka topic data or external-notification activation |

The original four R2 client Jobs and later suspended Jobs were intentionally retired under the explicit Phase 1approval. Their manifests/results remain archived; do not recreate them merely to satisfy older instructions to keep those objects suspended. The archive preserves failed, incomplete and never-started outcomes without converting them to PASS.

## Evidence and custody

Before deletion, a **15,236,120-byte** archive was fsynced in the shared workspace, copied into the existing native-evidencePVC and read back byte-for-byte. It contains 260 sanitized artifacts: 56 Job manifests, 22 Pod manifests, 22 available container logs, 158 prior reference files, a per-Job ledger and an artifact manifest. One additional 158 MB continuity export was hash-indexed and retained in its original workspace/source storage instead of being recopied into this bounded archive. Existing exports and journals were not overwritten.

- SHA-256: `7d70f8b4e4527edc383c49949f23b94c02a72a7f1e77838ee984f26064d47dba`.
- Sandbox: PVC `kaas-demo/kaas-r2-native-evidence`, file `/var/lib/r2/cleanup-archive/phase1-20261203-7d70f8b4e452.tar.gz`.
- Workspace: `docs/reviews/kaas-cleanup-phase1-2026-12-03/phase1-archive.tar.gz` in the shared coordinator workspace.
- Minimum sandbox archive custody: **December 10, 2026, 18:07:54 Asia/Jerusalem** (`2026-12-10T16:07:54.936601+00:00`). This date does not authorize deletion; preserve other evidence according to its later applicable hold.

The archive contains sanitized evidence, not credential values. Three sensitive log lines were redacted with their original-line hashes. Full archive/log bodies stay in the existing custody locations; this clean service repository contains the compact result, conditional-deletion receipts, preservation fingerprints and custody record. The workspace copy remains subject to the previously accepted single-failure-domain limitation.

## Fresh read-only confirmation on December 4

At 07:36:03 Israel time (05:36:03 UTC), a new verified-TLS memory-only session observed:

- No Jobs in `kaas-demo`, `kaas-kafka` or `kaas-r3-negative-peer`.
- Kafka Ready and three ready brokers.
- All 11 Argo Applications Synced/Healthy; the seven adopted service sources still pinned to `328468f2ba7f7a41dfa61985d88e2362517a57f8`.
- Both evidence Deployments available, and all 10 PVCs Bound with the same UIDs as Phase 1closeout.
- The local archive hash still matched. Sandbox archive bytes were last read back on December 3, not re-read on December4.

The login session closed without persisting credentials. The refresh made no mutations, tests or further cleanup. This document publishes saved observations, not a new health query at publication time.

## Sanitized records

- [Execution result](cleanup/phase1-2026-12-03/result.json).
- [78 conditional delete receipts](cleanup/phase1-2026-12-03/deletion-receipts.json).
- [Service, storage and Argo preservation](cleanup/phase1-2026-12-03/preservation.json).
- [Archive and retention receipt](cleanup/phase1-2026-12-03/archive-receipt.json).
- [December 4 passive refresh](cleanup/phase1-2026-12-03/refresh-2026-12-04.json).
- [Publication-artifact fingerprints](cleanup/phase1-2026-12-03/sha256.json).

**At the Phase 1 / early December 4 snapshot, Phase 2 had not started.** It subsequently [completed under separate authority](cleanup-phase2-result.md), with both evidence Deployments at zero and storage preserved. Both evidence services, all PVCs, builds, support resources, Argo Applications and legacy Kafka topics/users remain outside any further action. The [remaining cleanup plan](cleanup-plan.md) requires separate phase approval; publishing this result enables no cleanup, test, source sync or notifications. Production acceptance and A1–A7 limitations are unchanged.
