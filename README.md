# Kafka as a Service on OpenShift

The existing shared sandbox service, distilled into a service-only repository. **Reuse the working service; do not reinstall it or restart its qualification from zero.**

| Reader | Start here |
|---|---|
| Application developer / tenant | **[User guide](docs/tenant-onboarding.md)** |
| Platform owner | [Existing-sandbox adoption](docs/installation.md) |
| Architect / service owner | [Whole-system view](docs/architecture.md) and [operating contract](docs/operating-contract.md) |
| Operations | [Operations guide](docs/operations.md) |

## Actual implementation

`environments/sandbox/` contains the existing 26 service objects, grouped into Kafka, Registry/PostgreSQL, broker monitoring and the two tenant examples. Original names, namespaces, endpoints, image pins and specifications are preserved. Its small Kustomizations only group those objects; there are no new transformation patches or renamed resources.

`platform/` describes the service components; the implemented profile is the existing sandbox. `environments/template/` records future environment adaptation inputs. Sandbox-specific configuration stays in the sandbox directory. `tenants/template/` reuses existing request/CR patterns. The Orders/Warehouse material remains illustrative application guidance, not a running application.

`gitops/` prepares source-only adoption by the **existing** Applications after publication/review. It registers no new owner and enables no automated sync/pruning. Current operators, IdP, namespaces, Secret/CA delivery and monitoring infrastructure are reused. No new namespaces or parallel deployment are proposed for this sandbox.

## Qualification and current state

The source sandbox handover was accepted with A1–A7. Its scoped client/security/schema/payload/quota/recovery results are reused with their original limits; no claim is upgraded by this copy. R3-08 remains suspended for the real environment; production acceptance remains open. See [source equivalence and provenance](docs/source-provenance.json).

The service definitions are copied without changing their specifications. Publishing them does not by itself change the running sandbox; adopting their source is a separately recorded operation. No workload test or cleanup is part of this source move. Historical tests, probes, collectors and evidence remain in [kaas-demo](https://github.com/gennady73/kaas-demo). That repository and the running service were left unchanged.
