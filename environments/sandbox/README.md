# Sandbox settings — proposed clean installation, not active state

This overlay separates sandbox-specific resources, versions, digest pins and endpoints from reusable bases. It is **not deployed**, does not adopt `kaas-dev`, and does not replace the old Argo Applications. No new budget or cluster change is approved by these files.

| Setting | Prepared value / boundary |
|---|---|
| Kafka / Registry / application namespaces | `kaas-service-kafka` / `kaas-service-registry` / `kaas-service-apps`; proposed new namespaces |
| Resource names | `streaming` Kafka, `dual-role` pool, `registry` Registry |
| Brokers | Three dual-role replicas;20Gi gp3-csi per broker;500m/2Gi request and1CPU/2Gi limit per broker |
| Registry PostgreSQL |10Gi gp3-csi, single replica; source CPU/memory profile preserved in settings |
| Kafka and images | Kafka4.2.0 and four source service image digests in component settings; operator/watch/build compatibility still needs checking |
| IdP | Existing sandbox3088 `kaas-c5-poc` realm, `c5-registry-api` and `c5-registry-ui` client references; no realm/user/credential copy |
| Proposed Registry routes | `kaas-service-registry-api.apps.ocp.rddgh.sandbox3088.opentlc.com` and `kaas-service-registry-ui.apps.ocp.rddgh.sandbox3088.opentlc.com` |
| Tenant catalog | Opt-in Orders/Warehouse example only; no active client workload |

The new UI host requires separately approved IdP redirects/origins and trust delivery. Referenced Secrets do not exist in the proposed namespaces merely because similarly named Secrets existed in the old project. Verify operator watch scopes and new namespace security allocations. The Kafka client namespace label allows connectivity; tenant ACLs and controlled credential/workload creation remain necessary.

Monitoring reuses the existing platform as a prerequisite. Its24hretention/4PVC24GiB source selection is not provisioned or increased here. Broker metrics/rules remain collection/dashboard-only; there are no external receivers or notification rules. Source metrics and quota rule adaptations require later review.

See [installation](../../docs/installation.md) before any rendering/adoption/deployment. The old sandbox's R3-08 and all client Job suspension controls remain unchanged. This new overlay is untested and not covered by the historical scoped acceptance.
