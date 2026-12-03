# One streaming service

```mermaid
flowchart TB
  Team[Application team] -->|YAML request / pull request| Git[Reviewed Git configuration]
  Owner[Authorized platform owner] -->|approve / manual sync| Argo[Argo CD]
  Git -->|pinned commit| Argo
  Argo --> Streams[Streams operator]
  Streams -->|topics / users / ACLs / quotas| Kafka[Kafka / KRaft / persistent storage]
  Orders[Producer] -->|TLS / SCRAM| Kafka
  Kafka -->|consumer group / offsets| Warehouse[Consumer]
  Orders -. schema reference / serialization .-> Registry[Apicurio Registry]
  Warehouse -. schema reference / deserialization .-> Registry
  Registry --> DB[PostgreSQL / persistent storage]
  IdP[Existing Keycloak / OIDC provider] -->|login / Registry roles| Registry
  Kafka -->|broker metrics| Monitor[Existing OpenShift monitoring]
  Monitor --> Ops[Platform owner / runbooks]
```

The infrastructure layer owns Kafka/KRaft, persistent storage, listeners and failure-domain placement. The solution layer owns reviewed tenant provisioning, schema governance, GitOps and operations. Cruise Control is configured as a Kafka operational component; no automatic rebalance request is created here.

Git carries configuration, and Argo applies reviewed revisions. Events go directly between clients and Kafka. Registry holds event definitions and versions; schema-aware application code resolves and applies them. Registry does not inspect arbitrary Kafka payloads automatically.

Keycloak supplies Registry identities and roles (`sr-admin`, `sr-developer`, `sr-readonly`). The inherited authorization model also enables ownership/group checks; a role alone is not a promise of access to every artifact. Kafka uses separate SCRAM identities and ACLs. Registry roles do not grant Kafka read/write access. Argo human access uses the installed instance's approved identity/group-to-role mapping; tenant-scoped Argo delegation and Kafka OAuth are not installed by these assets.

## Service boundaries

The actual existing service objects retain their names/namespaces/images/URLs in `environments/sandbox/`. No generic renaming or speculative base transformations are required to reuse them. The existing listener admits the named Kafka and application namespaces through namespace selectors; trusted owners control application workloads and credential delivery. NetworkPolicy plus Kafka ACLs is not full hostile Kubernetes tenant isolation.

Registry uses PostgreSQL with serving-certificate TLS and JDBC hostname/CA verification. Its public API/UI Routes use edge TLS in this source profile. Route-to-service traffic remains inside the cluster in plaintext; a policy requiring end-to-end HTTPS needs a reviewed reencrypt/backend-TLS adaptation. OIDC verification remains required. No realm recreation/import, default users or credential values are included.

The bundled database is a single-instance starting profile. Storage protection, database backup/restore, supported HA and broader recovery need an environment operating plan. Three dual-role Kafka pods and RF2 are a sandbox starting topology, not production sizing or a blanket no-loss guarantee.

See [installation](installation.md), [operating contract](operating-contract.md) and [developer guide](tenant-onboarding.md). Unchanged service behavior reuses its scoped recorded evidence; this copy adds no new qualification claim.
