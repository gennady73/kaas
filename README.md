# Kafka as a Service on OpenShift

The existing shared sandbox service, distilled into a service-only repository. **Reuse the working service; do not reinstall it or restart its qualification from zero.**

| Reader | Start here |
|---|---|
| Application developer / tenant | **[Customer journey](docs/customer-journey/conversation-example.md)** → [reviewed onboarding and connection worksheet](docs/customer-journey/orders-warehouse-onboarding-worksheet.md) → [user guide](docs/tenant-onboarding.md) |
| Platform owner | [Existing-sandbox adoption](docs/installation.md) |
| Architect / service owner | [Whole-system view](docs/architecture.md) and [operating contract](docs/operating-contract.md) |
| Operations | [Operations guide](docs/operations.md) |

For a customer journey across all four roles, read the [conversation example](docs/customer-journey/conversation-example.md), then use the [reviewed Orders/Warehouse onboarding and connection worksheet](docs/customer-journey/orders-warehouse-onboarding-worksheet.md) for the agreed responsibilities and sandbox settings. Both describe the tested bounded demonstration; deferred items remain open, and review does not authorize another run.

The [recorded Orders/Warehouse walkthrough](docs/presentations/kaas-tenant-walkthrough-2026-12-02/tenant-walkthrough.md) is optional supporting material for the successful demo, rather than the onboarding starting point.

## Actual implementation

`environments/sandbox/` contains the existing 26 service objects, grouped into Kafka, Registry/PostgreSQL, broker monitoring and the two tenant examples. Original names, namespaces, endpoints, image pins and specifications are preserved. Its small Kustomizations only group those objects; there are no new transformation patches or renamed resources.

`platform/` describes the service components; the implemented profile is the existing sandbox. `environments/template/` records future environment adaptation inputs. Sandbox-specific configuration stays in the sandbox directory. `tenants/template/` reuses existing request/CR patterns. The [Orders/Warehouse example](examples/orders-warehouse/README.md) now includes locally compiled schema-aware application source and disabled tenant configurations. Its bounded schema-aware sandbox demo passed with four reconciled events; it uses two logical application roles in one executable. Both demo Jobs are suspended; source templates remain disabled.

`gitops/` documents source-only adoption by the **existing** Applications, completed at pinned commit `328468f`. It registers no new owner and enables no automated sync/pruning. Current operators, IdP, namespaces, Secret/CA delivery and monitoring infrastructure are reused. No new namespaces or parallel deployment are proposed for this sandbox.

## Qualification and current state

The source sandbox handover was accepted with A1–A7. Its scoped client/security/schema/payload/quota/recovery results are reused with their original limits; no claim is upgraded by this copy. R3-08 remains suspended for the real environment; production acceptance remains open. See [source equivalence and provenance](docs/source-provenance.json).

[Source adoption completed](docs/source-adoption.md): seven existing Applications were observed Synced/Healthy at `328468f`, with all 26serviceobjects unchanged. Historical tests, probes, collectors and evidence remain in [kaas-demo](https://github.com/gennady73/kaas-demo). Its checkout is unchanged; no tests or cleanup accompanied the move. Later documentation commits do not repin the service.


[Phase 1 cleanup](docs/cleanup-phase1-result.md) retired obsolete Jobs/owned Pods. [Phase 2](docs/cleanup-phase2-result.md) stopped the two evidence Deployments after archive verification. KaaS, Services/configuration/credentials and all PVCs/PVs remain; no later cleanup is active.

[Phase 3 completed](docs/cleanup-phase3-result.md): one test Argo Application and two unused AppProjects retired; observer credentials, KaaS, evidence and all PVCs/PVs preserved. No further cleanup is enabled.

[Phase 3B completed](docs/cleanup-phase3b-result.md):47unused run ConfigMaps consolidated into two verified immutable namespace archives;26 heldmaps/service/credentials/storage preserved. [Remaining cleanup](docs/cleanup-remaining.md) is optional housekeeping; no further cleanup is required to use KaaS.

[Phase 3C completed](docs/cleanup-phase3c-result.md): required evidence archived and two terminal Build Pods retired, with all Build/image history, credentials and storage preserved. Cleanup can end. [Ready for sandbox use and bounded test cases](docs/sandbox-readiness.md), subject to current health/access, a scoped test plan and an evidence destination.

[Orders/Warehouse image and disabled runtime package](packaging/orders-warehouse/README.md): build instructions, suspended tenant alternatives and credential/storage/network prerequisites. The [image is built and content-verified](packaging/orders-warehouse/IMAGE-BUILD.md); source templates remain disabled; the single demo attempt is recorded below.

[Orders/Warehouse single demo result](docs/demos/orders-warehouse-2026-12-04/README.md): stopped at consumer initialization before publishing;0events/bytes, offsets unchanged. Partial evidence and screenshots retained; terminal Job suspended, no retry.

**Orders/Warehouse bounded demo passed:** [four schema-aware events reconciled in10seconds](docs/demos/orders-warehouse-owfix1-2026-12-04/README.md),1212valuebytes, offsets6029→6033/lag0. Corrected source, image pins, receipts and screenshots included; both Jobs suspended. The earlier failed attempt remains historical evidence.

**Role-by-role demo passed:** [tenant-A result, journal, four receipts and evidence hashes](docs/demos/orders-warehouse-demo-20261204-1844/README.md) for `demo-20261204-1844`: four events, 1,180 value bytes, offsets 6033→6037, lag 0, in 11 seconds. The new Job was suspended after completion; the tested image was reused without rebuilding.

[Presenter guide](docs/presentations/kaas-tenant-walkthrough-2026-12-02/presenter-guide.md): explain the tenant journey, operating contract and successful demo using the recorded screenshots. The [updated PowerPoint](docs/presentations/kaas-tenant-walkthrough-2026-12-02/kaas-tenant-walkthrough-revised.pptx) follows the successful journey with the actual demo screenshots and results.
