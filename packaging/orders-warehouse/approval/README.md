# Orders to Warehouse approval reference

**Reviewed for the bounded demonstration; deferred items remain open.** This directory preserves the disabled approval package and saved readiness records for tenant A. Read it with the [reviewed worksheet](../../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md), [conversation example](../../../docs/customer-journey/conversation-example.md), [package guide](../README.md) and [execution handoff](../../../examples/orders-warehouse/RUNBOOK.md). It is not an active approval or a pending instruction queue.

## Completed demonstration and current boundaries

The later corrected bounded demo passed: four events, 1,212 Kafka value bytes, 10 seconds, offsets 6029→6033, final lag zero and no missing, duplicate or unresolved records. The [result, reconciliation and screenshots](../../../docs/demos/orders-warehouse-owfix1-2026-12-04/README.md) record that outcome. V1 schema/rules publication and actual authorized runtime/token delivery occurred; the old preparation statements below their original timestamps do not mean those steps never happened. Both demo Jobs are suspended in the recorded end state; no fresh health observation is asserted.

Current source generates `orderId` as `DEMO-<tenant>-<runId>-<sequence>`, using unique run IDs; event IDs remain run-ID plus sequence. That source change compiled offline but has not been executed or built into an image. The retained successful image and receipts use tenant/sequence-only order IDs. A future run requiring new order IDs needs a reviewed current source/binary/image binding, not blind reuse of existing image pins or historical source locks.

The checked-in template still has false arming/runtime gates, absent authority/run ID/current offsets/readiness, a suspended Job and no `-execute` argument. Completed attempts must stay preserved; no unsuspension, credential replacement, resource registration, build or run is authorized by this README or its publication. Tenant B remains outside this tenant-A reference scope.

## Accountable roles

| Role | Responsibility and approval handoff |
|---|---|
| Architect / service owner | Owns service scope, operating agreement and service-level decisions; keeps open handoffs explicit. |
| Platform owner | Reviews technical configuration and authorizes manual Argo CD sync; owns network/trust and controlled credential delivery plus authorized renewal/replacement. Supplies current service/access/readiness findings through approved access. |
| Orders application team | Owns `OrderCreated` and producer behavior; proposes changes and obtains Warehouse review for consumption impact. |
| Warehouse application team | Reviews consumption impact and owns processing adjustments/durable receipts. Application owners reconcile outcomes before separately authorized retry/replay. |
| Operations | Routine observation, first response and incident coordination; joins application evidence with service-health observations and Platform findings. Coordinates reconciliation. |

No separate domain-owner approval role is assigned. Contacts, named custodians, access arrangements, support hours, backup/escalation and the exact request/approval route remain open. Role assignments grant no permissions. Any future operation must identify its actual authorized participants and exact scope rather than infer approval from role labels or a prior demo.

## Assets and saved readiness

| Asset or area | What is recorded | What must not be inferred |
|---|---|---|
| [approval.disabled.json](approval.disabled.json), [preparation-result.json](preparation-result.json) | Historical disabled proposal, readiness approach and original unexecuted orchestration fields; the approval record also links the later successful run. | Not current authorization, health or a claim that subsequent deployment never occurred. |
| [control-plane-readiness.json](control-plane-readiness.json) | Saved service/claim/namespace identity and configuration observations. | Not fresh Kafka/Argo health, current filesystem permission/free-space proof or live access permission. |
| [offset-readiness.json](offset-readiness.json) | Saved Empty group/members zero, committed=end=6029 and lag zero on partition 0 before the historical run. | 6029 and the later successful 6033 are not reusable future baselines. |
| [registry-route-network.json](registry-route-network.json), [registry-egress.disabled.yaml](registry-egress.disabled.yaml) | Historical route/destination observations and exact narrow TCP443 policy proposal, reusing existing DNS/Kafka paths. | Saved LB addresses/router endpoints do not establish current DNS or in-Pod reachability. Do not apply a stale policy or broaden egress implicitly. |
| [tenant-a.disabled.yaml](tenant-a.disabled.yaml) | Three objects: false arming map, false runtime map and suspended Job; approval variant adds init/free-space and post-exit evidence-export handling. | Not identical to the top-level tenant template, not armed, and not an automatic runtime owner. No active GitOps root registers this directory. |
| [export-log-evidence.py](export-log-evidence.py) | Offline extraction of fixed journal/receipt frames into a new destination. | Does not start a workload, supply missing log frames or issue a delivery PASS. |
| [delivery plan](../delivery/delivery-plan.disabled.json) | Disabled just-in-time reader-token/CA delivery preparation; v1 schema status is published. | Fixed Secret names do not establish token validity or authority to retrieve/replace them. |

Historical JSON/checksum/readiness records retain their original snapshot scope. Interpret them alongside the successful run, without rewriting past evidence or treating stale `not applied`, `NOT_RUN` or `not delivered` fields as current global state.

## Scope for a future request

A future request must distinguish build/image publication, disabled-resource registration, credential delivery and one bounded run. Approval of one does not authorize the others. The current task authorizes none of these operational actions.

Retain existing tenant-A topic/group/users, published `orders-warehouse-sandbox/order-created/1` and worksheet hash, custom `kaas-avro-envelope-v1` framing, Kafka TLS/SCRAM and Registry HTTPS through approved paths. No schema republication, new topic/user/PVC, Keycloak change, privilege expansion, broker restart or old evidence-service restart is inherent in the demonstration.

Retain one Pod/two logical roles in `kaas-demo`, the existing evidence PVC and a new isolated run directory. The trusted init mounts the PVC root to check access and at least 1 MiB free space before preparing `orders-warehouse`; the main container sees its subdirectory. This root access needs explicit review. Preserve protected archives; on permission/space failure stop without chown/chmod/deletion or implicit ownership repair. Review the effective chosen template rather than assuming another variant's guards or security context.

The bounded envelope is four events, each at most 4,096 full Kafka value bytes and at most 16 KiB total value bytes, excluding keys and protocol/TLS/replication overhead. Main-container request is 100m CPU/256 MiB and limit 500m/512 MiB; init request is 10m/32 MiB and limit 100m/64 MiB. The process has 240-second cooperative/285-second hard bounds, with a 295-second Job deadline inside the maximum 300-second client-test envelope. Wrapper export shares the Job deadline; a timeout can leave partial evidence. No automatic tenant-B run or retry is included.

## Preconditions and controlled handoff after separate authorization

1. **Record exact authority:** selected source/image/schema pins, unique Job/map/run-directory names and run ID, traffic limits, stop owner/window and approved custody/export path. Preserve both completed Jobs and disabled shipped templates. For run-specific order IDs, obtain a reviewed rebuilt image first under its own authorized scope.
2. **Refresh volatile conditions:** Platform supplies current service/access/trust findings, same approved claim/namespace identities, writable/free-space conditions, current route destination set and exclusive-use arrangements. Recheck destination-specific policy if DNS/IP changes; no broad egress fallback or separate probe workload is implied.
3. **Refresh group state:** require one partition, Empty group with no active members, committed=end/no backlog and no competing producer/consumer. Set actual offsets and readiness time less than two minutes before client start. No offset reset or invented missing state. Code checks are not a distributed exclusivity lock.
4. **Prepare approved runtime:** use a separate private configuration with unique `run_id`, matching wrapper run-id key, authority, current baseline and readiness timestamp. Immutable false maps cannot be patched into armed maps; review new unique maps before creation. A registration-only scope does not authorize arming or starting a Job. Do not apply a whole directory implicitly.
5. **Deliver credentials only under explicit authority:** Platform supplies approved Kafka/Registry trust and password/token references; applications protect them. Demo Registry tokens were two separately issued tokens for the same reader identity, with observed 300-second lifetime and at least 240 seconds remaining targeted at delivery. No automatic refresh loop or new identity/grant is implied. The helper stops on fixed-name collisions; expiry/partial delivery needs reconciliation and separately authorized replacement.
6. **Run once only if expressly authorized:** the selected reviewed runtime needs consistent arming/runtime flags and explicit execution argument as well as the approved Job start. Retain `acks=all`, producer idempotence disabled, zero native retries and one send/event; sole consumer manually reads partition 0, syncs receipt then explicitly commits. Unexpected/ambiguous results stop processing. No automatic second attempt is authorized.
7. **Preserve and reconcile:** capture bounded logs (up to 524,288 bytes), exit/process/Pod/image identity and post-run group/offsets. The wrapper exports fixed journal/four-receipt frames; the extractor enforces a new local destination and byte checks. Application owners reconcile intended IDs/hashes, ACKs, receipts and committed next offsets, coordinated by Operations with Platform findings. Expected final end=commit=baseline+4 and missing/duplicate/unresolved zero. A log line or green Pod alone is insufficient.

Keep originals on the existing evidence PVC and exported copies/hashes in the shared workspace under the minimum seven-day hold. Expiry grants no deletion authority. Preserve partial receipts/logs/offsets if export or execution is incomplete; do not overwrite receipts, reuse completed run directories, reset groups, change quotas/credentials or touch protected archives as an implicit repair. Application owners reconcile before separately authorized retry/replay.

## Deferred decisions and authority boundary

Named custody/access, detailed support and approval routes, longer-term retention/telemetry and ongoing workload remain open. Real Warehouse database, automated recovery, exactly-once business processing, ongoing scaling and detailed rollout/compatibility/replay procedures remain separate designs. Retain six-hour retention and RF2/minISR2 without claiming they alone guarantee no loss; one in-sync replica can make `acks=all` writes unavailable. Account for unread age, outage and catch-up.

Use the [operating contract](../../../docs/operating-contract.md) and [operations guide](../../../docs/operations.md) for service and incident boundaries. No demo, helper, image build, deployment, environment or `kaas-demo` change follows from this approval-README update/publication.
