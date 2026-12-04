# Reuse and configure the existing sandbox

The customer starting point is an existing KaaS service, not a fresh installation. Start with the [customer journey](customer-journey/conversation-example.md), [reviewed onboarding and connection worksheet](customer-journey/orders-warehouse-onboarding-worksheet.md) and [user guide](tenant-onboarding.md). The worksheet is **Reviewed for the bounded demonstration; deferred items remain open.** Reuse the current namespaces, operators, identity provider, storage, GitOps owners and service resources.

The earlier bounded Orders/Warehouse demo reused tenant A and reconciled four events, 1,212 Kafka value bytes, in 10 seconds at offsets 6029→6033, with lag zero. The later [role-by-role tenant-A run](demos/orders-warehouse-demo-20261204-1844/README.md), `demo-20261204-1844`, separately reconciled **four events, 1,180 value bytes, 11 seconds and offsets 6033→6037**, with lag zero. Two logical roles share one executable/Pod; Warehouse stores durable JSON receipts. Neither run demonstrated new tenant provisioning, ongoing capacity or a production deployment.

Both runs reused the tested image and its accepted `DEMO-a-<n>` order IDs. The current source additionally includes the run ID in order IDs; that change compiled offline but is not included in the tested image and still has not been run.

The two earlier Jobs and later role-by-role Job are suspended in their recorded end states; runtime templates remain disabled. This guide provides reviewed procedures and repository references; it authorizes no install, sync, credential operation or new run. Saved observations below are not fresh health checks.

## Responsibilities before configuration

| Role | Responsibility and handoff |
|---|---|
| Architect / service owner | Owns service scope, operating agreement and service-level decisions. Keeps support and dependency boundaries explicit. |
| Application teams | Submit requirements/change requests. Orders owns `OrderCreated`; Warehouse reviews changes affecting consumption and owns processing adjustments. Receive approved settings/credential references from Platform and protect them. |
| Platform owner | Reviews technical configuration and authorizes manual Argo CD sync. Owns reachability/policy, certificate/trust configuration and controlled credential delivery plus authorized renewal/replacement. Supplies readiness/configuration/access findings. |
| Operations | Owns routine observation, first response and incident coordination. Combines application evidence with service-health observations, involving Platform and application owners as appropriate. |

Contacts, named custodians, support hours, backup, escalation, access arrangements and the exact request/approval route remain open. Role assignment grants no permissions. Use the [operating contract](operating-contract.md), including its fill-in section for new tenants, to record applicable agreements before operational use.

## Existing service and GitOps ownership

The [sandbox inventory](../environments/sandbox/README.md) groups the existing 26 service objects: Kafka/KRaft/Cruise Control, Registry/PostgreSQL, broker metrics/rules and tenant A/B topics/users. Reuse existing Argo CD, Streams operator, Keycloak integration and platform monitoring; this repository does not bootstrap replacements. See [GitOps authority](../gitops/bootstrap/README.md) for the prerequisite boundary.

The seven existing Applications adopted this repository at immutable revision `328468f2ba7f7a41dfa61985d88e2362517a57f8` and were observed Synced/Healthy on December 3, 2026. That source adoption is complete; documentation publication does not update these pins or require repeating the adoption. The [source-adoption record](source-adoption.md) provides optional provenance.

| Existing Application in `openshift-gitops` | Component source path |
|---|---|
| `kaas-demo-kafka` | `environments/sandbox/kafka` |
| `kaas-c5-postgres` | `environments/sandbox/registry/postgres` |
| `kaas-c5-registry` | `environments/sandbox/registry/application` |
| `kaas-demo-observability` | `environments/sandbox/monitoring/collection` |
| `kaas-dashboard-recordings` | `environments/sandbox/monitoring/recording-rules` |
| `kaas-sbx-tenants-a` | `environments/sandbox/tenants/a` |
| `kaas-sbx-tenants-b` | `environments/sandbox/tenants/b` |

Do not apply the aggregate sandbox Kustomization as another Application: it is an inventory/reference, not a replacement owner. Existing platform/operator Applications may retain separate sources. Omitted historical objects must not be pruned implicitly; further cleanup requires its own inventory, custody and deletion authorization. No historical test or cleanup archive is a prerequisite for following the customer journey.

## Prepare an application handoff

For a new stream, applications submit the manual [tenant request](../tenants/template/request.yaml.template). Platform reviews it and prepares explicit topic/user/ACL/quota settings using the [tenant templates](../tenants/template/README.md). The worksheet does not provision resources automatically, and the existing demo needs no new tenant resources just to explain its tested behavior.

Platform supplies exact endpoints, topic/group, independent producer/consumer credential references, Kafka and Registry trust, schema version/hash and agreed limits. The [worksheet connection section](customer-journey/orders-warehouse-onboarding-worksheet.md#4-connection-and-credential-handoff) records the demo references. Credentials are not stored in Git. Named custody and rotation/revocation procedures remain open; existing Secret names do not establish current token validity or permission to retrieve them.

Retain the bounded example’s one-Pod placement in `kaas-demo`, internal Kafka TLS/SCRAM and Registry HTTPS through the approved paths. Ongoing placement and outside-cluster access remain separate decisions. Registry access does not grant Kafka permission. Keep certificate/hostname verification enabled. Platform owns network/trust and controlled delivery; Operations coordinates access incidents with Platform.

The example source and [disabled runtime package](../packaging/orders-warehouse/README.md) are integration references, not instructions to start another Job. The run-ID order-ID source change needs a reviewed image rebuild/source binding before a separately authorized run; do not execute the older pinned image expecting that change.

## Recorded role-by-role application handoff

The [run report](demos/orders-warehouse-demo-20261204-1844/README.md) demonstrates use of the existing service under explicit one-run authority, not another installation or source adoption. Platform verified Kafka/topic/user/Pod readiness, Registry HTTP 200, tenant Argo Synced and Empty/caught-up group state at offset 6033. It verified and replaced only the two expired Registry token Secrets through the delivery helper, reusing CA ConfigMaps. Developers checked schema/hash, topic/group and mounted references in uniquely named armed runtime/arming ConfigMaps; Operations started one new Job.

Orders published four records; Warehouse decoded and synced four receipts before explicit offset commits. The [journal](demos/orders-warehouse-demo-20261204-1844/journey.jsonl), [example receipt](demos/orders-warehouse-demo-20261204-1844/demo-20261204-1844-0.warehouse.json), other receipts in the [evidence folder](demos/orders-warehouse-demo-20261204-1844/) and [SHA256SUMS](demos/orders-warehouse-demo-20261204-1844/SHA256SUMS) support four ACKs/receipts/commits and final end=commit 6037/lag zero/Empty group. Client exit was zero; Job start/completion were `2026-12-04T16:47:02Z` / `2026-12-04T16:47:13Z`.

Platform suspended only the new `kaas-orders-warehouse-demo-20261204-1844` Job after reconciliation; the two earlier Jobs retained their UIDs, resource versions and suspended state. Tokens were left to expire. No Kafka/topic/user/ACL/quota, Argo, Keycloak or Registry configuration change, offset reset or image rebuild occurred. Existing evidence PVC originals and workspace/committed exports were retained; export used bounded Pod-log frames from synced files, without an independent post-exit PVC remount/readback.

These are saved observations and result evidence, not current health/credential-validity checks, reusable offsets or authority to repeat token replacement, runtime creation or execution. The later run used the approval runtime variant linked by the [execution handoff](../examples/orders-warehouse/RUNBOOK.md); it did not enable the checked-in templates or move existing GitOps pins. Use the future-change procedure below only for a separately authorized change.

## Procedure for a later authorized configuration or source change

1. Applications state the need and affected contract. Platform reviews the precise component diff, ownership, dependencies, impact and rollback/reconciliation plan. Select a published immutable full commit SHA. A documentation-only change needs no cluster sync.
2. Preserve the existing Application identity, project, destination, controller/human authority and manual-sync policy. Check the existing project’s repository allowlist only if the source changes; add approved entries without removing dependencies or broadening RBAC. Do not repeat completed source adoption by default.
3. Immediately before an authorized operation, check current health, permissions, ownership and rendered diff through the approved access path. Separate a source-reference-only update with no service-spec effect from a configuration change that may roll components. Reuse unchanged evidence; select additional validation proportionate to actual changed behavior. Unexpected changes stop the operation for review.
4. Where needed, prepare the existing owner’s source update using the [Application templates](../gitops/applications/README.md), populating their published full commit pin. Removal of legacy inline transformations is safe only when the rendered values remain equivalent; never apply `kustomize:null` blindly.
5. If resource reconciliation is required and authorized, manually sync only the existing component owner, without implicit prune, force/replace, auto-sync or automatic retry. Observe readiness. Argo health is configuration/resource evidence, not proof of event delivery; a producer/consumer run needs separate scope and authorization.
6. Operations coordinates observation. Platform records configuration/readiness findings; applications reconcile any affected processing outcomes before separately authorized retry/replay. Preserve evidence and existing disabled/suspended workload controls. Publishing a commit alone authorizes no service or application execution.

Operator upgrades remain under explicit manual approval. Recheck installed-version compatibility/support before any upgrade; a source image/version pin is not permission to upgrade or downgrade. Git revert does not restore expired events, database state or every metadata/storage change.

## Adapt another environment later

Use the [environment adaptation checklist](../environments/template/README.md) and generic [new-tenant agreement](operating-contract.md#new-tenant-agreement-to-complete). Record actual storage/failure domains, resource budget, supported versions/image mirrors, namespaces, listeners/routing, identities/trust, GitOps authority, monitoring coverage, backup/recovery and support commitments. Sandbox gp3 storage, topology, names, credentials and quotas are not defaults or guarantees for another customer.

The no-loss objective, recovery target and retained-history budget require explicit failure scope, infrastructure-survival dependency and application ACK/receipt/replay responsibilities. RF2/minISR2 can make `acks=all` writes unavailable with one in-sync replica; six-hour retention is not an archive or standalone no-loss guarantee. Production sizing, broader storage/restart/database recovery, ongoing workloads, automated recovery and detailed support arrangements remain open. Reuse applicable unchanged evidence without presenting the bounded demo as acceptance of a new environment.

For normal observation, incidents and evidence custody, follow the [operations guide](operations.md). No environment or `kaas-demo` change, new run, cleanup or recurring automation follows from this document review/publication.
