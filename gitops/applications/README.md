# Manual GitOps registration templates

Two AppProjects: platform services and tenant definitions. Four separate Applications: monitoring, Kafka, Registry and the opt-in tenant catalog. Templates deliberately contain unresolved environment/namespace/controller-source inputs and `REQUIRED_REVIEWED_FULL_COMMIT_SHA`. They are outside active resource roots.

There is no app-of-apps, automatic sync, automatic prune, cleanup finalizer or automatic retry policy. Human authority and no-prune/no-force/no-replace operation controls must be reviewed on the existing Argo instance; omission of automated sync does not revoke administrator privileges.

Select the permitted Git URL (internal mirror when disconnected), full reviewed immutable revision and correct environment path. Prepare copies of templates, review AppProject destinations/kinds and controller grants, and register only after explicit authorization. Then follow the dependency sequence in [installation](../../docs/installation.md). Separate Application registration does not create cross-Application ordering.
