# Registry service base

Apicurio Registry/API/UI, PostgreSQL persistence, Service serving-cert/JDBC CA references, Route TLS and namespace network policies. OIDC targets an existing approved IdP. No Keycloak operator/realm import, test users, raw Secrets, test-client network exception or Registry fixture is installed.

Environment settings supply namespace, image/resource/storage values, FQDNs and OIDC endpoints/client IDs. Preserve the source UI writable-assets init-container workaround and JDBC/IdP verification when adapting. Single-instance database, edge Route TLS and restore/HA limits are explicit in the installation/operations guides. Confirm deletion feature flags remain disabled before any later qualification.
