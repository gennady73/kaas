# Tenant request and CR patterns

The [user guide](../../docs/tenant-onboarding.md) describes requests and responsibilities. `topic.yaml.template` and `user.yaml.template` are copied from the existing implementation without changing their parameter contract. They are templates, not Kubernetes resources until populated. The request worksheet is documentation, not an automated provisioning API.

The current deployed examples are `environments/sandbox/tenants/a/` and `b/`. Reuse those as concrete examples; new real tenants still require reviewed names, ACLs, quotas and authorized GitOps sync. Never store credential values in Git.
