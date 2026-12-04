# Remaining cleanup — December 4, 2026

**KaaS is already running. Cleanup is housekeeping, not another deployment or qualification gate.** Phases 1, 2 and the narrow Phase 3 Argo retirement are complete. Saved observations and their dates are retained; this review/publication makes no new cluster checks.

| Item | State | Smallest next decision/action |
|---|---|---|
| Phase 3B run-only ConfigMaps | Prepared, disabled; 47 removal candidates, 26 held | Approve or retain. If approved, refresh dependencies, create/read back the two namespace archives, then perform exact guarded removals. No workload tests/restarts needed |
| Other support resources | Retained; not established as unused | Optional later ownership/reference review of specific SAs/RBAC/policies. Preserve credentials and all evidence-restoration/default/shared dependencies. Do not delete namespace-wide or by prefixes |
| Build/image history and two old Build-owned Pods | Retained | Optional separate review; account for logs and live/rollback image references before proposing anything. Historical inventory: 8 Builds, 7 BuildConfigs, 7 ImageStreams; current support review confirms Builds/BuildConfigs/Pods, not a fresh image-pruning analysis |
| Legacy smoke topics/user and observer account | Retained intentionally | No action under current credential/data preservation. Any future removal/revocation needs an explicit access/data decision; observer Application retirement did not revoke its account |
| Evidence Deployments/Services/configuration and recording-rule support | Deployments zero, restore dependencies retained | Keep while retrieval/custody is required. Final retirement is optional and needs a separately scoped dependency/custody decision |
| All PVCs/PVs and archive data | Protected; storage release excluded | Keep. No automatic deletion when custody deadlines pass. Do not treat this as a pending approval request for destruction |

The **next concrete optional step is only Phase 3B approval/execution**. It can also be declined: leaving unused ConfigMaps does not affect the service. Cleanup may stop after Phase 3B; there is no requirement to remove every historical resource before using or presenting KaaS.

The new two-copy archival form is proposed because complete live ConfigMap contents were not all present byte-for-byte in the old Job archive. Both new sandbox copies are still pending; local archive decode/readback passed during preparation. Creating two small immutable archive ConfigMaps avoids starting evidence Pods, allocating storage or changing namespace access boundaries. It introduces retained data objects, not a new test subsystem. No automatic cleanup of those archives is proposed.

Ten required Argo Applications, all 26 clean service definitions and generated dependencies, Kafka/Registry/Keycloak/monitoring, credentials/trust and all storage remain protected. Remaining production acceptance, target-specific infrastructure and application integration are separate from sandbox cleanup; this review does not reopen or expand them. C0 stays coordination-only. No specialist assignment, test, notification or cluster change is dispatched by this document.

See [Phase 3B proposal](cleanup-phase3b-approval.md), [completed Phase 3](cleanup-phase3-result.md) and [overall cleanup plan](cleanup-plan.md).
