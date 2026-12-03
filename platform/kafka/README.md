# Kafka service component

Kafka/KRaft, persistent storage, TLS/SCRAM, ACL authorization and Cruise Control.

The actual existing profile is in [environments/sandbox/kafka/](../../environments/sandbox/kafka/). Names/specifications are preserved; there is no separate newly transformed base. Reuse the current operators and prerequisite infrastructure. Sandbox-specific settings stay in that environment. Future environment changes should be targeted and explicit, not a reconstruction of the whole service.
