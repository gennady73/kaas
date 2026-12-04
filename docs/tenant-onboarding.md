# User guide: request and use a stream

**For application developers and tenant owners.** This guide explains the developer journey. The example names below are illustrative; no tenant or application is deployed by this document.

## 1. Request your stream

Orders wants to publish `OrderCreated` events. Warehouse wants to process them independently. Submit a pull request using `tenants/template/request.yaml.template`. It records topic, ownership/contact, retention, maximum value size, expected volume/activity and schema reference. Unknown timing can remain explicitly unknown during exploratory planning; daily volume is not a peak-rate estimate.

The request is reviewed by the platform owner for operational fit. It is not a Kubernetes CRD or an automatically processed portal request. The reviewed implementation uses `KafkaTopic`/`KafkaUser` YAML from the existing `topic.yaml.template` and `user.yaml.template` patterns, placed in your environment's tenant catalog. Only authorized personnel approve and sync Kafka configuration through Argo.

The deployed tenant examples are `environments/sandbox/tenants/a/` and `b/`, with their existing `kaas-sbx-*` topics and producer/consumer identities. `orders-created`, `orders-producer` and `warehouse-consumer` below are illustrative names for a future application, not newly deployed resources. Production names/access/quotas must be agreed; do not reuse example credentials or identities between teams.

## 2. Agree what the event means

Orders' producer owner and Warehouse's consumer owner agree fields, meanings, identifiers and compatible evolution with the accountable application/domain owner. Architecture/data governance joins standards review; operations reviews service limits and access rather than inventing business fields.

The illustrative Avro definition is `examples/orders-warehouse/order-created-v1.avsc`. Agree the real schema, Registry group/artifact/version and compatibility rule, then publish it through an authorized Registry writer. Schema versioning lets producers and consumers evolve without silently breaking each other. A Registry login and an existing schema are separate from Kafka access.

Keycloak/OIDC supplies Registry roles. Kafka permissions come from the separately provisioned SCRAM user and Kafka ACLs. Having a Registry writer role does not permit Kafka publication.

## 3. Receive your connection package

After approved provisioning, the platform owner delivers an environment-specific connection document/configuration plus secure credential references:

| Item | What you receive |
|---|---|
| Kafka endpoint | Bootstrap DNS name/port reachable from your application network |
| Transport and trust | `SASL_SSL`, SCRAM-SHA-512, approved public CA and hostname-verification requirements |
| Identity | Your application username and the approved way to retrieve/mount its password; never a password in Git |
| Stream | Exact topic name and permitted producer/consumer operations |
| Consumer group | Assigned group, e.g. `warehouse-orders`; group ACLs must match |
| Schema | Registry API URL, group/artifact/version, format/compatibility policy and independent Registry access method |
| Limits and support | Retention, maximum value/batch/request sizes, rates/quotas, retry/timeout guidance and support owner |

This package is a reviewed handoff, not an automatically generated download in the current implementation. The operator-generated SCRAM Secret initially lives in the Kafka namespace; an approved owner must deliver the credential to your namespace or external credential system. You do not need Kafka/OpenShift administrator access.

A client properties file may look like this; syntax for credentials/CA differs by client library:

```properties
bootstrap.servers=<platform-supplied-bootstrap-host>:9093
security.protocol=SASL_SSL
sasl.mechanism=SCRAM-SHA-512
ssl.endpoint.identification.algorithm=https
acks=all
enable.idempotence=true
```

Set CA/truststore and username/password using your library's supported secret-backed configuration. Never disable certificate verification or commit credentials. Internal service DNS only works where reachable; outside-cluster access needs a separately configured listener, advertised broker addresses, DNS/routing/firewall and trust contract. It is in service scope but not supplied by this internal-only example.

## 4. Publish Orders events

Integrate a Registry-aware Avro serializer and use the agreed artifact/version/wire format. Publish to the assigned topic and handle ACKs and ambiguous failures correctly. Retain stable business event IDs and make retries safe. Git, Argo and Registry do not carry the event data; the application sends it directly to Kafka.

The selected sandbox-derived envelope is up to 2MiB original values, with a 3MiB protocol ceiling and separately configured client/fetch limits. Serialization, keys/headers and compression affect the actual batch size. Request a different envelope before sending larger values. The target's 10M scenario is not qualified by this example; no claim-check service is included.

## 5. Consume and process in Warehouse

Use the assigned consumer identity/group and matching deserializer/schema references. Process durably before advancing committed offsets. Make downstream effects idempotent so replay after failure is safe; do not describe offset commits alone as exactly-once business processing.

Monitor lag and errors. Six-hour retention means unread events can expire. Budget existing lag, outage and catch-up together; ask operations for help before the remaining retention margin is exhausted.

## 6. Change or get support

For topic/access/quota/retention changes, submit a reviewed Git change. For schema changes, agree compatibility with affected producers/consumers and publish an authorized version. For incidents, provide application ID, topic/group, time range, sanitized error and lag/ACK/offset context to the named platform responder. Never send passwords or bearer tokens.

The [operating contract](operating-contract.md) defines the responsibilities. The [Orders/Warehouse candidate](../examples/orders-warehouse/README.md) provides schema-aware application source with disabled configurations. It is not deployed or behaviorally tested and is not a self-service portal.
