# Phase 3B — historical disabled preparation

**Completed:** owner approval of82ae93a was executed December4. Both archives were verified before 47source removals; see the [Phase 3B result](cleanup-phase3b-result.md). The original disabled package is preserved as preparation history. The proposal below describes the pre-approval state, not current execution status or authority to repeat it.

The [complete approval package](cleanup/phase3b-2026-12-04/README.md) proposes consolidating **47 unused test-input ConfigMaps into two immutable namespace-local archive ConfigMaps**, a net reduction of **45 objects**. No Pods, Jobs, CPU/RAM reservations, PVCs, mounts or evidence-Deployment restarts are proposed.

Execution/deletion remain **false**, approval **null**, and no sandbox archive copy exists yet. This commit publishes documentation and sanitized indexes only; it does not authorize or perform the cleanup.

| Namespace | Original maps proposed for removal | Proposed archive copies |
|---|---:|---:|
| kaas-demo | 46 | 1 |
| kaas-r3-negative-peer | 1 | 1 |

Mandatory gates: owner approval; fresh exact UID/resourceVersion/content/ownership and dependency checks; nonconfidential-content review; both archive copies created and byte-readback verified before any original removal. Archives retain exact restoration content, with custody at least seven days from eventual successful sandbox creation/readback and no automatic expiry/deletion. Raw archive bytes remain local and are not included in this publication.

All **26 held ConfigMaps**, credentials and trust, KaaS/evidence restore dependencies, ten service Applications/source pins and all PVCs/PVs remain protected. Secrets, service accounts, RBAC, network policies, build/image history, smoke topics/users and evidence storage are outside the removal list. A stored-reference review cannot rule out arbitrary API readers; any unknown reader/dependency holds the affected group.

[Exact disabled allowlist](cleanup/phase3b-2026-12-04/candidate-allowlist.json), [held objects](cleanup/phase3b-2026-12-04/held-resources.json), [dependency findings](cleanup/phase3b-2026-12-04/ConfigMap-dependency-review.json), [local archival descriptors](cleanup/phase3b-2026-12-04/archive-preparation.json), [original preparation receipt](cleanup/phase3b-2026-12-04/preparation-validation.json), and [remaining cleanup review](cleanup-remaining.md).

Raw original ConfigMaps, compressed archives and archive-ConfigMap previews remain solely in shared-workspace `docs/reviews/c8-test-support-review-2026-12-04/private-restore/`. Published paths into that directory are custody references, not deployable repository assets. Nothing is registered with GitOps. No new test or live resource action accompanies publication; C0 remains coordination-only.
