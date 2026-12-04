# Phase 3 result — test Argo registrations retired

**Completed December 4, 2026, at 08:52:44 Israel / 06:52:44 UTC.** Owner-approved scope from `3b6240b`; C8 executed and C0 remains coordination-only. This report publishes saved execution evidence; publication does not access the sandbox, refresh health or enable further cleanup.

| Removed object in openshift-gitops | Operation | Retained dependency |
|---|---|---|
| Application `kaas-r3-config-observer` | Non-cascading retirement | Existing observer KafkaUser, ACLs and generated/delivered credentials |
| AppProject `kaas-r3-security-observer` | Removed after observer registration and dependency checks | Kafka service, tenant configuration and access credentials |
| AppProject `kaas-c5-realm` | Removed after unused-project checks | Actual Keycloak realm, clients, users and credentials |

Exactly three DELETE requests used fresh UID/resourceVersion preconditions and Orphan propagation. Each candidate had no finalizers/owner references; no finalizers were stripped, and all three absences were verified. Current target manifests and restoration copies were archived locally before removal. ApplicationSet, parent owner, project role, managed RBAC/configuration and scoped repository/cluster dependencies were checked; no remaining dependency blocked either project.

## Preserved at execution closeout

- Ten required Applications Synced/Healthy, with unchanged specifications and source pins. Seven adopted service sources remain `328468f2ba7f7a41dfa61985d88e2362517a57f8`; three required platform/operator pins remain unchanged.
- Kafka Ready; 221 kept resource fingerprints unchanged. Service Pod UIDs, container IDs, restart counts and readiness matched before/after.
- All ten PVCs remained Bound and all ten PVs were preserved. No storage, reclaim policy, credential or service configuration changed.
- 69 credential Secret metadata records unchanged. Observer KafkaUser UID `835441b6-3130-4907-a448-6b6325a7daa1` and SCRAM/ACL specification remain intact. The user is now unmanaged by Argo; Strimzi still manages it. **Its access was not revoked.**
- Evidence Deployments remain zero, with Services/configuration/trust/credentials and restoration dependencies retained. Evidence and original verdicts remain intact.

The actual Keycloak realm was not deleted or recreated. Removing its unused AppProject removed a GitOps permission container, not identity data.

## Evidence custody and limits

Workspace archive SHA256 `7d70f8b4e4527edc383c49949f23b94c02a72a7f1e77838ee984f26064d47dba`, 15,236,120 bytes, was rechecked locally during Phase 3. Its second copy remains on the protected native evidence PVC; the prior December 4 06:01:29 UTC byte verification is reused. It was not remounted or reread during Phase 3. Minimum archive hold remains **December 10, 18:07:54 Israel / 16:07:54 UTC**; this is not deletion authority after expiry. Existing separately indexed source journals/exports remain protected.

Initial read-only collection accidentally listed Applications in the default namespace, returning an empty list and a local KeyError. It stopped before any mutation. Explicit all-namespace listing corrected collection; full ownership/dependency checks then gated the three approved removals. The original error/correction records remain preserved; no product test or requalification was run.

Verified-TLS session credentials stayed memory-only and the session was closed. No credential values were exported. No tests or Kafka topic data, resource stop/start, broker restart, sync/prune, budget increase, external notifications or later cleanup occurred. This is cleanup preservation evidence, not additional production qualification.

## Published records and remaining scope

[Result](cleanup/phase3-result-2026-12-04/result.json), [guarded removal receipts](cleanup/phase3-result-2026-12-04/deletion-receipts.json), [dependency review](cleanup/phase3-result-2026-12-04/dependency-review.json), [before/after preservation fingerprints](cleanup/phase3-result-2026-12-04/preservation.json), [source custody/fingerprints](cleanup/phase3-result-2026-12-04/source-records.json), and [published file hashes](cleanup/phase3-result-2026-12-04/sha256.json). Compact receipts omit the deleted Application's old sync response history; full source records and exact restoration copies remain in the shared workspace. No raw credentials or evidence archive contents are published.

The [original disabled approval package](cleanup-phase3-approval.md) remains historical and is not re-enabled. Other support resources, smoke topics/users, observer credentials, build/image history, evidence resources and all storage remain held. No further action is authorized by these results. Both implementation repositories and cluster resources were unchanged by this publication except these documentation additions in kaas; kaas-demo remains untouched.
