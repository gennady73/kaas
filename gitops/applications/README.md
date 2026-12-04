# Existing-Application source adoption

**Completed in the existing sandbox:** all seven named Applications were observed Synced/Healthy at `328468f`; see the [adoption record](../../docs/source-adoption.md). No second Applications were created.

The `*.source-patch.json.template` files are reusable merge-patch inputs for later explicitly reviewed changes for the existing named Applications in `openshift-gitops`. They are not Application registrations and are outside every Kustomization. They have no usable published commit pin.

For a separately authorized source change, replace `REQUIRED_PUBLISHED_FULL_COMMIT_SHA` with the reviewed full commit. Preserve Application identity, project, destination, human/controller authority and manual-sync policy. `kustomize:null` removes old inline source transformations only because their resulting service values are already in the copied files; review the actual rendered diff before any later sync. Allowlist the new repository in the existing AppProject first.

No second Application should manage these objects. No auto-sync, pruning, force/replace, new operator/IdP or workload is introduced. Old smoke/test objects omitted from the distilled service are retained without prune; cleanup is a separate data/ownership decision. Existing operator/platform-monitoring Applications may continue pointing at the old repository until separately moved; they are prerequisites, not a reason to reinstall.

The aggregate sandbox directory is an inventory, not a replacement single Application. Follow the component paths in [installation](../../docs/installation.md).

Platform owns technical configuration review/manual-sync authorization; service owner owns scope/agreement; Operations coordinates readiness/incident observations and applications own processing outcomes. Named contacts and exact approval/access routes remain open. See the [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md) and [operating contract](../../docs/operating-contract.md). Documentation-only publication does not move component pins or require a sync; no operation is authorized by these templates.
