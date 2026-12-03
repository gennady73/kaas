# Future environment adaptation

The current implementation is the unchanged existing sandbox under `../sandbox/`. No invented portable bases or pretend deployment are included.

For another environment, explicitly adapt that service profile: namespaces, storage interface/capacity/failure domains, resource budget/topology, supported operator/Kafka/Registry versions and image mirrors, listener/client routing, identity/CA/Secret delivery, Registry routes, monitoring and GitOps ownership. Keep these settings inside that environment.

Validate the changed fields and target dependencies; reuse unchanged component behavior and accepted evidence without repeating an entire qualification campaign. Target VSAN/plannedODF, dedicated mode, outside-cluster access and production capacity remain explicit future work. No new environment is deployed by this directory.
