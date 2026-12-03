# Orders → Warehouse: application integration design

**Illustrative only. No runnable application or Job is included.** The supplied Avro file is a proposed example contract, not a registered schema or a tested serializer integration.

1. Orders and Warehouse/domain owners agree `OrderCreated` semantics, compatibility policy and event IDs.
2. An authorized Registry writer publishes the agreed schema/version; both applications receive its reference and Registry access.
3. After the reviewed tenant catalog is provisioned, Orders receives the producer connection package; Warehouse receives its own consumer identity/group.
4. Orders resolves the schema, serializes and publishes to `orders-created` using TLS/SCRAM and handles ACK/ambiguous outcomes safely.
5. Warehouse resolves the matching writer schema, deserializes, records business processing durably, then commits offsets; stable event IDs make replay safe.
6. Operations observes health/quota/lag; application owners own business processing and incompatible schema-change avoidance.

```mermaid
sequenceDiagram
  participant O as Orders
  participant R as Registry
  participant K as Kafka
  participant W as Warehouse
  O->>R: Resolve agreed schema/version (Registry authorization)
  O->>K: Publish serialized event (Kafka producer identity)
  K-->>O: ACK or explicit/ambiguous failure
  W->>K: Fetch using assigned group/consumer identity
  W->>R: Resolve schema for deserialization
  Note over W: Validate and process durably; deduplicate replay
  W->>K: Commit processed offset
```

Next application work is to select client libraries, compatible Registry wire format/schema references and secure credential delivery. Implementing or running clients requires separate scope; this preparation adds no dependencies, build pipeline or workload.
