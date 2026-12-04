# Phase 3B approval package — test-input ConfigMaps

**PREPARED FOR APPROVAL, NOT APPROVED. Execution/deletion disabled.** C8 preparation only; C0 remains coordination-only. No API mutations, tests, workload stop/start, deletion or notifications occurred. This describes the original preparation: both implementation repositories were unchanged then. The current publication adds documentation/sanitized indexes only; no cluster execution or fresh readiness check accompanies it. Raw payloads remain local.

## Smallest useful next cleanup

Consolidate **47 unused run-only ConfigMaps into two immutable archive ConfigMaps**, one in each original namespace, after verified archival. Preserve the exact original data and restoration metadata before removing any source. Proposed scope:

| Namespace | Existing run ConfigMaps to remove | New retained archive ConfigMaps | Net reduction |
|---|---:|---:|---:|
| kaas-demo | 46 | 1 | 45 |
| kaas-r3-negative-peer | 1 | 1 | 0 |
| Total | **47** | **2** | **45** |

The alternative is to keep the maps untouched; KaaS works either way. This is console/configuration cleanup, not a service prerequisite or performance improvement. Namespace-specific archives keep existing access boundaries. They are metadata/data objects, with **no new Pods, Jobs, CPU/RAM requests, PVCs, volume mounts or evidence-Deployment restart**. They do not execute the stored scripts. No automatic expiry/delete is proposed.

The existing Phase 1 archive does not contain every key of these ConfigMaps byte-for-byte as standalone content. That does not invalidate the old archive or prior results; it means deleting the live inputs without additional preservation would be premature. Newly prepared compressed archives preserve full original ConfigMap objects locally. Their sandbox copies **do not exist yet**. The proposed two archive creations and read-back are explicit approval scope and mandatory gates before all 47 removals. No evidence Pod is needed.

## Reviewed state and exclusions

Read-only December 4 observation is in `read-only-observation.json`: Kafka Ready, ten Applications Synced/Healthy, no Jobs/CronJobs in the two support namespaces, two evidence Deployments still zero. Seventy-three ConfigMaps reviewed: 47 eligible run inputs; **26 retained**, including namespace CAs, copied trust/certificate material, evidence current/rollback configuration, disabled generic arming controls and Build-Pod dependencies. We preserved rollback ReplicaSet references even where current evidence replicas are zero. No eligibility is inferred from a name prefix alone.

All Secrets, ServiceAccounts, Roles/RoleBindings, NetworkPolicies, Services, Deployments/ReplicaSets, build/image history and all PVCs/PVs stay outside removal scope. Credentials, trust, observer KafkaUser/ACLs, actual Keycloak realm, required KaaS service definitions and their generated dependencies, ten service/platform Applications and all exact source pins remain protected. Evidence Deployments stay zero with complete restoration dependencies and retained original evidence/journals/archives. Do not delete a network boundary, service account or credential merely because test Jobs are gone.

The previous Phase 3 execution verified ten Bound PVC/PV pairs and 221 preserved fingerprints; that sealed record is reused as dated evidence, not claimed as a new full storage-health refresh here. This review's support PVC inventory is read-only. Original archive SHA `7d70f8b4e4527edc383c49949f23b94c02a72a7f1e77838ee984f26064d47dba` / 15,236,120 bytes reverified locally; prior sandbox byte verification reused without remount. Existing minimum hold December 10, 18:07:54 Israel remains; new archive copies require at least seven days after their eventual successful sandbox creation/read-back, or any later existing hold. None of these dates authorizes automatic destruction.

## Evidence and proposed archive size

`candidate-allowlist.json` fixes each source namespace/name/UID/resourceVersion, data fingerprint, every data-key hash and its retired archived Job references, plus the two exact proposed archive identities/content hashes. `held-resources.json` lists every retained ConfigMap and reason. `support-inventory.json` records support-resource metadata. `ConfigMap-dependency-review.json` records references to retained workloads/controllers and literal references in other ConfigMaps.

The local `private-restore/` directory holds exact objects, compressed namespace archives and **disabled** archive ConfigMap previews, outside every GitOps root. These payloads are retained locally, not proposed for publication by default; sanitized indexes and hashes suffice for Git. No Secret values were read or exported. A literal-token/private-key scan found no matching payloads; that scan is not a complete secret or security audit. If any confidential material is found on later review, hold that map; never put it in a ConfigMap archive or silently change namespace/access.

- `kaas-demo/kaas-test-support-archive-20261204-163128d1`: 46 original maps; 101330 compressed bytes; 135662 serialized manifest bytes; SHA256 `163128d12f7f2a8557c2139739535f8121bd41f7629807193adc9b93db7a7e8f`.
- `kaas-r3-negative-peer/kaas-test-support-archive-20261204-a12fb413`: 1 original maps; 3910 compressed bytes; 5781 serialized manifest bytes; SHA256 `a12fb413e930863f71c8e7f28f129395018369c62dac35f67b1bba7b7a57621b`.

Decoded total is 105,240 bytes; serialized previews total 141,443 bytes. Each is below the conservative local 512 KiB cap, leaving margin under Kubernetes' 1 MiB ConfigMap-data limit. No runtime utilization or cloud saving is claimed. Archive `immutable: true` prevents data editing but does **not** prevent deletion; custody is still an operational duty. See [Kubernetes ConfigMap documentation](https://kubernetes.io/docs/concepts/configuration/configmap/) reviewed December 4, 2026. The immutable archives have not been server-validated or created.

## Exact future procedure, after explicit approval only

1. Refresh verified-TLS identity, exact target UIDs/resourceVersions/data/full metadata against this snapshot; current nonconfidential-content review, no owners/finalizers, no new work, ten protected Application specs/pins/health, Kafka health, evidence replicas, credential metadata and every protected PVC/PV binding. No workload tests. Stop on drift; never broaden selection, revoke credentials or remove finalizers.
2. Recompute ConfigMap volume/projected/env references, Build/BuildConfig input references, retained Pod/Deployment/ReplicaSet and other controller templates, live Argo managed-resource lists and literal runtime configuration references. Keep old rollout/restore templates in the graph. Require zero kept references for each candidate and retained archived Job provenance. Any new or ambiguous dependency holds that source and its whole namespace archive group; do not silently remove it from a fixed archive or substitute bytes.
3. Ensure both proposed archive names are unused. Create only the approved immutable namespace-local archive ConfigMaps from the byte-pinned disabled previews; add actual custody creation/readback and minimum-hold metadata at execution without changing payloads. If a name already exists, do not overwrite it: verify exact UID/content/immutability and treat mismatch as a stop, not permission to replace/delete.
4. Read both sandbox archives back through the API; decode compressed bytes; compare length/SHA and decompressed full objects/data-key hashes with the prepared workspace files. Save sanitized receipts and ensure the new copies have **no ownerReferences**, no TTL/cleanup automation or GitOps pruning owner. Record seven-day minimum hold from successful archival. **Both namespaces must pass before the first source DELETE.** If archive creation/readback fails, keep all 47 source maps; leave any newly created archive in place for review rather than auto-deleting it.
5. Remove only the 47 exact source ConfigMaps, individually using fresh UID/resourceVersion preconditions and Orphan propagation after immediate reference/data recheck. No name/label selectors, force, finalizer removal, source sync or retries that bypass a conflict. Stop at first unexpected result. Do not remove the two new archives, 26 held maps or any other kind.
6. GET-only closeout: all selected sources absent; two namespace archives byte-identical and immutable; 26 held ConfigMaps and all other support/service resources unchanged; no workload/credential/PVC/PV changes; protected Applications/pins healthy and Kafka Ready, evidence replicas zero. Expected support ConfigMap count 73→28 (26 held + 2 archives). Save exact receipts and C8→C0 handoff. No test, event publication or external notification.

## Stop conditions and rollback

Archive/content confidentiality or integrity issue, missing copy, UID/resourceVersion/data/owner/finalizer drift, active/new workload, retained reference, unexpected API reader, source/pin/health/storage/credential change or quota/API admission refusal stops the affected group before deletion. Do not request extra budget, create Pods/PVCs or restart evidence compute to bypass a gate. The source maps are not approved for removal by this preparation.

Rollback means recreating only removed ConfigMaps from the byte-verified archives, with original data/labels/annotations/immutable setting and server-owned fields removed. New UIDs are expected. Do not overwrite an existing name, re-create Jobs, resync Argo or start clients. If an original UID or live consumer needs restoration, stop for an explicit repair decision. Keep both archives after restoration; archive destruction is a separate future data decision. No rollback or automatic cleanup executor is supplied.

## Coverage limits

The graph covers standard stored controller/Pod/Build references in the two support namespaces, ten live Applications, ApplicationSets and literal references among inspected ConfigMaps. An application can also use the Kubernetes API to read ConfigMaps across namespaces; absence of declared references cannot prove absence of every arbitrary/external API reader. All candidates are tied to retired archived test Jobs; no known retained reader was found in this reviewed scope. Confirm no additional reader/dependent work at execution; ambiguous cases remain held. No broader security or requalification claim is made.

## Exact removal allowlist (proposal only)

| Namespace | ConfigMap | Expected UID |
|---|---|---|
| kaas-demo | `kaas-continuity-15m-20261125074735-d966` | `5eeb1ad6-ac52-4525-928f-2e93ea5df3b4` |
| kaas-demo | `kaas-continuity-15m-20261125074735-d966-watch` | `b64bc54e-f40a-4b75-952c-cd2ca52133bf` |
| kaas-demo | `kaas-continuity-15m-20261125081237-5917` | `46c6df68-4232-449b-935e-a1daa5748964` |
| kaas-demo | `kaas-continuity-15m-20261125081237-5917-watch` | `39fb6e79-c0b2-468f-aaf0-6ebce3fad204` |
| kaas-demo | `kaas-continuity-24h-20261124170112-1a83` | `b8996680-ed5e-4311-8418-77b0775822bc` |
| kaas-demo | `kaas-continuity-24h-20261124170112-1a83-watch` | `d2a83c9a-fb0b-475c-b00a-bd6d8c08739e` |
| kaas-demo | `kaas-continuity-24h-20261125083551-5d08` | `7a0666e0-5cd7-49e4-9118-49ee490945d1` |
| kaas-demo | `kaas-continuity-24h-20261125083551-5d08-watch` | `6806ae6b-8704-4fc6-8ce1-5aa0aed0688d` |
| kaas-demo | `kaas-r2-client-arming-02e2e2f-r2` | `90126cca-4a93-4247-b89e-adacb896feb4` |
| kaas-demo | `kaas-r2-client-arming-05a3f2d-r2` | `5d3c227f-9310-4c8a-a0a8-93681c463375` |
| kaas-demo | `kaas-r2-client-arming-351528d-r2` | `4356d57c-f927-49ee-8fa6-b4114fb1a801` |
| kaas-demo | `kaas-r2-client-bounded-arming-20261126` | `393df751-c7fc-4332-a72c-754cbdf27257` |
| kaas-demo | `kaas-r2-execution-02e2e2f-r2` | `d4833803-8732-4880-a1de-8a8a3551e8e7` |
| kaas-demo | `kaas-r2-execution-05a3f2d-r2` | `43cc90ab-ad79-4899-bd2e-482b5715d9a9` |
| kaas-demo | `kaas-r2-execution-351528d-r2` | `7e810f9d-50fd-4434-8afd-0dc75cdd891d` |
| kaas-demo | `kaas-r2-execution-bounded-20261126` | `1ea3c0c7-c028-4f18-975e-162ddf298bbd` |
| kaas-demo | `kaas-r3-admin-v1-r1-armed-20261201` | `b3e7357f-0415-4b1c-8f60-f8deb682963b` |
| kaas-demo | `kaas-r3-auth-96b046d-r1-armed-20261130` | `335a6d80-dff0-4ea2-b7af-89be1440b004` |
| kaas-demo | `kaas-r3-meta-v1-r1-armed-20261201` | `387fd1ea-a69d-48ff-850f-048f774be24d` |
| kaas-demo | `kaas-r3-net-h-negative-v1-armed-20261201` | `a92c3938-62d5-4911-a67a-92ea113ffb04` |
| kaas-demo | `kaas-r3-net-h-negative-v2-armed-20261201` | `3108fceb-2869-40b7-9014-b557e3b49b54` |
| kaas-demo | `kaas-r3-net-h-positive-after-v1-armed-20261201` | `0f8d587e-2813-45d1-b163-8fb89f5b4c04` |
| kaas-demo | `kaas-r3-net-h-positive-after-v2-armed-20261201` | `30a8d5cc-dca1-4d29-b5ab-d23ff2db3357` |
| kaas-demo | `kaas-r3-net-h-positive-before-v1-armed-20261201` | `68f81eb8-d0b8-43cc-8892-ee3271a5601f` |
| kaas-demo | `kaas-r3-net-h-positive-before-v2-armed-20261201` | `77d46b02-c413-4f5d-ac32-619c94f86394` |
| kaas-demo | `kaas-r3-net-k-positive-after-v1-armed-20261201` | `15ae6139-4c6d-4816-904b-54bfe8655a8b` |
| kaas-demo | `kaas-r3-net-k-positive-before-v1-armed-20261201` | `4e61c1f3-97cc-484c-874e-54bf3894cef0` |
| kaas-demo | `kaas-r304-arm-20261201-1928` | `789e2e50-6ef0-4dc9-8ed7-eb055b0937b2` |
| kaas-demo | `kaas-r304-arming-20261201-1646` | `4ce7bb1e-997d-4476-83f9-d9aec02de9fa` |
| kaas-demo | `kaas-r304-drain-20261201-1924` | `2647dfe2-dc0a-4775-af33-57c944c485ed` |
| kaas-demo | `kaas-r304-drain-arm-20261201-1924` | `d973a405-a079-4273-ac8f-ffddca6efbb8` |
| kaas-demo | `kaas-r304-metadata-20261201` | `22460ced-0fd5-4e5d-863d-0d8035f1ecc4` |
| kaas-demo | `kaas-r304-runtime-20261201-1646` | `b03f8a5c-7974-4bb3-bf10-0f3d82eb85f1` |
| kaas-demo | `kaas-r304-runtime-20261201-1928` | `dc5155ec-4576-4f18-8bf5-913ace06380b` |
| kaas-demo | `kaas-r305-arm-20261201a` | `c3a28eff-4ecb-45f9-8ba0-2e8165ecac16` |
| kaas-demo | `kaas-r305-arm-20261202q1` | `6fc83bad-5799-40e0-967f-9033e5bc64ea` |
| kaas-demo | `kaas-r305-run-20261201a` | `8e94047a-56e1-4d70-be41-a74d5639c308` |
| kaas-demo | `kaas-r305-run-20261202q1` | `7c829752-3b10-4fde-b47d-a187f4e67d8e` |
| kaas-demo | `kaas-r305-topology-20261201` | `970ff1c8-5ae5-42dc-890f-1ef8721f8973` |
| kaas-demo | `kaas-r307-r307-20261203a-inspect-after` | `d514869d-bc25-4074-b927-f2fb1ce47e14` |
| kaas-demo | `kaas-r307-r307-20261203a-inspect-before` | `202b10fb-c8fb-4854-aa0b-de4b29c7f8ca` |
| kaas-demo | `kaas-r307-r307-20261203a-recover` | `6555daa7-4993-492b-babc-f38cd03cde52` |
| kaas-demo | `kaas-r307-r307-20261203a-seed` | `46e5455a-6e02-41c6-871b-03a5f9c402ba` |
| kaas-demo | `kaas-smoke-20261123-a` | `bec84bf7-81b2-48b5-8c1a-938aa339505d` |
| kaas-demo | `kaas-smoke-20261123-b` | `140ba8ba-1d40-411e-a7a4-f035db6b78aa` |
| kaas-demo | `kaas-smoke-20261124-c` | `ed09f25c-ae18-4562-b288-b91434671905` |
| kaas-r3-negative-peer | `kaas-r3-net-k-negative-v1-armed-20261201` | `bc13576c-e470-441f-b9c7-d3ef29c8dc5c` |

Only owner approval of **two archive creations plus 47 guarded source removals** is requested for a later execution, with all above gates. The disabled record stays unapproved; C0 remains coordination-only and no specialist/chat is dispatched. If this archival form is unwanted, retain the sources; no service repair is needed.

## Publication layout

Only sanitized metadata/fingerprints and this documentation are published. `private-restore/` references resolve under the separate shared-workspace source directory recorded in `source-records.json`; raw objects, compressed archives and binaryData previews are deliberately not in Git. The historical validation receipt describes original preparation, not a new test or execution. See the [remaining cleanup review](../../cleanup-remaining.md).
