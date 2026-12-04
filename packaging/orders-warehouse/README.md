# Orders → Warehouse image and runtime package

**Order-ID source update:** current source generates `orderId` as `DEMO-<tenant>-<runId>-<sequence>` (for example, `DEMO-a-demo-20261204-01-0`). Use unique run IDs so separate runs represent new orders. Event-ID generation is unchanged. The recorded successful image and its receipts used tenant/sequence-only order IDs; those historical results and image pins remain unchanged. The new source has not been run or built into an image. A future image requires a reviewed source lock/build and separate execution authorization; existing templates stay disabled. Historical preparation/checksum/build records describe their original snapshots, not this new source.

**The corrected bounded sandbox demo passed:** four events,1212valuebytes,10seconds; offsets6029→6033, final lag0, no missing/duplicate/unresolved records. [Results, reconciliation and screenshots](../../docs/demos/orders-warehouse-owfix1-2026-12-04/README.md).

Both live Jobs are suspended. The checked-in tenant/runtime/approval templates remain disabled: suspend=true, arming/runtime=false, no authority/current baseline and no -execute argument. Nothing here automatically runs another workload. Leave kaas-demo unchanged.

## Current assets

| Asset | Use |
|---|---|
| tenant-a.disabled.yaml / tenant-b.disabled.yaml | Separate existing-tenant alternatives, now pinned to verified corrected image08dac328…03883f5; neither enabled |
| approval/ | Original bounded scope, exact narrow Route policy and disabled tenant-A template; saved offsets are historical, not execution inputs |
| delivery/ | Existing-reader PKCE/CA delivery preparation; short-lived token lifecycle and no implicit refresh; no credential values |
| corrections/ow-live-01/ | Exact corrected source/binary/base-image build inputs and verified registry/image/live records |
| ../../examples/orders-warehouse/ | Corrected Go source, sanitized diagnostics and focused regression sources |
| IMAGE-BUILD.md / image-result.json | Historical first image fromb1ab916, preserved; superseded for current runtime by corrections/ow-live-01 |
| SCHEMA-DELIVERY.md | Dated schema publication and initial delivery preparation; successful run records actual delivery/refresh |
| source-lock.json / Dockerfile / build.disabled.yaml | Original pinned build recipe/input snapshot; no automatic build triggers; use the corrected inputs for any future rebuilt image |

Current immutable pull reference:

```
image-registry.openshift-image-registry.svc:5000/kaas-demo/kaas-orders-warehouse@sha256:08dac328512fd6547578ff4ec92c0face4e9363b765f144ed00082cce03883f5
```

The image was built from locally corrected source bytes against basee220547, then verified by binary/source-lock inspection, immutable registry-manifest readback and actual Pod imageID. Those source bytes are included in this publication. Historical records retain the accurate uncommitted-at-build description. No corrected source Git commit was invented in the build record.

## Operating scope

The demo reuses the existing Kafka topic/group/users, Registry schema, Route trust and retained1GiPVC. It runs two logical roles in one Pod and uses durable JSON receipts for the Warehouse effect. No production database, broad capacity qualification or exactly-once processing is implied. The original zero-traffic consumer-initialization failure remains in the prior run report.

Future execution requires a new explicit scope, unique Job/maps/run directory, current source/image binding, fresh Empty/caught-up group offsets, exclusive use and just-in-time reader tokens. The published delivery helper stops on existing Secret names; the successful retry refreshed only the two expired fixed-name tokens under its explicit run authority, preserving UIDs. Do not silently overwrite credentials, reuse armed maps, restart old collectors or unsuspend either completed attempt.

The approved envelope remains four records, <=16KiB Kafka values, Job295seconds,100mCPU/256Mi request and500m/512Mi limit. Existing PVC/archives are preserved; OnRootMismatch avoids recursive traversal when the inherited root matches. Init must stop on missing permission/free-space rather than repair ownership. Narrow network policy is destination-specific; DNS/IP changes require an exact reviewed update.

No binary, local build context, raw extracted filesystem or registry authentication data belongs in Git. prepare_context.py is the original strict commit/hash helper; it will refuse changed source until its source lock is deliberately refreshed for the desired source commit. This publication runs no build, test, deployment, cleanup or Kafka traffic.
