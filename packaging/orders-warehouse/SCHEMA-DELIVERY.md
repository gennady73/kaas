# OrderCreated publication and token/CA delivery — December 4, 2026

Current interpretation: this is a dated publication/delivery preparation record. The [later successful demo](../../docs/demos/orders-warehouse-owfix1-2026-12-04/README.md) completed runtime and token-delivery steps after this snapshot. Do not repeat its “next concrete step” as a pending instruction. Use the [reviewed worksheet](../../docs/customer-journey/orders-warehouse-onboarding-worksheet.md), [package guide](README.md) and [runbook](../../examples/orders-warehouse/RUNBOOK.md) for current roles, disabled controls and future authorization. Platform owns controlled delivery/trust, Operations coordinates incidents, applications own processing. Original dated observations below retain their scope; no operation is authorized here.

**OrderCreated v1 is published. Runtime deployment and execution remain disabled.** No tests or Kafka topic data. Only the new schema group/artifact and its two rules were created; no existing artifacts, global policies, users, credentials or Keycloak settings were changed.

| Item | Current result |
|---|---|
| Registry group / artifact / version | `orders-warehouse-sandbox / order-created / 1` |
| Definition | AVRO `example.orders.OrderCreated`: eventId, orderId, occurredAt |
| Owner | `c5-writer` using its existing sr-developer role |
| IDs | globalId4, contentId3 |
| Validity / compatibility | Artifact-only FULL / BACKWARD |
| Canonical content SHA-256 | `f08db9122ec7daca094ec164403f1611af554a792779922f326ff43a36084c50` |
| Readback | Existing writer and reader independently retrieved exact content; both hashes matched; rule values read back |
| CA | Copied trusted system PEM bundle, used successfully with HTTPS hostname verification for Registry access |
| Runtime tokens | Not stored or delivered; prepared for just-in-time issuance |
| Runtime CA ConfigMap | Not created; prepared bundle and helper only |

Readback confirms publication; it is not a repeated role/schema compatibility test suite. No invalid schema, denied credential or Kafka operation was attempted. Sixteen HTTP requests covered existing PKCE logins, publication and exact readback. Credentials/tokens stayed in RAM, then the session closed. Initial local CA-path detection returned no default file path and was corrected to the existing system PEM bundle before any Registry change. No TLS bypass.

## Delivery ready to perform when requested

`delivery/prepare-delivery.py` and `delivery/delivery-plan.disabled.json` prepare the fixed CA ConfigMap and two token Secrets referenced by the disabled manifests. The helper does nothing unless explicitly invoked with future `--deliver` and an authority reference. **It was not executed here**, and its new orchestration has not been behaviorally tested. The established PKCE login functions are reused from the previously executed Registry integration.

It uses the existing c5-reader login and two separately issued short-lived tokens. Both carry sr-readonly and API audience c5-registry-api; separate token files do not imply different users or tenant-isolated Registry permissions. No password grant, new service-account client, role grant, Keycloak edit, refresh daemon or long-lived token is introduced. Passwords are read into memory from the existing named bootstrap Secret; authentication URLs, codes and bearer values must never be logged or written to Git/files.

Future delivery names in namespace kaas-demo:

- Secret `kaas-orders-warehouse-orders-registry-token`, key token.
- Secret `kaas-orders-warehouse-warehouse-registry-token`, key token.
- ConfigMap `kaas-orders-warehouse-registry-ca`, key ca.crt.

The CA PEM is public trust material, not a Kafka CA or private key. Its hash is recorded in delivery-contract.disabled.json. This is the existing system trust bundle, rather than a new narrow-root policy; it was explicitly used to validate the actual Registry Route hostname. The helper verifies that pin. A bundle or endpoint change requires a reviewed update.

Observed access-token lifetime is300seconds. The earlier proposed minimum360seconds could never be met; corrected to **at least240seconds remaining at delivery**, without changing the realm. The application uses tokens only during its initial two schema GETs, each bounded10seconds. Issue shortly before a ready-to-start demo; if scheduling/approval delays consume that margin, stop and arrange an explicitly authorized refresh. Do not extend token lifetime or leave an automated refresher running.

The helper creates only the fixed names and stops on existing token Secrets; an existing matching CA map may be reused. It never overwrites, rotates or deletes credentials automatically. A partial delivery or expired token needs reconciliation and separately authorized replacement. Avoid creating short-lived Secrets while deployment is held indefinitely. Kubernetes stores delivered tokens as Secret data; no bearer is printed or stored in local source/evidence files.

## Next concrete step

Finish the existing runtime's effective network path, receipt-directory permissions and exact group/offset readiness; then perform just-in-time token/CA delivery and the separately approved bounded demo. No Kafka reinstall, new topic/user/PVC, Keycloak configuration change or service requalification is proposed. Deployment and execution still need explicit authorization. The helper does not change Jobs, arming/runtime maps, network policy or Kafka resources.

Sources and sanitized publication receipts are in delivery/. Image/source pins are unchanged. Leave kaas-demo unchanged. This task changes local kaas documentation/delivery assets only, not its Git history; no commit or push occurred.
