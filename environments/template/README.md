# New environment template

Copy this directory to an environment name and complete all `REQUIRED_*` placeholders in namespace files, Kustomizations and settings. Do not deploy the template itself. Resource budgets and three replicas are illustrative starting settings, not target sizing. Review each of Kafka, Registry, monitoring and opt-in tenant catalog separately.

Edit actual `settings.yaml` and `kustomization.yaml` sources; there is no separate generated values contract. Match Kafka namespace/cluster/replica values across metrics selectors/recording expressions, ACL labels, topic/user placement and bootstrap destinations. Stable base names are `streaming`/`registry`; changing them requires reviewing references/selectors/routes/IdP settings, not only metadata names.

Required inputs: namespaces and operator watch/SCC scopes; versions/digests/mirrors; storage class/capacity/failure domains; CPU/RAM/JVM and replica budget; IdP issuer/API+UI clients/audience/roles/redirects; Registry routes; certificate/Secret delivery; approved client namespaces; monitoring discovery/retention; Git source/pins/controller/human authority; service/support/evidence ownership.

No root Kustomization registers or deploys all stages. Use the [installation guide](../../docs/installation.md). No tests or deployment have run for this candidate.
