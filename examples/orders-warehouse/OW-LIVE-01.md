# OW-LIVE-01: offline consumer initialization correction

**Configuration defect fixed and correction compiled. Live retry has not run.** The failed attempt and its zero-traffic reconciliation remain unchanged. No cluster access or Job changes occurred; the terminal Job stays suspended. Leave kaas-demo unchanged.

## Cause and correction

The failed source explicitly set consumer fetch.max.bytes65536, but left message.max.bytes at the pinned native default. A small C configuration-only getter linked to the exact vendored Linux librdkafka library reports message.max.bytes1000000. The same archive contains the native invariant `fetch.max.bytes must be >= message.max.bytes`. No Kafka client/threads/broker endpoint was created by the getter.

This confirms an invalid configuration relationship. Because the original live code returned only consumer_init and discarded the SDK error, it does not prove that this was the only initialization problem. The correction is not described as a successful live demo.

New consumer settings: message.max.bytes3145728 (3MiB), fetch.message.max.bytes4194304 (4MiB), fetch.max.bytes4194304 (4MiB). The4MiB fetch values reuse the existing qualified native client configuration; explicit message size removes dependency on the library default. These are protocol buffers, not permission to send larger events. Producer settings, app4096-byte value ceiling, four events/16KiB traffic ceiling, deadlines, credentials/ACLs/quotas and resource limits are unchanged.

## Sanitized constructor diagnostics

All three constructor sites now return an allowlisted stage/category and numeric Kafka error code, such as consumer_init:invalid_configuration native_code=-186. The fsynced journal records client_init_failed with only these fields and public buffer numbers. Raw SDK messages/configuration/credentials/URLs are never copied into diagnostics. The returned error retains no cause and implements no Unwrap. Unknown or caller-supplied stage labels collapse to client_init, and non-SDK errors become unknown. A journal failure returns a static evidence-unavailable suffix rather than exposing the original error.

## Checks performed

Three focused offline regressions pass: buffer invariants and unchanged producer/consumer guards; redaction of value/wrapped/pointer/unknown errors containing fake secrets; safe journal output. None invokes NewConsumer, NewProducer or an admin constructor. Dependency downloads disabled. Corrected Go build exits0; the resulting application executable was not run. Compilation/regression command records are in corrections/ow-live-01; these checks are not network/TLS/SCRAM/Registry/runtime acceptance. No broad service validation was repeated.

The configuration-only C getter source is included for provenance. It reads defaults, not authentication material, and does not validate a live client constructor. No image was built or published in this correction task.

## Next step

Commit the source correction, then build/verify an image from that new commit and refresh binary/source/image pins. Existing source-lock/image-result/runtime references still describe the old image and remain preserved; do not represent them as containing this fix. Any build-context source allowlist must now include client_init.go. A later bounded retry needs explicit approval, fresh token delivery, offsets/run ID and new immutable run configuration; do not reuse/unsuspend the failed attempt. No commit or push occurred in this task.
