# Phase 3 — historical approval preparation, execution disabled

**Execution update:** the owner subsequently approved this exact narrow scope. All three Argo objects were retired December 4; see the [completed result](cleanup-phase3-result.md). The original disabled package remains unchanged as preparation history. Text below describes the pre-approval proposal, not the current execution state or authority for another run.

The [complete approval package](cleanup/phase3-2026-12-04/README.md) proposes removing only these objects in `openshift-gitops`, after separate owner approval and fresh ownership/dependency checks:

| Kind | Name | Preservation condition |
|---|---|---|
| Application | `kaas-r3-config-observer` | Non-cascading retirement only; preserve its KafkaUser, ACLs and credentials |
| AppProject | `kaas-r3-security-observer` | Remove only after the observer Application is gone and no access/source/controller dependency remains |
| AppProject | `kaas-c5-realm` | Remove only if unused; preserve the actual Keycloak realm, clients and users |

At most three Argo objects; no service configuration, live source pin or workload changes. The ten required service/platform Applications, both zero-replica evidence Deployments and restore dependencies, required evidence, all PVCs/PVs and all other resources remain protected. Support-resource, build/image, account/topic and storage cleanup are deferred.

[Disabled approval record](cleanup/phase3-2026-12-04/approval.disabled.json) retains execution/deletion false and approval null. [Remaining-review matrix](cleanup/phase3-2026-12-04/remaining-review-matrix.json), input fingerprints and original preparation receipt accompany the plan. The original receipt records preparation, when no publication had occurred; publishing it now does not alter that historical record or imply fresh runtime verification. Source path prefixes in published input fingerprints are portable workspace/repository references.

The package includes exact UIDs, no-finalizer/no-owner and unused-project gates, local target archival requirements, service/storage preservation checks, stop conditions and metadata restoration without sync. It contains no cleanup executor or active manifests. Current health and project dependencies are not freshly verified by publication.

**Published for review only.** Publication grants no cleanup authority. No sandbox access, tests, deletion, stop/start, sync, source repin or external notification accompanies this publication. Phases 1 and 2 remain completed as recorded; no later action is enabled.
