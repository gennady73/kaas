# Presenter guide: Orders-to-Warehouse tenant journey

Current customer baseline: [reviewed worksheet](../../customer-journey/orders-warehouse-onboarding-worksheet.md) and [conversation example](../../customer-journey/conversation-example.md). **Reviewed for the bounded demonstration; deferred items remain open.** This walkthrough presents the recorded successful demo; it is optional supporting material, not the onboarding starting point. Current source uses run-specific order IDs but has not been image-built/run; screenshots, receipts and the existing PowerPoint retain the historical run. No deck rebuild or new runtime result is implied.

Lead with the tenant's need: **“Orders needs to tell Warehouse that an order was accepted. KaaS gives both teams a managed stream, a shared event definition and clear operating rules.”** Then show how those parts work together using the successful four-event sandbox demo.

Use [tenant-walkthrough.md](tenant-walkthrough.md) as the main reading document. This guide supplies a 10-minute speaking route and the actual screenshots. The [updated PowerPoint](kaas-tenant-walkthrough-revised.pptx) follows the same journey and includes the actual OrderCreated schema, completed Pod, four-record offset table and reconciliation log. The shared workspace also keeps the deck under `output/kaas-tenant-walkthrough-revised.pptx`; the earlier deck is archived separately.

## A 10-minute walkthrough

| Time | Explain | Show | Main point |
|---|---|---|---|
| 0–2 min | Orders and Warehouse need to exchange accepted-order events | Whole-system map in the walkthrough | Setup, identity, schema and event paths have different jobs |
| 2–4 min | The teams agree meaning, access, limits and support | Operating-contract tables and YAML excerpt | The tenant requests a service; the owner operates the platform |
| 4–6 min | Both applications use the same event definition | OrderCreated screenshot below | Registry is used by the application, not just an empty catalog |
| 6–8 min | Publish, decode, store a receipt, commit progress | Sequence diagram, completed Pod and log | Connect the platform pieces to one concrete outcome |
| 8–10 min | Four records reconciled and the bounded scope is clear | Results table below | Demonstrated application integration, with explicit production boundaries |

Use the recorded material only. Opening the documents does not require restarting Jobs, refreshing tokens or rerunning the demo.

## Explain the system before showing a screen

**Git:** “We put the desired topic, access and limits in reviewed YAML. Git keeps the agreement and change history, not event records or passwords.”

**Argo CD and operators:** “The authorized owner chooses a revision and manually applies it. Argo shows configuration status; operators manage the resources. This demo reused the existing tenant-A bundle.”

**Apicurio:** “The producer and consumer agree the event's fields and meaning. The Registry stores its definition, versions and rules. Both demo roles independently retrieved the exact same OrderCreated v1 definition.”

**Keycloak:** “It supplies the Registry identity and roles. Apicurio checks those permissions. Kafka uses separate TLS/SCRAM accounts and ACLs. Argo currently uses OpenShift SSO and owner RBAC. Tenant-specific Argo views are a separate proposed addition.”

**Kafka and Warehouse:** “Orders publishes the record. Warehouse reads it, verifies and decodes it, writes a durable receipt and then commits its progress. The Registry does not relay these events.”

Keep the whole-system map visible while answering questions so the audience can place each component in the same journey.

## Screen 1: the event agreement is real

![OrderCreated v1 in the Registry](../../demos/orders-warehouse-owfix1-2026-12-04/screens/01-order-created-schema.jpg)

Say: “This is the actual OrderCreated v1 definition used by the demo: eventId, orderId and occurredAt. Orders proposes and owns its meaning; Warehouse and other affected consumers agree the information they need. Architecture reviews applicable standards. Platform owns Registry operation/access/trust; Operations coordinates observation and incidents.”

Group/artifact/version: `orders-warehouse-sandbox/order-created/1`. Owner: `c5-writer`. Rules: validity FULL and compatibility BACKWARD. Runtime reads used two short-lived tokens for the same `c5-reader` identity; do not call these separate tenant identities.

Explain why versions matter: “An application written yesterday may read an event tomorrow. Teams need a controlled way to change fields without surprising each other.” Rules check configured structural compatibility, not business meaning. No OrderCreated v2 evolution was exercised here. Earlier ContinuityRecord screenshots remain historical illustrations, not proof of this OrderCreated path.

## Screen 2: the application completed

![Completed demo Pod](../../demos/orders-warehouse-owfix1-2026-12-04/screens/04-corrected-pod-completed.jpg)

Say: “The corrected application completed in ten seconds. Inside this one Pod, Orders and Warehouse are two logical roles with separate Kafka accounts. We reused the existing tenant-A stream; we did not install another Kafka cluster.”

This is a narrow original console capture; display it at its natural proportions beside the sequence diagram or results table. Do not stretch it across a full slide. A completed Pod is a useful status view; the next screen and reconciliation explain what completed.

## Screen 3: prove what happened

![Journey reconciliation in application logs](../../demos/orders-warehouse-owfix1-2026-12-04/screens/05-journey-reconciled-log.jpg)

Say: “Four events were acknowledged by Kafka, decoded by Warehouse, written as durable receipts and committed. We matched the event IDs, bytes and offsets. There were no missing, duplicate or unresolved records.”

| Measured result | Successful run |
|---|---|
| Events / full Kafka value bytes | 4 / 1,212 bytes; 303 bytes each |
| Approved traffic ceiling | 16 KiB of value bytes; excludes protocol/replication/API overhead |
| Job elapsed / configured ceiling | 10 seconds / 295 seconds, under five minutes |
| Record offsets | 6029, 6030, 6031, 6032 |
| Final next committed offset / end | 6033 / 6033; lag 0 |
| Group after completion | Empty; zero members |
| Outcomes | Four durable receipts; zero missing/duplicate/unresolved records |

The complete journal and receipts, not the abbreviated log viewport, support those counts. [Open the reconciliation](../../demos/orders-warehouse-owfix1-2026-12-04/reconciliation.json) when details are requested. One [receipt](../../demos/orders-warehouse-owfix1-2026-12-04/export/owfix1-20261204-115639-0.warehouse.json) connects `DEMO-a-0` to offset 6029 and its schema reference.

## Make the operating contract explicit

Ask: “What do both teams need to know before we call this stream usable?”

| Agreement | Explain to the tenant |
|---|---|
| Ownership | Producer owns event accuracy/schema changes; consumer owns processing; platform owner operates the service. Name contacts for all three. |
| Connection and access | Deliver endpoints, exact topic/group, schema/version and mounted credential/CA references. Registry access does not grant Kafka or Argo permissions. |
| Rates and sizes | Agree the supported envelope and client backpressure. Existing 64 KiB/s producer and 256 KiB/s consumer quota fields are broker/principal controls, not reserved tenant bandwidth. |
| Retention and replay | Six-hour retention limits replay. Existing lag, outage and catch-up must fit; retain required business archives separately. |
| Processing and commits | Broker ACK, consumer receipt, durable effect and offset commit are different checkpoints. Real applications need retry/idempotency/replay design. |
| Availability | RF2/minISR2/acks=all means writes cannot succeed with only one in-sync replica. Do not weaken durability casually to restore writes. |
| Changes | Review YAML and schema changes with the right owners, identify impact/window/rollback and use authorized manual Argo sync. |
| Support and evidence | Agree hours, responder/escalation and custody. Sandbox owner is primary with no backup; external notifications are disabled. Evidence minimum hold is seven days; no automatic deletion authority. |

Do not imply a production SLA from sandbox ownership. A tenant sees value because it receives the connection package and these operating rules together, rather than a broker endpoint alone.

## Answer the likely questions

**“Is Warehouse a separate deployed business application?”** It is a logical consumer role in this demo executable. Its business-like effect is a durable JSON receipt, not a production inventory database. Separate application deployments and business persistence are implementation work for the real application.

**“What wire format did it use?”** Avro binary inside the explicit `kaas-avro-envelope-v1` JSON/base64 envelope with schema reference/hash. It is not native Apicurio/Confluent SerDes framing. The JSON event shown in the walkthrough is decoded content.

**“Did we demonstrate onboarding too?”** The service configuration and owner-driven GitOps workflow exist, but this run reused already provisioned tenant-A resources. No new request-to-provision lifecycle or tenant portal was exercised.

**“Can tenant B consume tenant A's event?”** That is not this use case. Warehouse used tenant A's permitted consumer and literal group. Tenant B remains a separate access scope.

**“Is it production ready?”** The integrated four-event path passed and the scoped sandbox handover is accepted with limitations. This is not production capacity, 24-hour continuity, exactly-once database behavior or every recovery/storage scenario. A scoped follower-restart result must not be generalized to all failures.

**“Why was there an earlier failed Job?”** The first attempt stopped before producing data. A corrected consumer initialization passed this bounded retry. The earlier result is preserved for traceability; it is not the current outcome. Keep debugging history in the appendix unless asked.

## Close on the service outcome

“Orders sent an agreed event through an access-controlled stream. Warehouse used the same definition and proved its processing progress. GitOps, identity, Registry and Kafka support that one application journey. The service owner owns scope/agreement; Platform owns technical configuration/access/trust; Operations coordinates observation/incidents; application teams own event meaning and business behavior.”

## Evidence and document scope

Source: published `kaas` commit `858eeeb65d6b5ccb0274b5c7034cfd70b1cd862c`, run `owfix1-20261204-115639`. [Run report](../../demos/orders-warehouse-owfix1-2026-12-04/README.md), [reconciliation](../../demos/orders-warehouse-owfix1-2026-12-04/reconciliation.json), [journal](../../demos/orders-warehouse-owfix1-2026-12-04/export/journey.jsonl) and the unmodified screenshots linked above provide the recorded result. The exported files came from fsynced originals on the existing PVC; no independent post-exit remount/reread was performed.

Both demo Jobs were recorded suspended: `kaas-orders-warehouse-a-e907775` and `kaas-orders-warehouse-a-owfix1`. This guide update uses saved evidence only; it does not perform a new live check. This documentation revision changes no cluster resource, test, run or deployment; Git publication does not authorize any of those actions. The historical `kaas-demo` repository remains unchanged. The updated PowerPoint reflects this same bounded result; the previous deck is retained as an archive.
