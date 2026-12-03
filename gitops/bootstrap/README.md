# Reuse existing GitOps authority

The current sandbox already has the required Argo instance/controller, namespaces, operators, role mappings and reconciliation permissions. No new bootstrap, Role/RoleBinding or AppProject is installed by the copy.

For later source adoption, review the existing AppProjects' source repository allowlist and add the approved new repository without removing required old entries. Existing Application identity/destination/project/manual-sync/no-prune controls stay unchanged. Effective RBAC is additive; do not broaden it for this move. A genuinely new environment needs its own reviewed prerequisite plan.
