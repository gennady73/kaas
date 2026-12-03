# Kafka as a Service on OpenShift

An application team requests an approved stream and receives a supported way to publish and consume events. The platform owns Kafka operations, access and limits; application teams own event meaning and reliable business processing.

**Source candidate only. Nothing in this repository has been deployed or tested as a new installation. Publishing these files does not activate GitOps or authorize deployment.** Adapted manifests do not inherit qualification from the source sandbox.

## Start with your role

| Reader | Guide |
|---|---|
| Developer / tenant | **[User guide: tenant onboarding](docs/tenant-onboarding.md)** — request, schema agreement, connection handoff and use |
| Platform installer | [Installation](docs/installation.md) — prerequisites and controlled sequence |
| Service owner / architect | [Architecture](docs/architecture.md) and [operating contract](docs/operating-contract.md) |
| Operator / responder | [Operations](docs/operations.md) |

## What this repository contains

- `platform/kafka/`: shared Kafka/KRaft, TLS/SCRAM and Cruise Control configuration.
- `platform/registry/`: Apicurio Registry, PostgreSQL persistence/TLS and OIDC integration with an existing identity provider.
- `platform/monitoring/`: broker metrics collection and dashboard recording rules; no external notification configuration.
- `tenants/`: request/CR templates and one opt-in example stream with producer/consumer identities.
- `gitops/`: namespace-scoped permission and manual Application registration templates.
- `environments/`: incomplete new-environment template and isolated sandbox settings; each service has its own overlay.
- `examples/orders-warehouse/`: illustrative schema and application integration design, not runnable client workloads.

There is deliberately no root Kustomization or automatic installation command. Operators, IdP, trust/Secret delivery and monitoring infrastructure are prerequisites. Read the installation sequence before registering individual Applications. Template registration files contain no usable commit pin and are outside every resource root.

The first implementation scope is a shared cluster. Dedicated-per-tenant mode, outside-cluster Kafka access, target-scale sizing/capacity, VSAN/ODF adaptation and disconnected qualification remain target work. Six-hour retention and RF2 are retained; no claim-check/offloading service is selected. Gravitino is cancelled; Helm is deferred.

Historical qualification, test Jobs, collectors, builds and evidence remain in [kaas-demo](https://github.com/gennady73/kaas-demo). They are not installation dependencies. See [source provenance and adaptation limits](docs/source-provenance.json).
