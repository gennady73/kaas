# Presenter guide for the Orders to Warehouse journey

Use the [revised 21-slide PowerPoint](kaas-tenant-walkthrough-revised.pptx), published in `kaas` commit `d5da7d3`, with the [walkthrough](tenant-walkthrough.md) as the reading companion. The customer baseline is the [reviewed worksheet](../../customer-journey/orders-warehouse-onboarding-worksheet.md) and [conversation example](../../customer-journey/conversation-example.md): **Reviewed for the bounded demonstration; deferred items remain open.** New users start with those customer documents; the recorded walkthrough and deck are supporting material.

Lead with: **“Orders needs to tell Warehouse that it saved and accepted a new order. KaaS joins the stream, event definition, access and operating responsibilities.”** The deck shows a successful historical four-event run and the responsibilities subsequently agreed. It does not authorize another run or establish ongoing application capacity.

The revised deck preserves all five historical images, the native receipt table and results. Current source generates run-specific order IDs, but no image was rebuilt or demo rerun. Explain that distinction on slide 11 and again beside the historical receipts on slide 14. No new screenshots, token refresh or Job startup is needed to present this material.

## Speaking route through the revised slides

| Time | Slides | Explain and show |
|---|---|---|
| 0–2 min | 1–4 | Reviewed bounded scope; configuration versus data paths; manual tenant journey. The successful demo reused tenant A rather than exercising new onboarding. |
| 2–4 min | 5–9 | Separate application, Platform, service-owner and Operations responsibilities; manual GitOps authority; actual tenant declaration/status. Slide 9's tenant Argo view remains proposed. |
| 4–6 min | 10–13 | Schema lookup, stable event identity, current order-ID source versus historical results, Orders ownership/Warehouse review, and actual published v1 screenshot. |
| 6–8 min | 14–16 | Historical completed Pod, unchanged receipt/offset table, four-event result and separate Registry/Kafka/Argo access boundaries. |
| 8–10 min | 17–21 | Recording-rule gaps, incident/reconciliation split, separate retry/replay authority, evidence hold, developer handoff and deferred decisions. Close on reviewed scope, not a production SLA. |

## Slides 1–9 Service and ownership

Git holds reviewed configuration, not events or passwords. Platform reviews technical configuration and authorizes manual Argo CD sync through the existing owner. Operators reconcile resources; Kafka carries events. Documentation publication needs no cluster sync. The captured Healthy/Synced Application is historical configuration evidence, not a current health or delivery claim.

Use slide 5's four-role table precisely:

- **Applications:** Orders owns `OrderCreated` and producer behavior; Warehouse reviews consumption impact and owns processing adjustments. Application owners supply evidence and reconcile outcomes.
- **Platform owner:** technical configuration/manual-sync authorization, network/trust, controlled credential delivery and authorized renewal/replacement.
- **Architect / service owner:** scope, operating agreement and service-level decisions.
- **Operations:** routine observation, first response and incident coordination, combining application evidence with Platform findings.

Contacts, support hours, backup, escalation, named custody/access and the exact request/approval route remain open. Do not describe the historical sandbox owner as the agreed sole responder/approver/custodian. The [operating contract](../../operating-contract.md#new-tenant-agreement-to-complete) includes a blank new-tenant section; demo settings are not new-customer defaults. Slide 9 shows a proposed tenant view, not an installed delegation or a grant of sync permission.

## Slides 10–13 Event meaning and schema access

Say: **“OrderCreated records that Orders saved a new order and accepted it for further processing. It does not assert payment completion, stock reservation or shipment readiness.”** Orders owns and approves the meaning and wire contract; Warehouse review is required for changes affecting consumption. No separate domain-owner approval role is assigned. Platform owns Registry access/trust; Operations coordinates incidents. The Registry writer account is technical ownership, not the business owner.

`eventId` identifies one event and remains stable on retries/redelivery/replay. `orderId` identifies the order. `occurredAt` is the saved-and-accepted business-transition time in RFC3339 UTC, separate from publication/consumption time; it remains stable on replay. The synthetic demo constructs its timestamp locally and does not demonstrate an Orders database transaction.

Current source uses `DEMO-<tenant>-<runId>-<sequence>` order IDs and unique run IDs to represent new orders across runs. It compiled offline but is not in the historical successful image and has not been run. Historical `DEMO-a-0` through `DEMO-a-3` receipts stay unchanged. Later corrections/cancellations are separate events/new IDs for the same order, with their own transition time; their implementation remains deferred.

![Historical OrderCreated v1 Registry capture](../../demos/orders-warehouse-owfix1-2026-12-04/screens/01-order-created-schema.jpg)

Slide 13 shows the actual `orders-warehouse-sandbox/order-created/1` artifact; technical Registry owner `c5-writer`, FULL validity/BACKWARD compatibility. Both application roles independently retrieved exact v1 content and checked the worksheet hash. Retain that v1/hash; a later version was not demonstrated. Registry rules govern publication, not arbitrary Kafka values or business approval.

The wire format is `kaas-avro-envelope-v1`: JSON containing schema reference/hash and base64 Avro binary. It is not native Apicurio/Confluent SerDes framing. Standard serializer migration and detailed rollout/compatibility/replay remain separate designs. Two short-lived Registry tokens used the same `c5-reader` identity; separate files are not independently isolated tenant users. Registry roles grant no Kafka or Argo permissions.

## Slides 14–16 Historical result and access boundaries

![Historical completed demo Pod](../../demos/orders-warehouse-owfix1-2026-12-04/screens/04-corrected-pod-completed.jpg)

The original narrow Pod capture belongs beside the editable receipt table; preserve its proportions. Orders and Warehouse are two logical roles in one Pod using separate Kafka accounts. The Warehouse effect is an exclusive fsynced JSON receipt before explicit offset commit, not a production inventory transaction.

![Historical reconciliation log](../../demos/orders-warehouse-owfix1-2026-12-04/screens/05-journey-reconciled-log.jpg)

| Recorded result | Successful historical run |
|---|---|
| Events / full Kafka values | 4 / 1,212 bytes; 303 bytes each |
| Value budget | 16 KiB, excluding protocol/replication/API overhead |
| Job elapsed / deadline | 10 seconds / 295 seconds; within the maximum 300-second client-test envelope |
| Historical orders / record offsets | `DEMO-a-0` … `DEMO-a-3` / 6029 … 6032 |
| Committed next offsets | 6030, 6031, 6032, 6033 |
| Final committed / end offset | 6033 / 6033; lag 0 |
| Group and outcome | Empty, zero members; four receipts; no missing, duplicate or unresolved records |

The [reconciliation](../../demos/orders-warehouse-owfix1-2026-12-04/reconciliation.json), [journal](../../demos/orders-warehouse-owfix1-2026-12-04/export/journey.jsonl) and [example receipt](../../demos/orders-warehouse-owfix1-2026-12-04/export/owfix1-20261204-115639-0.warehouse.json) support these counts; a green Pod or abbreviated log alone does not. Historical offsets are not future-run inputs. No independent post-exit remount/reread of the PVC was performed.

Slide 16 separates Registry Keycloak/OIDC, Kafka TLS/SCRAM plus topic/group ACLs, and Argo's own SSO/RBAC. Platform controls approved trust/credential delivery; applications protect references; Operations coordinates failures. Existing Secret names establish neither validity nor permission to read/replace them. No automatic token refresh or production rotation is implemented.

## Slides 17–21 Observation incidents and closure

Slide 17 preserves the historical namespace CPU screenshot as infrastructure visibility, not a custom recording rule or capacity proof. The source defines six broker recorded series: scrape problem, missing metric families, under-minimum ISR, under-replication, offline partitions and active-controller count. Full quorum progress is not established by controller count.

There are no component recording rules for storage/latency, CPU/memory, Registry/PostgreSQL health, certificate expiry, client lag/oldest age or business-processing outcomes. Principal quota metrics have raw exporter mappings rather than recording rules. Refer to the [operations coverage table](../../operations.md#recording-rule-coverage) for exact names and required other observations. External notification routing is not configured; query/access and thresholds remain open.

Slide 18's flow is **report → investigate → reconcile → authorize**. Operations coordinates; Platform supplies configuration/access/infrastructure findings; application owners reconcile journal/ACKs/receipts/commits. Preserve partial outcomes before separately authorized retry/replay. Retain the existing evidence PVC plus workspace exports/hashes under the minimum seven-day hold; expiry permits no deletion. Do not reset offsets, overwrite receipts, replace credentials or restart old collectors as an implicit repair.

Slide 19 retains bounded producer `acks=all`, idempotence disabled, zero native retries and one send/event; single consumer/manual partition 0, exclusive Empty/caught-up group and durable receipt before commit. Ongoing buffering/retry/scaling design is deferred. Six-hour retention must cover unread age, outage and catch-up; with one ISR, RF2/minISR2 can make `acks=all` writes unavailable. Preserve no-loss and recovery objectives without generalizing one scoped follower restart to every failure.

Slide 20 describes the reviewed manual connection handoff, not a portal. Slide 21 closes with **“Reviewed for the bounded demonstration; deferred items remain open.”** Contacts/custody/access/support, ongoing capacity, real database and automated recovery remain open. No production SLA, new run or environment action follows from review.

## Sources and presentation scope

Revised deck: `kaas` commit `d5da7d3`. Historical demo evidence publication: `858eeeb65d6b5ccb0274b5c7034cfd70b1cd862c`, run `owfix1-20261204-115639`; [run report](../../demos/orders-warehouse-owfix1-2026-12-04/README.md). Both Jobs were recorded suspended: `kaas-orders-warehouse-a-e907775` and `kaas-orders-warehouse-a-owfix1`. These guides use saved material; they perform no live check, test, token refresh, deployment or rerun, and change neither the environment nor `kaas-demo`. Git publication is documentation work, not execution authority.
