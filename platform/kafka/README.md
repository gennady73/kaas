# Shared Kafka service base

Kafka/KafkaNodePool only: KRaft dual-role layout, TLS/SCRAM internal listener, ACL authorization, RF2/minISR2,6hretention, no auto topic creation,3MiB protocol ceiling and Cruise Control configuration. Monitoring's `broker-metrics` ConfigMap must exist before broker activation.

Deployable version/image/storage/resource budgets and namespace are environment inputs. Required placeholders prevent treating this base as a ready installation. The three-replica structure is a starting shared profile, not production sizing. Client namespace labels require trusted ownership; no arbitrary test namespace is allowed. Dedicated-per-tenant mode and outside-cluster listener configuration remain separate work.
