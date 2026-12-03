# Existing sandbox service

This is the existing service configuration, not a new installation or invented namespace layout. All26objects are unchanged in meaning from the accepted source reference. Only file grouping/Kustomization paths differ.

| Component | Existing namespace / identity | Resource path |
|---|---|---|
| Kafka/KRaft/Cruise Control | `kaas-kafka/kaas-dev`, node pool `dual-role` | `kafka/` |
| Registry/database/TLS | `kaas-c5-registry`, Registry `kaas-c5-registry` | `registry/postgres/`, `registry/application/` |
| Broker collection | Existing broker metrics ConfigMap and PodMonitor in `kaas-kafka` | `monitoring/collection/` |
| Dashboard recording rules | Existing broker rules in `kaas-kafka` | `monitoring/recording-rules/` |
| Tenant A/B | Existing four topics/four identities in `kaas-kafka` | `tenants/a/`, `tenants/b/` |

SandboxURLs,gp3storage,sizing,namespacepeers,principal-specific metrics and OIDC references are intentionally preserved here. They are existing configuration, not production defaults. Reuse existing operators, Keycloak/realm/clients, credentials/trust delivery and platform monitoring; no bootstrap realm import is included.

Do not apply this directory as a second owner. Adopt the component source paths using the existing Argo Applications under the [source-adoption procedure](../../docs/installation.md), with no prune/force/replace. The aggregate Kustomization is a service inventory/reference, not a new app-of-apps.

The source reference's own limits remain: historical render/catalogPASS is not an installation result, runtime checks qualify only their recorded cases, and a future operational source sync requires a narrow current diff/ownership check. No repeated behavioral campaign is required for unchanged service specifications.
