# Opt-in Orders tenant example

One topic (`orders-created`), producer (`orders-producer`) and consumer (`warehouse-consumer`, group `warehouse-orders`). Six-hour retention, RF2/minISR2, one partition,3MiB protocol ceiling; example producer64KiB/s and consumer256KiB/s settings. These are sandbox-derived explanatory values, not a production throughput recommendation.

Resources are namespace-free. The explicit environment tenant overlay supplies the Kafka namespace. This catalog is not included in platform roots and creates no client Job, schema or account in Keycloak. Follow the [user guide](../../docs/tenant-onboarding.md). The Orders/Warehouse application is not implemented by these manifests.
