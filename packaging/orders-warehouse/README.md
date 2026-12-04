> **Single demo outcome:** [attempt and reconciliation](../../docs/demos/orders-warehouse-2026-12-04/README.md) stopped at consumer_init before publishing. Job suspended, no retry; source templates remain disabled.

> **Demo approval package:** [network/storage/offset readiness and exact disabled tenant-A deployment](approval/README.md). Group snapshot Empty/6029=end; narrow route rule prepared. No runtime deployed or tests run.

> **Schema update:** [OrderCreated v1 is published; just-in-time token/CA delivery is prepared](SCHEMA-DELIVERY.md). Runtime deployment/execution remain disabled. No tests or Kafka topic data.

> **December 4 build update:** the image from package `b1ab916` is built, published and content-verified. Both tenant manifests now pin its digest and remain disabled. See [build result](IMAGE-BUILD.md) and [current image record](image-result.json). Original preparation statements below retain their historical scope; no application test/deployment occurred.

# Orders → Warehouse image and disabled runtime package

**Runtime preparation remains disabled. Image build/publication completed separately; no deployment, test, Registry schema request or Kafka topic data.** Application source is published in `kaas` at `e90777502e715bf99bad1404089c9ef9a9da9a0e`, under `examples/orders-warehouse`. This package is published under `packaging/orders-warehouse`, outside active GitOps roots. It changes no current service pin or setting.

## Prepared assets

| Asset | Purpose / state |
|---|---|
| `Dockerfile`, `source-lock.json` | Reuse the retained, pinned Kafka RHEL9 base image and the previously compiled Linux/amd64 application binary; source and binary hashes pinned. No application execution in Dockerfile. |
| `context.local/` (not published) | Original local binary + Dockerfile + source lock stay in the shared workspace. Reassemble with `prepare_context.py` when a matching approved binary is available. No binary is committed. |
| `prepare_context.py` | Recreates a context from an existing local Git commit and matching binary; hashes/ELF header checked; refuses overwrite; no network/build/application calls. |
| `build.disabled.yaml` | Proposed binary-input ImageStream/BuildConfig. No triggers. Not applied or started. BuildConfig has no Kubernetes suspend field: the hold is no registration/start, not an enforced API switch. |
| `tenant-a.disabled.yaml` | Arming ConfigMap false, runtime ConfigMap false/unfilled, suspended Job with verified image digest. Default candidate. |
| `tenant-b.disabled.yaml` | Independent alternative using B's own topic/group/credentials. Not cross-tenant access; never run concurrently with A on this receipt claim. |
| `registry-egress.disabled.yaml.template` | Narrow route TCP443 policy template; CIDR deliberately unresolved. Not valid for deployment until the effective route/CNI path is reviewed. |
| `delivery-contract.disabled.json` | Exact credential/CA references, unresolved inputs, storage safety, proposed resource budget and disabled status. No Secret values or Secret creation manifests. |
| `preparation-record.json`, `sha256.json` | File assembly/static inspection evidence and fingerprints. No runtime PASS. |

The Job has independent holds: `suspend:true`, init arming=false, runtime execution=false and absent authority/baseline, missing `-execute`, and a digest-pinned image without an execution argument. Do not interpret annotations as admission controls. Future activation must explicitly resolve all holds in a separate reviewed package. No apply/start/execute command was run or is embedded in automation.

## Image build, when separately authorized

The previously compiled binary's SHA-256 is pinned in `source-lock.json`; its source commit/file checksums are also recorded. `go.mod`/`go.sum` remain in the source repository. This binary-input packaging requires no dependency downloads inside the OpenShift build. Binary compilation provenance is the published preparation record, not a claim of a hermetic reproducible build.

The Dockerfile copies only the binary and nonsecret source lock into the previously used base image `registry.redhat.io/amq-streams/kafka-42-rhel9@sha256:ce7dc91b664600c6f06e1df3d6b56a4684bb779865d9c28b4df648addd89189d`, verifies the binary hash, and defaults to no `-execute` argument. Its root build step only sets permissions and checks the hash; runtime defaults to nonroot and is overridden by the sandbox namespace UID when admitted.

The BuildConfig requests 100m CPU/128Mi RAM, limits 500m/512Mi, timeout600s, no automatic triggers, binary input only. A future owner starts one build manually using the sealed context. No source webhook or runtime Job activation is part of that build. Air-gapped use requires the same base digest available through an approved local mirror; any path adaptation must preserve verified digest/source accounting.

After an authorized build: retain Build/output identity and logs; verify output digest, extracted binary/source-lock hashes, architecture and required loader/libraries/certificate trust; then pin **both** Job image references (init + main) to the verified digest. No application execution or producer/consumer test is required merely to inspect image contents. Local `readelf` shows this binary needs glibc symbols up to GLIBC_2.34 and libm/libresolv/libc/loader; presence and required GLIBC-version availability in the built image were inspected; actual dynamic-loader execution remains untested. Current build/digest verification is recorded in IMAGE-BUILD.md; no functional result is claimed.

## Runtime design

One Job runs the four-event same-tenant journey using the existing internal Kafka endpoint, tenant events topic, literal group and separate producer/consumer SCRAM identities. Both application roles independently resolve the proposed exact Apicurio schema with separate API bearer-token files. The configured Registry URL remains its HTTPS Route; no switch to plaintext backend is made.

Reuses namespace `kaas-demo`, ServiceAccount `kaas-r2-harness`, Kafka CA ConfigMap `kaas-r2-cluster-ca`, selected tenant's password Secrets and PVC `kaas-r2-native-evidence`. These are **saved references, not freshly checked resources**. No API token is mounted. No new namespace, RBAC, Kafka/Keycloak/Argo resource, topic, user, PVC, Service, evidence Deployment or credentials are created by preparation.

The trusted client labels reuse the existing R2 client NetworkPolicy for DNS and Kafka9093. That existing policy also permits the legacy evidence endpoint8443; this application does not use it. Policies are additive; the proposed route-only policy does not remove existing grants or override any other policy. Effective selection and exact route traffic handling must be refreshed before deployment. The Registry ingress's same-namespace client selector is not cross-namespace authorization; the HTTPS Route relies on its admitted ingress/router path. Do not add namespace labels or broad 0.0.0.0/0 access to bypass an unresolved route path.

The Job requests100m CPU/256Mi RAM, limits500m/512Mi. Its single sequential init container requests10m/32Mi, limits100m/64Mi. Deadline295s includes init and shutdown; application cooperative deadline240s/hardexit285s can be cut earlier by Job deadline. Backoff0, restartNever, termination grace0. Traffic ceiling unchanged: four values, <=4096B each, <=16384B total per selected tenant, plus keys/protocol/TLS/replication overhead. No rate/ACL/retention change.

The candidate uses recorded namespace UID/GID1000770000; these must be refreshed for admission. **No fsGroup is set**, to avoid recursive ownership changes on the retained evidence claim. Secret keys are mode0444 inside read-only mounts in this trusted one-container runtime; only selected keys are projected. This is pod-level access, not isolation from other processes sharing that pod. A future stronger file-mode contract needs reviewed volume group handling without changing protected archives.

## Receipt storage without resurrecting collectors

The init container first requires enabled arming; while shipped false it exits before any mkdir. In an approved execution it checks/creates only `/evidence/orders-warehouse` on the existing claim. It never chowns/chmods/deletes existing content. Main container sees only that subdirectory through `subPath`, not the protected archive root. It creates a fresh run directory and refuses overwrite. The init container necessarily mounts the claim root to create the new directory; its narrow command is not a storage authorization boundary. The future owner must approve this mount/write and verify existing root permissions allow it without repair.

Predeployment storage gates: verify claim UID/Bound PV, existing directory absent or trusted nonsymlink and correct ownership, >=1MiB free, current UID/GID root access without metadata repair, both legacy evidence Deployments still0, no other claim writer, RWO topology/detach constraints and no parallel A/B Job. No forced co-location with a stopped evidence Pod; scheduler must respect the existing PV topology. If permissions fail, stop; do not recursively chown or restart the old sink. All existing PVCs/PVs/archives remain preserved.

The new application directory is a future write to existing evidence storage, not a copy of the immutable cleanup archive. Seven-day minimum custody and a workspace export/hash copy apply to new journals/receipts. Export mechanics/access must be settled before execution; no transient exporter Pod is silently installed here.

## What remains before deployment

1. **Build and verify the application image**, then pin both image references. COMPLETED for the pinned image; see IMAGE-BUILD.md.
2. **OrderCreated v1 publication and readback — COMPLETED.** Exact content and artifact rules matched; see [schema result](SCHEMA-DELIVERY.md).
3. **Deliver two Registry API tokens and Route CA bundle** through an approved mechanism. The existing PKCE flow and public CA bundle are prepared in delivery/. Tokens remain unpersisted; observed lifetime300s, minimum remaining240s at just-in-time delivery. This reuses existing reader login without introducing a machine grant. Avoid delivering so early they expire while the Job stays suspended. No password grant, new account or auth weakening is proposed.
4. **Refresh environment readiness:** current health/Argo checkout warning, source/ownership, credential/CA delivery, exact group Empty + committed=end offsets/exclusivity, namespace UID/GID, PVC permissions/free space and runtime admission. Current package makes no fresh health claim.
5. **Resolve the exact permitted HTTPS Route egress path** and CA trust; finish the deliberately unresolved narrow policy if the installed effective rules require it. Do not broaden permissions as an implicit workaround.
6. **Approve the bounded runtime/deployment window and persistent subdirectory/export access**; fill a separate private execution config/run ID/authority/offset baseline within2minutes of application start. Review effective diff and budget, then explicitly authorize any deployment/run. Do not simply apply every file in this directory.

These are deployment prerequisites, not a new qualification campaign. Existing unchanged service evidence is reused. Behavior of this new application, mounted credentials and group operations remains untested; compilation and manifest parsing do not prove it works.

The original preparation ran no tests, live checks, build, deployment, topic traffic, commit or push. `preparation-record.json` preserves that historical scope and its zero publication counters; references to shared-workspace paths remain provenance, not repository-local files. Publishing this package changes source/documentation only. Deployment remains disabled; no cluster or Kafka operation accompanies publication. `kaas-demo` is unchanged.

## Reassembling the local context later

After obtaining the matching approved local binary, run the file-only helper with `--repo <kaas-checkout> --binary <matching-binary> --output <new-context-directory>`. It reads the pinned Git commit locally and refuses to overwrite an existing directory. It does not compile, start a build, deploy or execute the application. Keep contexts, binary archives, tokens and private execution configurations out of Git. Source, binary hash, base digest and target architecture are pinned; the immutable build-input lock retains its original null digest as historical provenance; the current published digest is in image-result.json and both disabled manifests.
