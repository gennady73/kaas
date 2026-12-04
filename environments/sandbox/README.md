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

Do not apply this directory as a second owner. Source adoption is already complete. For a later authorized change, preserve the existing component owners and follow the [installation/change guidance](../../docs/installation.md), with no implicit prune/force/replace. The aggregate Kustomization is a service inventory/reference, not a new app-of-apps.

The source reference's own limits remain: historical render/catalogPASS is not an installation result, runtime checks qualify only their recorded cases, and a future operational source sync requires a narrow current diff/ownership check. No repeated behavioral campaign is required for unchanged service specifications.

## Recorded source adoption

The seven existing component owners now use this repository at `328468f2ba7f7a41dfa61985d88e2362517a57f8`; all were observed Synced/Healthy in the [December3 adoption closeout](../../docs/source-adoption.md). No service specifications changed. Six historical smoke/evidence objects were retained without pruning. This is a saved observation, not a new health check. Documentation publication does not move those pins.

## Customer handoffs

Use the [conversation example](../../docs/customer-journey/conversation-example.md), [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md) and [contract](../../docs/operating-contract.md). Platform owns technical configuration/network/trust/access delivery; Operations owns observation/first response/incident coordination; applications own event meaning and durable processing; service owner owns scope/agreement. Contacts and support/access arrangements remain open. The recorded Orders/Warehouse bounded demo reused tenant A and passed; current run-specific order-ID source has not been image-built/run. No new installation, sync, credential operation or test is authorized here.
