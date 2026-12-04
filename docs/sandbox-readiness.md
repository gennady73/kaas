# Ready for sandbox use and bounded test cases

**Yes: the scoped sandbox service is deployed and suitable for development integration and controlled test cases.** The last saved Phase 3C closeout, December 4 at 08:08:46 UTC, recorded Kafka Ready and ten required Argo Applications Synced/Healthy with unchanged specs/source pins. This page is based on saved evidence, not a new live check. Cleanup did not reinstall or change the service.

Kafka tenant A/B resources, TLS/SCRAM/ACL configuration, Registry/Keycloak integration, GitOps and monitoring remain available as the existing service. Prior bounded client, security, schema, payload, quota and scoped recovery evidence is retained with its original limits. Start with the [tenant user guide](tenant-onboarding.md) and [operating contract](operating-contract.md).

## Before the next test

1. Choose one concrete case, tenant/topic/schema/group, duration and record/byte budget. Refresh ordinary health, client credentials/CA/connectivity, quotas and topic/group state immediately before execution. Do not change budgets, accounts or topic settings implicitly.
2. Use a fresh reviewed client/test package and run identity. Old test Jobs and Build Pods were intentionally retired; do not recreate or unsuspend archived runs or rebuild images to reproduce old evidence. Retained image identities and source can support a newly approved run.
3. Decide how delivery will be reconciled and evidence retained. Both old evidence Deployments are zero, so their APIs are unavailable. The earlier audited harness needs a separately approved evidence-sink restoration/setup, or a reviewed alternative evidence destination, before it can run. Basic application-client testing can use its own agreed accounting; Kafka/Registry service readiness does not depend on starting old collectors.
4. Obtain the specific execution approval and run only the bounded case. No test is authorized or started by this readiness page or its publication. Do not assume credentials are current merely because older qualification passed.

## Limits carried forward

This is scoped sandbox readiness, **not full SRS or production acceptance**, production 2 TB/20 TB capacity, inherited target-storage survival, broad recovery assurance, dedicated mode or external-client qualification. The scoped handover A1–A7 remains the acceptance boundary. No new qualification verdict is created by cleanup.

The Orders-to-Warehouse schema-aware application is still illustrative; an actual joined business application needs its client/serializer/deserializer integration. Keycloak/Registry login and schema permissions do not by themselves implement business processing or Kafka OAuth. Tenant permissions, schema ownership, ACK/replay/commit responsibilities and six-hour retention still follow the operating contract.

The smallest practical next step is to choose one tenant integration or producer/consumer acceptance case, prepare its bounded execution/accounting plan, then run it when explicitly approved. No more cleanup or repeated old qualification is a prerequisite. C0 remains coordination-only; no tests, cluster actions or notifications are dispatched here.
