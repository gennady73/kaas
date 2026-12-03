# Bootstrap permission templates

Templates only; not registered, applied or included in any Kustomization. Select environment namespaces and the actual installed Argo controller ServiceAccount, review required non-delete namespaced verbs, then prepare the explicit bootstrap change. Namespaces, operators/CRDs, IdP, Secrets/CA and human Argo group-to-role mappings are separately owned prerequisites.

No wildcard/Secret/delete/cluster-admin grant is included. Existing broad permissions are additive and are not restricted by these Roles; review effective rights before activation. The registry Role must use the installed `ApicurioRegistry3` CRD plural/schema; check this during installed-build readiness.

Only trusted platform owners may manage tenant ACL/user definitions. This package does not grant self-service arbitrary KafkaUser ACL creation to tenants. Do not apply these templates with `REQUIRED_*` identifiers or bypass existing GitOps ownership.
