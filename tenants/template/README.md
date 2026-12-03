# Tenant request templates

The **user guide is [tenant onboarding](../../docs/tenant-onboarding.md)**. Start with `request.yaml.template`, agree owners/schema/limits, then prepare reviewed `KafkaTopic` and separate producer/consumer `KafkaUser` manifests from the three CR templates.

The request worksheet is not a CRD and is not included in Kustomize. Complete placeholders, choose the actual namespace/cluster/topic/group/quotas and add only approved CR YAML to an environment tenant catalog. An authorized owner reviews/syncs it. No automatic tenant provisioning service or admission validator is claimed. Never store application passwords here.
