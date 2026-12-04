# Orders → Warehouse: schema-aware example

**Order-ID source update:** current source generates `orderId` as `DEMO-<tenant>-<runId>-<sequence>` (for example, `DEMO-a-demo-20261204-01-0`). Use unique run IDs so separate runs represent new orders. Event-ID generation is unchanged. The recorded successful image and its receipts used tenant/sequence-only order IDs; those historical results and image pins remain unchanged. The updated source compiled offline with Go 1.27.3 (`GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off go build -mod=readonly`); the binary was not executed and no image was built. A future image requires a reviewed source lock/build and separate execution authorization; existing templates stay disabled. Historical preparation/checksum/build records describe their original snapshots, not this new source.

**The bounded sandbox demo passed:** four schema-aware events, 1212 value bytes, 10 seconds, final lag0. [Results, receipts and screenshots](../../docs/demos/orders-warehouse-owfix1-2026-12-04/README.md). Both live Jobs are suspended and source templates stay disabled; no additional run is enabled. This example reuses the existing KaaS service and installs no Kafka, Registry, Keycloak, operator, topic or user.

The example represents **Orders and Warehouse as two logical application roles inside one bounded executable**, using separate Kafka credentials and separate Registry-token files. It is an inspectable integration demonstration, not two production microservices or a user portal. The Warehouse business effect is a durable JSON receipt, not an actual inventory system.

```mermaid
sequenceDiagram
  participant Owner as Application/domain owners
  participant R as Apicurio Registry
  participant O as Orders role
  participant K as Existing tenant Kafka topic
  participant W as Warehouse role
  participant D as Persistent Warehouse receipts
  Owner->>R: Agree and publish OrderCreated v1 (future approved action)
  Note over O,W: Keycloak-issued Registry tokens; separate Kafka SCRAM identities
  O->>R: HTTPS GET exact version; verify schema hash
  W->>R: Independent HTTPS GET; verify same hash
  O->>O: Serialize OrderCreated as Avro
  O->>K: TLS/SCRAM publish; stable event ID; acks=all
  K-->>O: Delivery ACK with partition/offset
  W->>K: Read assigned partition and exact expected offset
  W->>W: Validate reference; deserialize and verify event
  W->>D: Store receipt and fsync before offset commit
  W->>K: Commit next offset explicitly
  Note over O,D: Record stages, bytes, hashes and offsets locally for reconciliation
```

## What the developer gets

| Asset | Purpose |
|---|---|
| `main.go`, `go.mod`, `go.sum` | Publisher, Registry-aware codec, consumer, bounded coordinator and durable local receipt implementation. Kafka Go SDK 2.14.0 and hamba/avro 2.31.0 reuse the local dependency baseline. |
| `order-created-v1.avsc` | Unchanged proposed schema from the clean `kaas` example: eventId, orderId, occurredAt. No customer/payment data. |
| `registry-publication.disabled.json` | Exact proposed v3 API bodies for group/artifact and artifact-only FULL validity/BACKWARD compatibility. A request document, not an executable publisher. Nothing was registered. |
| `sandbox-a.disabled.json` | Default journey on tenant A's existing events topic, producer, consumer and literal group. |
| `sandbox-b.disabled.json` | Alternative isolated journey on B's own resources. It does not read A's topic. Run separately only if later approved. |
| `RUNBOOK.md` | Required handoff inputs, future activation order, stop/reconcile rules and screenshot points. |
| `preparation-record.json` | Source provenance, offline compilation and limits; no behavioral or live acceptance claim. |

There are no deployable Kubernetes manifests, active GitOps roots, container builds or automatically installed Jobs here. The retired validation Jobs remain absent. This directory replaces the earlier design-only example with disabled application source. No deployed service configuration is changed.

## Schema and wire agreement

The proposed Registry reference is group `orders-warehouse-sandbox`, artifact `order-created`, version `1`. Version 1 is now [published for this sandbox demonstration](../../packaging/orders-warehouse/SCHEMA-DELIVERY.md) under the owner’s instruction; production domain-contract acceptance remains separate. An authorized writer must review collisions, publish it and the two artifact rules, then verify a reader can retrieve it. Never overwrite the existing qualification artifacts or change global rules.

Orders and Warehouse each retrieve the schema once at startup, verify the canonical JSON SHA-256 in their connection package, then use the retrieved schema for Avro binary serialization/deserialization. Canonicalization here means Go JSON decode/re-encode (sorted object keys); it is an application content pin, **not Avro parsing canonical form or a cryptographic Registry signature**. No `latest` version lookup or schema auto-registration occurs in the event path. Version evolution requires a reviewed configuration change; this candidate does not demonstrate a v2 rollout.

Kafka values use the explicit **`kaas-avro-envelope-v1` application format**:

```json
{"format":"kaas-avro-envelope-v1","schema":{"group":"orders-warehouse-sandbox","artifact":"order-created","version":"1","canonical_schema_sha256":"<agreed-hash>"},"payload":"<base64 Avro binary>"}
```

The full JSON envelope is the Kafka value. Schema identifiers travel with the event; Warehouse accepts only the configured reference and hash. Base64/JSON overhead counts against the wire budget. This is a deliberately explicit teaching format, **not the native Apicurio or Confluent SerDes framing**; a Java or other client must implement this same envelope or use a separately agreed standard serializer implementation. Compatibility rules govern Registry version publication, not arbitrary Kafka writes. Schema validation is performed by application code.

## Operating contract for this example

- **Owners:** Orders and Warehouse owners agree field meaning, timestamp convention (RFC3339 UTC), stable IDs and compatibility. A domain/architecture steward participates where organizational policy requires. Operations runs the service and supplies access, not business event semantics.
- **Access:** Keycloak-backed Registry read permissions and Kafka TLS/SCRAM permissions remain independent. Token files contain a short-lived Registry API-audience token obtained through an approved flow; the executable does not scrape a browser, use a password grant, assume a service-account grant exists, or retrieve cluster Secrets. Orders/Warehouse need only Registry reads after publication. `c5-writer` and `c5-reader` are the existing sandbox role references, not new users. Token expiry fails closed; there is no token refresh loop.
- **Tenant boundary:** Warehouse belongs to the same tenant as Orders for this demonstration. Existing ACLs do not permit B's consumer to read A's stream. A later cross-tenant business flow needs a separately reviewed access contract.
- **Offsets:** The existing events group must be empty/inactive, exclusively reserved and caught up. Fresh expected end/committed offsets are required. The code rechecks the group's Empty state, one-partition metadata, committed offset and end before sending. It uses manual assignment to partition 0 and does not join a subscription group. Operator exclusivity is still required: these checks are not a distributed lock. No offset reset, seek past backlog, auto-commit or topic creation.
- **Delivery:** Four events, exactly one application send each, native producer retries disabled, acks=all. No automatic retry after timeout/ambiguous ACK. An error may occur after Kafka accepted a record; reconcile the evidence and offsets before any retry. Unrelated/malformed/out-of-order data stops processing without committing that record.
- **Warehouse effect:** Each verified event is saved under its stable ID using exclusive file creation, fsync and directory sync, followed by explicit offset commit. A crash between receipt and commit requires owner reconciliation. **Automated crash replay/resume and exactly-once inventory processing are not implemented.** Do not rerun under a new ID to conceal unresolved records. Production needs a transactional/deduplicating business store or equivalent design.
- **Retention/support:** Existing six-hour retention, RF2/minISR2 and quotas remain unchanged. No capacity, fault recovery, retention or production qualification follows from compilation or a later demonstration. Platform supports service incidents; application owners own processing and replay decisions.

## Proposed bounded envelope (not authorized)

Per selected tenant: four records; each full Kafka value <=4,096 bytes; total full Kafka values <=16,384 bytes, plus short event-ID keys and Kafka/TLS/replication overhead. These are **not wire-network-byte caps**. The payload is intentionally tiny; this is not the separate up-to-2 MiB raw smoke test. If both tenant alternatives are later approved, total value ceiling is 32,768 bytes over two separate runs, not one automatic doubled run.

The process has a 240-second cooperative deadline and 285-second hard exit, below 300 seconds including native client close. Registry requests timeout at 10 seconds with no redirects/retries; Kafka delivery waits <=12 seconds and each consume wait <=10 seconds. The hard exit can interrupt writes and requires reconciliation; it is containment, not a guarantee of clean shutdown. Setup, publication, evidence export and human screenshots are outside that client execution cap. There is no steady load, periodic scheduler, fault injection, deletion or external notification.

Artifacts per run: `journey.jsonl` (schema resolution, intent, ACK, receipt, commit and final reconciliation) plus four `<eventId>.warehouse.json` files. Paths must be on an approved persistent filesystem, isolated from archived evidence. A new run directory is required; no overwrite, cleanup or old-sink restart happens automatically. Export files and hashes to the shared workspace before release; preserve at least seven days per the sandbox custody contract. A final `journey_reconciled` is provisional until process exit, exports and operator reconciliation are checked; no qualification PASS is emitted.

## Validation performed

The OW-LIVE-01 correction passed three focused offline buffer/redaction/journal checks and compilation. The corrected image then passed the single bounded schema-aware sandbox demo: four events acknowledged, Avro-decoded, stored durably and committed, offsets6029→6033 and lag0. See the linked result for exact source/image hashes, limitations and evidence. The initial failed attempt remains preserved separately. No production capacity, broader recovery or exactly-once business-database claim follows.
