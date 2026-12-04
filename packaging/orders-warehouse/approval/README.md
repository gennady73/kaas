# Orders → Warehouse: exact demo deployment proposal

**Prepared for approval only. Nothing in this package was deployed or run.** Tenant A is the smallest complete journey; tenant B stays out of this approval. Reuse the already built image, published schema, accepted service configuration and qualified client boundary. Leave kaas-demo unchanged.

## Ready and remaining

| Area | Result |
|---|---|
| Kafka/service | Fresh Kafka Ready; existing evidence reused; no requalification |
| Offset state | A events group Empty, members0; committed=end6029, lag0 on partition0 at the saved snapshot; refresh immediately before activation |
| Credentials/schema/image | Existing tenant identities; OrderCreatedv1 published; image digest already verified; reader token/CA delivery prepared |
| Network | Existing client policy covers DNS and Kafka9093. Narrow Registry TCP443 policy prepared for observed LB /32 addresses plus selected ingress router Pods; not applied or connectivity-tested |
| Storage | Original1Gi claim/PV still Bound, exact UID pinned, namespace UID/GID matches1000770000; evidence services remain0; no Jobs active |
| Filesystem | Reuses prior successful archive writes/free-space evidence. Current root permissions/free space are not claimed verified with a stopped volume. Approved init must verify writable mount and >=1MiB before mkdir; no chown/chmod/delete/fsGroup |
| Evidence export | Main Job command exports exactly its journal/four receipts as bounded base64 Pod-log frames. Existing PVC retains originals; offline extraction helper prepared. No collector/export Pod needed |

The Route is kaas-c5-registry-app, with HTTPS hostname unchanged. Saved DNS resolves18.189.240.145 and3.135.23.56. The policy allows only443 to these /32s or the existing ingress router selector; existing DNS/Kafka grants are reused additively. Router EndpointSlices show HTTPS443 on ready endpoints. This is configuration-based readiness, not proof of in-Pod transport. Resolve again just before approval execution: if addresses changed, stop and review the narrow updated destinations rather than permit broad egress. Actual startup schema GETs will fail closed before sending events if route/trust/token access fails.

## Exact approval scope

Prepared files are registry-egress.disabled.yaml and tenant-a.disabled.yaml. The latter has three objects: false arming map, false runtime map and suspended Job. The CA map/two token Secrets are prepared by ../delivery/prepare-delivery.py only when separately authorized. No Kafka/Keycloak/Argo changes, permission broadening, new topic/user/PVC, broker restart, old collector restart or automatic retry is proposed. No files are registered under active GitOps roots.

Resource/traffic envelope remains100mCPU/256Mi request,500m/512Mi limit; init10m/32Mi request sequentially; zero newPVCs; four synthetic records, <=16KiB total Kafka values; Job295s. No parallel tenant B run. Four records are proposed, not sent. The Job command wrapper and export extractor are new prepared orchestration, not behaviorally tested; application image/source pins are unchanged and need no rebuild for this manifest-only wrapper.

A later approval must explicitly state whether it covers disabled resource registration only or also the single bounded run. **This package grants neither.** For a run, that approval should include the named route policy, existing PVC new subdirectory/init-root mount, CA and just-in-time read-only token delivery, false→true arming/runtime gates and the single Job unsuspend. No extra service-validation phase is planned.

## Activation order after approval

1. Refresh only volatile facts: same claim UID/Bound, no competing writer, current Route destination set, existing group Empty and committed=end. Snapshot6029 is not a reusable execution baseline.
2. Apply only the approved narrow policy and prepare Job/map names; verify matching source/image/namespace. Do not apply a whole directory implicitly. Do not start the suspended Job under a registration-only approval.
3. Populate a fresh private runtime JSON with unique run_id, authority, execution_enabled=true, same run ID in the separate run-id key, current baseline and readiness timestamp less than2minutes old. Shipped values remain empty/false/null.
4. Once prerequisites are ready, mint/deliver reader tokens with >=240s remaining using the prepared helper; stop on name collisions or incomplete delivery, never overwrite/rotate/delete as an implicit repair. Its helper does not start the Job.
5. Only under run authority: arm=true, add -execute to the existing main-container args and unsuspend once. Immutable ConfigMaps must be populated before creation, or given new reviewed names; do not try to mutate an immutable false map in place. No second run/automatic retry on ambiguity.
6. Init checks permissions/free space and creates only orders-warehouse if needed. Main subPath exposes only that directory; protected archive content is not touched. The trusted init necessarily sees the PVC root; approval must cover this access. On failure, stop; no permission repair.
7. Capture bounded Pod logs after completion (limit524288bytes), exit/process/Pod/image identities and after-offset metadata. Export-log-evidence.py extracts fixed file names exclusively into a new local directory, preserving byte hashes; it does not itself issue a PASS. Reconcile intended IDs, ACKs, receipts and commits, final end=commit=baseline+4, missing/duplicate/uncertain zero. Preserve both copies >=7days.

The shell wrapper is not an authentication/control service. Application logic remains in the pinned binary; logs contain only the selected synthetic run's journal/receipts, not tokens/passwords. The overall Job deadline covers wrapper export too, so a hard timeout can leave missing log frames. Preserve partial evidence and reconcile; do not rerun or restart old collectors automatically.

## Current holds

Job suspended; armingfalse; runtimefalse; authority/run ID/offset baseline absent; -execute absent. Public CA/token assets are prepared but not delivered. Current filesystem write/readback and actual transport cannot be asserted without the later approved startup; no separate probe workload is proposed. Services, PVC/PVs and historical evidence remain preserved.

Readiness evidence: approval.disabled.json, offset-readiness.json, registry-route-network.json [control-plane-readiness.json](control-plane-readiness.json) and [preparation-result.json](preparation-result.json). Two read-only CLI metadata queries ran inside an existing broker; no new Pod, topic Fetch/produce, offset commit/reset or Kafka configuration change. No tests, deployment, Kafka topic data, commit or push occurred.
