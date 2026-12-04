# Reuse existing GitOps authority

The existing sandbox reuses its Argo instance/controller, operators, namespaces, role mappings and reconciliation permissions. The December 3 source adoption is completed provenance, not a pending bootstrap. Start with the [installation guide](../../docs/installation.md) and [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md).

Platform owns technical configuration review and authorization of manual sync; service owner owns scope/agreement; applications submit requirements; Operations coordinates observation/incidents. Role assignments grant no permission. Contacts, approval routes and access arrangements remain open.

For a separately authorized source change, inspect existing project repository allowlists, preserve required entries, Application identities/projects/destinations and manual/no-prune controls, and review effective permissions without broadening RBAC implicitly. A new environment requires its own prerequisite/identity/trust plan. No new instance, bootstrap, Role/RoleBinding, AppProject, sync or operator upgrade is authorized here. Documentation commits do not require cluster changes.
