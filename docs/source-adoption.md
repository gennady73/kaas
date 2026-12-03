# Existing Argo source adoption — completed

**Seven existing Argo Applications were switched to the clean `kaas` repository and observed Synced/Healthy at [328468f](https://github.com/gennady73/kaas/commit/328468f2ba7f7a41dfa61985d88e2362517a57f8).** The service was reused in place; no reinstall or new qualification campaign was needed.

Saved observation: **December 3, 2026,17:02:18 Asia/Jerusalem /15:02:18 UTC**. This document publishes those receipts; it does not claim a fresh health check at reading/publication time. Exact full pin: `328468f2ba7f7a41dfa61985d88e2362517a57f8`.

## Existing owners and new source paths

| Existing Application | Path below `environments/sandbox/` |
|---|---|
| `kaas-demo-kafka` | `kafka` |
| `kaas-c5-postgres` | `registry/postgres` |
| `kaas-c5-registry` | `registry/application` |
| `kaas-demo-observability` | `monitoring/collection` |
| `kaas-dashboard-recordings` | `monitoring/recording-rules` |
| `kaas-sbx-tenants-a` | `tenants/a` |
| `kaas-sbx-tenants-b` | `tenants/b` |

## What changed

Six existing AppProjects gained the new repository URL in their source allowlists; existing entries and permissions were preserved. Seven existing Application source fields changed to the new repository, exact pin and matching paths. Their identities, projects, destinations and manual-sync policies stayed unchanged. The old observability inline transformation was removed because its resulting metric values are already in the copied source.

The old pinned desired manifests, including that inline transformation, were compared with the new grouped source: **26 common service objects were identical; no service field or new service object was introduced.** Argo reconciled its comparison without a submitted resource-sync operation. No new Application, operator, namespace or client workload was created.

## What was preserved

All32previouslytrackedresourceUIDs/specifications/tracking were preserved. Six historical objects excluded from the clean source remain retained: four smoke topics, the smoke user and an evidence-platform recording rule. The rule monitors the old test evidence sink; it is not a product governance component.

Only those six retained objects received metadata annotations `IgnoreExtraneous` and `Prune=false,Delete=false`. Their specifications/data were not changed. This keeps them from requiring pruning while preserving their original tracking; it does not suppress differences for the26active service objects. Cleanup remains a separate authorization.

At closeout, all55Jobstates were unchanged:39suspended,16otherterminalJobs preserved,0active. The originalfourR2clients and later held clients remained suspended. Three brokers were Ready, with unchanged PodUIDs, containerIDs and restartcounts. Kafka configuration and ConfigMapdata were unchanged.

R3-08 remains owner-suspended for the real environment. No test, topic-data transfer, resource deletion or external-notification activation occurred. The verified-TLS memory-only session closed without persisting credentials. All3616`kaas-demo` worktree files were unchanged.

## Evidence and boundaries

[Sanitized source-adoption record](source-adoption.json) contains the result, application pins, desired-source comparison, exact retained-object metadata and hashes of the detailed shared receipts. This is a C0 recorded adoption assessment, not a new independent reviewer signoff. Existing scoped results and A1–A7 limitations are preserved; production acceptance remains open.

**Publishing these results does not advance the live source pins.** The existing Applications stay at328468f; documentation-only commits require no deployment or tests. The [installation guide](installation.md) now records completion and retains the procedure for later reviewed source changes.
