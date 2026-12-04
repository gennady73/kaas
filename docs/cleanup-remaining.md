# Remaining cleanup — December 4, 2026

**Phases 1, 2, 3 and 3B are complete. Cleanup can stop here; KaaS is already usable.** No mandatory cleanup step remains before using the service. This document summarizes saved results, not a new runtime observation.

| Item | Current disposition | What would be needed if requested |
|---|---|---|
| Test Jobs/terminal Pods | Phase 1complete:56 Jobs / 22 owned Pods retired after archival | No repeat |
| Evidence compute | Phase2complete:both Deployments zero, data/restore dependencies retained | No further action while retrieval/custody is needed |
| Test Argo registration/projects | Phase 3complete:one Application / two unused AppProjects retired | No repeat; keep ten required Applications |
| Run-input ConfigMaps | Phase 3Bcomplete:47 originals replaced by two verified immutable namespace archives,26 heldmaps unchanged | Preserve archives and26 heldmaps; no repeat |
| Other test support | Retained; no unused/removal verdict | Optional object-specific dependency review of selected SAs/RBAC/policies; preserve credentials/default/shared/evidence-restore dependencies |
| Build/image history and two Build-owned Pods | Retained | Optional separate log/image/rollback-reference review before proposing removal; no image pruning authorized |
| Legacy smoke topics/user and observer account | Intentionally retained | Any later topic removal or credential revocation needs an explicit data/access decision; not pending under current preservation scope |
| Evidence Services/configuration/recording-rule support | Intentionally retained with restoration dependencies | Optional final-retirement decision only after custody/access/dependency review |
| All PVCs/PVs and archives | Protected; storage release excluded | Keep. No automatic deletion at retention expiry; no destruction approval is being requested |

Remaining optional housekeeping has two practical groups: **support-resource review** and **build/image-history review**. Evidence-component final retirement and legacy data/access disposition are later owner choices, not service-launch blockers. The original plan's Phase4storage-release option remains excluded by current preservation instructions.

Phase 3B archive minimum holds are December 11 08:15:47/50 UTC (10:15:47/50 Israel), with no automatic expiry/deletion. Old Phase 1 minimum hold December 10 18:07:54 Israel remains for that archive. Later hold dates take precedence where applicable. Workspace copies stay local; namespace custody copies stay retained; no raw archive bytes belong in Git.

Ten required Argo Applications,26 clean service objects and generated dependencies, Kafka/Registry/Keycloak/monitoring, credentials/trust and all storage remain protected. Production/full SRS acceptance, target infrastructure and application integration are separate scopes, not cleanup phases reopened by this document. C0 stays coordination-only; no specialist/chat/task/test/notification is dispatched.

See [completed Phase 3B](cleanup-phase3b-result.md), [completed Phase 3](cleanup-phase3-result.md) and [overall cleanup plan](cleanup-plan.md).

## Latest optional review

Phase 3C now proposes only two terminal Build Pods; all 56 support objects and 8/7/7 Build/BuildConfig/ImageStream histories are retained. The package remains disabled pending exact owner cleanup approval; C8-3C-LOG-01 is closed by offline not-required disposition, as detailed in the [proposal](cleanup-phase3c-approval.md). No additional mandatory cleanup phase is introduced.
