# Operating contract

This is the starting service contract to complete for each environment and tenant. It preserves the source sandbox's accepted scope and limitations; it does not grant a production SLA or qualify another environment.

| Subject | Platform owner | Application / tenant owner |
|---|---|---|
| Provisioning and changes | Review Git, pin source and authorize manual sync; operate operators and failure domains | Request topic, identities, retention, volume/size envelope and ownership; no unmanaged topic creation |
| Access | Configure TLS/trust, SCRAM users, exact ACLs and controlled credential delivery | Protect credentials, use only approved topics/groups, coordinate rotation and reconnect |
| Schema | Operate Registry/IdP integration, persistence and authorized role mechanisms | Producer/consumer/domain owners agree meaning, compatibility policy and versions; integrate serializers |
| Rates and sizes | Set per-principal quotas and record/fetch limits for the agreed envelope | Respect limits, handle throttling/backpressure, request increases before exceeding the contract |
| Retention | Apply six-hour selected policy and agreed storage budget | Monitor lag; fit pre-outage lag + outage + catch-up inside retention; maintain required business archives |
| No-loss objective | Preserve agreed replication/ISR/storage and recovery procedures, and identify infrastructure-survival dependency | Use ACK outcomes correctly; preserve durable receipt before commit; make retries/replay safe |
| Availability and support | Define tested failure scope, responder, escalation/contact and change window | Reconnect safely; report sanitized errors and business impact; own downstream availability |
| Monitoring | Operate collection/dashboards and separately selected notification routing | Supply client delivery/processing/lag telemetry; broker metrics alone do not prove business completion |
| Recovery and evidence | Preserve authoritative logs/offsets, named custody and separately approved fault/restore procedures | Participate in record reconciliation and downstream replay decisions |

The selected starting profile uses RF2/minISR2/acks=all, six-hour retention and TLS/SCRAM. Acks=all writes can be unavailable with only one in-sync replica. Retention is not an archive or a zero-loss guarantee. The no-loss objective and three-hour recovery target are retained; inherited storage-survival evidence and actual failure assumptions must be identified for the target.

Per-user quotas operate at the broker/principal scope; the example producer64KiB/s and consumer256KiB/s values are sandbox-derived settings, not a tenant-global throughput guarantee or production sizing. Payload feasibility must include batch/serialization overhead and the effective quota window.

For a new environment, record the service owner/approver, application contacts, support hours/escalation/backup, evidence retention/backup location, metrics retention, storage/resource budget and supported recovery categories. Do not silently inherit sandbox contacts or evidence-retention settings.

The historical source sandbox was accepted only with A1–A7 limitations. Its controlled follower restart passed, while broader restart/storage evidence, 24-hour continuity and production capacity remain unqualified. The copied service definitions are unchanged; their existing scoped evidence is reused. No new deployment or test was run for this copy. Gravitino is cancelled; Registry deletion and external notifications remain outside the prepared activation scope. No test or recurring automation is installed by this contract.
