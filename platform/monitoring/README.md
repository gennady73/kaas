# Broker monitoring base

Exporter ConfigMap, PodMonitor and recording-only PrometheusRule. No test collector/evidence sink, alert receiver, email configuration or external notifications. Existing OpenShift user-workload monitoring/discovery and effective permissions are prerequisites.

Environment patches supply namespace/expected broker count for expressions. Exporter quota matching was generalized from source sandbox principals to user-only principals, with anchored attribute forms and no client-ID entity. This is a source adaptation, not a tested new exporter configuration. Review cardinality, installed exporter mappings and reload/rollout impact before activation. Sync configuration before Kafka; do not trigger a live broker rollout during preparation.
