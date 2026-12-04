# Orders/Warehouse image build result — December 4, 2026

**Image built, published and content-verified. Runtime deployment/execution remain disabled.**

- Package source: `b1ab91657a9bb13dae69320bbccbcd83f7526050`; application source: `e90777502e715bf99bad1404089c9ef9a9da9a0e`.
- Immutable pull reference: `image-registry.openshift-image-registry.svc:5000/kaas-demo/kaas-orders-warehouse@sha256:634802d8bcaa023c88fca4bcf4f45bbf013b304594475b27dcef60b0a234d83e`.
- Binary SHA-256: `b218061568667aed340608fdc0db10876dd20c39b125f44d731d3f271e569047`.
- Runtime defaults: Linux/amd64, user1001:0, entrypoint `/opt/kaas/orders-warehouse`, no execution argument.

Built locally with rootless Podman using the exact published Dockerfile/context and cached base digest, with build networking disabled. Dockerfile permission/hash step ran; the application entrypoint did not. The prepared OpenShift BuildConfig was not applied/started. Local image filesystem inspection verified binary/source-lock hashes, loader and libc/libm/libresolv files, required GLIBC versions and CA bundle, without starting a container. This is content/ABI-symbol inspection, not a functional or dynamic-loader test.

The sandbox had no external registry Route. After explicit owner approval, pushed to the existing internal registry using a temporary localhost port-forward/CONNECT tunnel with normal TLS hostname verification and the service CA. The first push was blocked by automatic approval review pending explicit publication authority; owner approved. A subsequent attempt stopped before upload because the rootless client could not access a parent-process memory descriptor; changed to the inherited self descriptor and retried successfully. After upload, the verification helper hit a missing hashlib import; added that import and verified the already fetched immutable manifest without another push. No TLS bypass, persistent auth file or new Route. The remote manifest was fetched by digest and hashed; sandbox ImageStreamTag digest/config matched. Registry publication adds image/tag state only; it does not deploy the application.

Both tenant manifests pin init and main images to this digest. Jobs remain suspended, arming and runtime flags remain false, authority/offset baseline unfilled and `-execute` absent. No runtime ConfigMap, Secret, Job, PVC, RBAC, schema or Kafka configuration was applied. No producer/consumer or other test ran; no topic data was sent. The historical `kaas-demo` repository was preserved.

`source-lock.json` and `preparation-record.json` remain immutable historical input/preparation snapshots. Their prebuild null digest/false image state and zero publication counters do not describe this completed build; current image status is `image-result.json`. Image binary context and raw extracted files stay local, excluded from Git.

Remaining before deployment: agree/register/read back OrderCreatedv1; deliver approved API tokens and Route CA; refresh service/Argo, effective network path, identity/admission, exclusive Empty/caught-up group and offsets, retained PVC permissions/free space and export custody; approve deployment/run window and narrow receipt-directory write. No production or runtime-behavior qualification is implied by the image verification.
