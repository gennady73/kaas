# Reuse the existing sandbox; adopt the clean source

The service is already deployed and its selected sandbox scope accepted. No fresh install, new namespaces, copied credentials, operator deployment or repeated behavioral campaign is needed just to move unchanged configuration into this repository.

## What is already done

- Existing Kafka/KRaft/storage/listeners, tenant topics/users/ACLs/quotas, Registry/PostgreSQL/Keycloak integration, GitOps authority and broker monitoring.
- Scoped client/security/schema/payload/quota results and one controlled follower restart. R3-05's raw audit remains INCONCLUSIVE; its combined review supplies the scoped PASS. R3-07 qualifies only that restart case. A1–A7 remain accepted sandbox limits; production acceptance and inherited target-storage claims remain open.
- The26serviceobjects in this repository are semantically identical to the existing reference. Kafka/pool/topic/user specifications also match the last saved R3-07 runtime configuration. No behavioral result was rerun or newly inferred by comparing files.

## Source adoption completed

The seven existing Applications were switched to `kaas` at full pin `328468f2ba7f7a41dfa61985d88e2362517a57f8` and observed Synced/Healthy on December 3. [Completion record and preservation checks](source-adoption.md). No service reinstall, resource-sync operation or repeated behavioral test was needed.

## Procedure for a later reviewed source change

1. Review/publish this unchanged service packaging. Select its immutable full commit SHA.
2. Reuse the existing sandbox and existing Argo Applications. Ensure the existing projects allow the new Git source; preserve their current destinations, identities, authority and manual-sync policy.
3. Prepare the source-only updates in `gitops/applications/`. Immediately before a later approved sync, check current ownership/readiness and the rendered diff for the selected objects. This is a narrow migration check, not restarting qualification. Unexpected service changes stop adoption for review.
4. Sync only the existing component owner, without prune/force/replace or automatic retry. Do not apply the aggregate sandbox source as a second owner. Observe reconciliation; no producer/consumer test is inherently required for a zero-service-spec change.
5. Retain historical qualification/test objects and evidence under their existing owners. Archive/cleanup is a separately approved task; no deletion is part of adoption.

| Existing Application | New source path |
|---|---|
| `kaas-demo-kafka` | `environments/sandbox/kafka` |
| `kaas-c5-postgres` | `environments/sandbox/registry/postgres` |
| `kaas-c5-registry` | `environments/sandbox/registry/application` |
| `kaas-demo-observability` | `environments/sandbox/monitoring/collection` |
| `kaas-dashboard-recordings` | `environments/sandbox/monitoring/recording-rules` |
| `kaas-sbx-tenants-a` | `environments/sandbox/tenants/a` |
| `kaas-sbx-tenants-b` | `environments/sandbox/tenants/b` |

The Kafka Application historically included smoke fixtures; the new source omits them. No-prune retention matters. Existing observability inline quota-rule patches are already materialized in the copied metrics configuration; source adoption removes duplicate transformations only after a current diff check. Do not point a second tenant Application at the same topics/users.

The original local-copy preparation performed no source switch. The subsequent authorized source adoption is complete as recorded above. R3-08 and all existing client Job suspension controls remain unchanged; deletion and external notifications remain disabled. Publishing these results does not require another sandbox login or source switch.

## A different cluster later

Use `environments/template/` as an explicit adaptation checklist. Target support/storage/identity/routing/capacity requirements still need their own evidence; they do not make the unchanged sandbox service unverified or require repeating every old test. See the operating contract and source provenance for exact limits.
