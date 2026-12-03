# Monitoring service component

Existing exporter ConfigMap, PodMonitor and broker recording rules; no external alert routing.

The actual existing profile is in [environments/sandbox/monitoring/](../../environments/sandbox/monitoring/). Names/specifications are preserved; there is no separate newly transformed base. Reuse the current operators and prerequisite infrastructure. Sandbox-specific settings stay in that environment. Future environment changes should be targeted and explicit, not a reconstruction of the whole service.
