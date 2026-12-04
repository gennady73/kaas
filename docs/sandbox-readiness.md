# Existing sandbox and future bounded use

The service is already deployed. The recorded Orders/Warehouse bounded demonstration passed with four events, 1,212 Kafka value bytes, 10 seconds and final lag zero. Both Jobs are suspended in the recorded end state; this page is not a fresh live-health check or permission to rerun.

Start with the [customer journey](customer-journey/conversation-example.md), [reviewed worksheet](customer-journey/orders-warehouse-onboarding-worksheet.md) and [contract](operating-contract.md). The worksheet is **Reviewed for the bounded demonstration; deferred items remain open.** Contacts/support/access and ongoing workload/recovery design remain open.

## If a later run is requested

1. Record exact case, tenant/topic/group/schema, unique run identity, limits, authority, stop owner and custody. Current source includes run-specific order IDs; the historical successful image does not. Review source/binary/image binding and separately authorize any needed build/publication. Do not rerun old Jobs to explain existing results.
2. Platform provides current health/permissions, approved network/trust/credential delivery and storage findings. Retain one-Pod/two-role placement and existing tenant resources unless an explicit change is reviewed. Documentation publication requires no cluster sync.
3. Application owners confirm exclusive Empty/caught-up group use and fresh baseline/readiness evidence; old offsets are not execution inputs. Keep existing templates disabled and completed attempts suspended. Follow the [runbook](../examples/orders-warehouse/RUNBOOK.md) and [package guidance](../packaging/orders-warehouse/README.md) for precise limits and guards.
4. Retain durable JSON receipts and journal on the existing evidence PVC, export copies/hashes to the workspace and preserve the minimum seven-day hold. No stopped evidence service needs restarting for this demo accounting. A separate older harness may have different sink requirements; do not apply those requirements to this example implicitly.
5. Operations joins application evidence with service health; application owners reconcile partial/ambiguous outcomes before separately authorized retry/replay. Platform supplies configuration/access/infrastructure findings. No automatic reset, credential replacement, broader egress or cleanup is a repair step.

## Limits

The bounded result is not ongoing capacity, independent application scaling, real Warehouse database/exactly-once processing or broad storage/restart/Registry recovery acceptance. Keep no-loss/recovery responsibilities and six-hour retention/catch-up limits explicit. Broker health and Registry login alone do not establish processing success. See the [operations guide](operations.md) for recording-rule gaps, incident procedures and open support/access handoffs. No new run, environment or kaas-demo change is authorized here.
