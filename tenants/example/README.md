# Existing tenant examples

Tenant [A](../../environments/sandbox/tenants/a/resources.yaml) and [B](../../environments/sandbox/tenants/b/resources.yaml) provide existing events/audit topics, separate producer/consumer SCRAM identities, exact topic/group ACLs and quotas. They are reference bundles, not a request to create another tenant.

The tested Orders/Warehouse demonstration reused A: both application roles belong to A and run in one executable/Pod; B is a separate alternative, not Warehouse access to A. Four events reconciled in the recorded successful run. Both Jobs are suspended in the recorded end state. Current run-specific order-ID source changes compiled offline but are not in the historical image or run.

Start with the [conversation example](../../docs/customer-journey/conversation-example.md), [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md) and [user guide](../../docs/tenant-onboarding.md). Orders owns the event; Warehouse reviews consumption impact; Platform owns technical configuration/access/trust; Operations coordinates incidents. Contacts and detailed support/access handoffs remain open. No new tenant, run or environment action is authorized here.
