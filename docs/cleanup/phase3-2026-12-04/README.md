# Phase 3 approval package — Argo clutter only

**Prepared locally December 4, 2026. PROPOSED, NOT APPROVED; execution and deletion disabled. C8 prepares; C0 remains coordinator.** No sandbox requests, tests, resource changes, stop/start, deletion, commit or push were performed for this preparation. This package is not an execution script or a fresh readiness result.

## Recommendation and exact scope

Phases 1 and 2 are complete. The smallest useful next change is to retire **one test-only Application and at most two unused AppProjects**, all in `openshift-gitops`:

| Order | Kind/name | Expected UID | Proposed result |
|---|---|---|---|
| 1 | Application `kaas-r3-config-observer` | `e64408a5-bafa-4a9d-81bf-1415e293c231` | Remove only the Argo registration, without cascading; retain its KafkaUser and credentials |
| 2 | AppProject `kaas-r3-security-observer` | `c5b0045e-8735-4ba7-a2c5-8dee0b2ecc10` | Remove only after step 1 and after proving no remaining access/source/controller dependency |
| 3 | AppProject `kaas-c5-realm` | `48e5ca00-210b-444d-a450-75e15736ea94` | Remove only if still unused; do not touch the actual Keycloak realm |

The observer Application was managing exactly one `KafkaUser`, not running a workload. Removing its registration leaves `kaas-kafka/kaas-r3-config-observer` unmanaged by Argo, with the existing SCRAM account/Describe and DescribeConfigs ACLs still present. Strimzi still reconciles that KafkaUser. This is **not credential revocation** or proof that obsolete access has been removed. No service Application is repinned or synced. Expected console result: 11 Applications becomes 10 if step 1 succeeds. Expected compute/storage saving: none claimed.

The alternative is to keep all three; KaaS remains usable, with one extra test registration. Broad support deletion is deferred because stopped evidence Deployments still need their Services, trust/configuration, service accounts and images for restoration, and metadata-only lists do not prove other objects are unused. Removing a network policy may widen access. These are dependency/custody decisions, not reasons to repeat qualification.

## Remaining plan, consolidated

| Group | Current disposition |
|---|---|
| 56 test Jobs / 22 owned terminal Pods | Already retired and archived; no repeat |
| Two evidence Deployments | Already zero; retain complete restore dependencies and all storage |
| Three Argo objects above | This proposed approval only |
| 145 support metadata review entries across two namespaces | Hold all; no name-prefix or label-based deletion; review later only if useful |
| Observer account/credentials and legacy smoke topics/user | Hold; separate access/data decision |
| Evidence recording rule and old `kaas-demo` writer grant | Hold; do not confuse with required broker rules/writer in `kaas-kafka` |
| Build/ImageStream history and two Build-owned Pods | Hold; no build/image pruning |
| Evidence storage release | Last, separate owner data-destruction decision; not part of Phase 3 |

## Preservation boundary

Preserve all 26 clean service definitions and generated dependencies, ten protected Applications and their exact specs/source pins, tenant A/B topics/users/quotas, Kafka/KRaft/CruiseControl/operators, Registry/PostgreSQL, Keycloak realms/users/clients, monitoring collection/recordings, GitOps RBAC and all namespaces. The seven adopted sources stay at `328468f2ba7f7a41dfa61985d88e2362517a57f8`; three required platform/operator Apps retain their existing old-repository pins.

Preserve both evidence Deployments at zero, Services, configuration/credentials/trust, all PVCs/PVs (ten recorded Bound pairs), all evidence and original verdicts. Observer KafkaUser UID `835441b6-3130-4907-a448-6b6325a7daa1` and generated/delivered Secret metadata must remain unchanged. Do not remove tracking metadata, finalizers, ACLs or credentials on retained resources. No other workload is stopped, started or restarted; no tests or topic data; external notifications remain disabled.

## Evidence and freshness

Sources are clean `kaas` commit `d0d9ddc7ab80df3b230e3e4e5e9d237e615ac5bd`, original December 3 cleanup inventory, December 4 06:04 UTC Phase 2 closeout, the historical pinned observer registration source `a113d28508e967dfdf7d5cb15125f2fde370aeb3`, and the current shared coordinator records. Exact file hashes are in `source-inputs.json`.

VERIFIED locally: prior sealed Phase 2 records, selected candidate names/UIDs and source mapping, and the workspace archive SHA256 `7d70f8b4e4527edc383c49949f23b94c02a72a7f1e77838ee984f26064d47dba` / 15,236,120 bytes. Both archive copies were byte-verified before Phase 2 scale-down at December 4 06:01:29 UTC; the sandbox copy was not reread now. Sandbox copy stays on `kaas-demo/kaas-r2-native-evidence`, `/var/lib/r2/cleanup-archive/phase1-20261203-7d70f8b4e452.tar.gz`; workspace copy is `docs/reviews/kaas-cleanup-phase1-2026-12-03/phase1-archive.tar.gz`. Minimum hold remains December 10, 18:07:54 Israel / 16:07:54 UTC; no automatic deletion authority afterward. Original data/journals, including the large separately indexed continuity export, remain protected.

OPEN until a later authorized execution: current identities/health/finalizers, full current specs/ownership and project role/repository/controller dependencies. Saved normalized inventory is not a complete restore manifest; do not reconstruct live configuration from it. No new evidence endpoint, helper Pod or scale-up is needed for this approval preparation.

## Procedure after explicit approval

1. Authenticate using verified TLS without saving credentials. GET the exact targets and managed KafkaUser, all Applications/ApplicationSets and candidate owner references, project roles and tokens metadata, project-scoped repository/cluster references, managed Argo RBAC/global-project references, current health, evidence replica counts and PVC/PV identities. Inspect sensitive references without exporting Secret values or token material. No probes or application traffic.
2. Require exact UIDs/source mapping, no deletionTimestamp, no active sync/operation or unapproved spec drift. A missing target is recorded as already absent, not recreated. Any unexpected owner, parent Application or ApplicationSet that could recreate targets blocks the affected removal. Require empty target ownerReferences and finalizers; **do not strip finalizers** to force progress. Saved inventory reported the Application finalizers empty; fresh checks are mandatory.
3. Archive exact full target specs/restore metadata locally, excluding server-owned fields from restore copies; retain private sensitive role/token metadata securely if encountered. Preserve KafkaUser spec/UID and Secret metadata fingerprints, the ten kept Application specs/pins, evidence replicas, storage bindings and service Pod identities/restarts. Compare with accepted baseline. Any active credential/project dependency holds that project; never revoke or migrate it implicitly.
4. Remove only the approved Application with an exact API DELETE using **current UID and resourceVersion preconditions and Orphan propagation**, only after the no-finalizer/no-owner gates. No bulk selectors, force, prune, Argo sync or default cascade delete. Argo finalizers can delete managed resources independently of Kubernetes propagation; Orphan propagation alone is insufficient. Wait boundedly for absence; if finalization is unexpected, stop and preserve remaining objects.
5. Recheck project references immediately before each project operation. Remove each approved, unused AppProject with the same identity guards only if all application/role/token/repository/cluster/global-project/RBAC dependencies are absent. If a project is still in use, **skip and report it**, rather than changing access or extending scope. Do not bypass protection finalizers.
6. GET-only closeout: ten protected Applications keep specs/source pins and Synced/Healthy state; Kafka Ready and service Pods stable; observer user/credential metadata unchanged; evidence replicas zero; every recorded PVC/PV UID, binding and reclaim policy preserved. Expected only the approved Argo objects absent. Save sanitized receipts, observation times and C8→C0 handoff. No test needed. Do not claim current service readiness if any check cannot complete.

## Stop, containment and rollback

Stop before the first affected mutation on UID/source/owner mismatch, changed health, new active work, missing archive/custody record, unexpected finalizer, nonempty project dependency, inability to preserve data, or any required operation outside the three-object allowlist. After an unexpected result, do not proceed to the next object. Preserve storage, credentials and evidence access dependencies.

Rollback is metadata restoration, not data recovery: recreate deleted AppProjects first from exact fresh archived specs, then recreate the observer Application at its original source pin/directory selection, manual sync, retry limit zero and no resources finalizer. Preserve original role configuration only in secure local restoration material; no token rotation or credential replacement. Recreated Argo objects receive new UIDs; this cannot restore the old UID. Restoring the Application must not sync or modify the retained KafkaUser, and no workload starts. If the KafkaUser/spec/credential fingerprints differ, stop and request an explicit repair decision; do not sync as an automatic fix. No rollback is executed or automatically enabled by this package.

## Technical basis and limits

Argo CD 3.5 documentation explains non-cascading deletion and resource-finalizer behavior: [Application deletion](https://argo-cd.readthedocs.io/en/release-3.5/user-guide/app_deletion/). The [projects documentation](https://argo-cd.readthedocs.io/en/stable/user-guide/projects/) describes project RBAC and scoped repositories/clusters, supporting a broader unused-project check than merely counting Applications. Reviewed December 4, 2026. This is documentation/source review, not a live installed-build deletion experiment. No tests were run.

## Approval requested, not assumed

Approve **only** retirement of the one observer Application without cascading and the two named AppProjects if freshly proven unused, with retained KafkaUser/credentials, all service/evidence/storage resources protected, and no tests or workload changes. This is the only owner decision needed for the proposed scope. No credential or storage disposition decision is bundled in it. `approval.disabled.json` remains disabled and contains no usable execution authority.
