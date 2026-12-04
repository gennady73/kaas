# Kafka event transport component

Kafka carries events; KRaft manages cluster metadata; persistent claims retain broker data. The [sandbox configuration](../../environments/sandbox/kafka/resources.yaml) records Kafka 4.2.0, three dual-role nodes with 20 Gi claims, internal TLS/SCRAM, ACL authorization, RF2/minISR2 and six-hour retention. Cruise Control is configured; no rebalance request is created here. These are sandbox settings, not production sizing or an availability guarantee.

Platform owns technical configuration review/manual-sync authorization, listeners, network/trust and operator/dependency operation. Operations observes service health and coordinates incidents; applications own ACK handling, durable processing and replay. With `acks=all`, writes can be unavailable with one in-sync replica. Retention is not an archive/no-loss guarantee; account for unread age, outage and catch-up and the inherited persistence boundary.

Use the [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md), [operating contract](../../docs/operating-contract.md) and [operations guide](../../docs/operations.md). Reuse the existing owner; no reinstall, automatic upgrade, run or environment change is authorized. Ongoing workload/scaling and broader recovery remain separate decisions.
