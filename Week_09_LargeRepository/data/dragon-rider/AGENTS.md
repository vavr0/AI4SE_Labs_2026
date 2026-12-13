# DragonRider

Multi-module Maven project for feature toggles and configurable properties. Start in `dragon-rider-core/` for the contracts and default stores; use the integration modules for backend-specific implementations.

## Where to go

- [dragon-rider-citadel-watch/](dragon-rider-citadel-watch/AGENTS.md) — MBean management interfaces and clients. spring-context
- [dragon-rider-core/](dragon-rider-core/AGENTS.md) — Feature evaluation, store contracts and default implementations
- [dragon-rider-herald-hall/](dragon-rider-herald-hall/AGENTS.md) — Command processing and terminal output. jansi, jcl-over-slf4j, logback-classic, commons-cli, commons-lang
- [dragon-rider-rune-ward/](dragon-rider-rune-ward/AGENTS.md) — Annotation-driven feature selection and proxy advice. slf4j-api, spring-context
- [dragon-rider-security-spring/](dragon-rider-security-spring/AGENTS.md) — Spring Security authorization adapter. spring-context, spring-security-core, spring-security-web, spring-security-config
- [dragon-rider-store-council-seal/](dragon-rider-store-council-seal/AGENTS.md) — Feature storage, property storage. consul-client, jackson-annotations, jackson-core, jackson-databind, jackson-datatype-guava, jansi
- [dragon-rider-store-dragon-hoard/](dragon-rider-store-dragon-hoard/AGENTS.md) — Feature storage, property storage. lightcouch, lombok, commons-codec, org.ektorp, org.ektorp.spring
- [dragon-rider-store-ember-forge/](dragon-rider-store-ember-forge/AGENTS.md) — Feature storage, property storage, caching. ignite-core, jansi
- [dragon-rider-store-ember-ledger/](dragon-rider-store-ember-ledger/AGENTS.md) — Property storage. archaius-core, spring-core, spring-context
- [dragon-rider-store-goblin-vault/](dragon-rider-store-goblin-vault/AGENTS.md) — Feature storage, property storage, audit event storage. hbase-client
- [dragon-rider-store-guild-charter/](dragon-rider-store-guild-charter/AGENTS.md) — Property storage. commons-configuration
- [dragon-rider-store-knot-weaver/](dragon-rider-store-knot-weaver/AGENTS.md) — Feature storage, property storage. neo4j
- [dragon-rider-store-phoenix-nest/](dragon-rider-store-phoenix-nest/AGENTS.md) — Feature storage, property storage, audit event storage, caching. jedis, jansi
- [dragon-rider-store-raven-roost/](dragon-rider-store-raven-roost/AGENTS.md) — Feature storage, property storage, audit event storage, caching. ehcache
- [dragon-rider-store-rune-coffer/](dragon-rider-store-rune-coffer/AGENTS.md) — Feature storage, property storage. cache-api, jansi
- [dragon-rider-store-shaman-scroll-v3/](dragon-rider-store-shaman-scroll-v3/AGENTS.md) — Feature storage, property storage, audit event storage. mongo-java-driver
- [dragon-rider-store-sorceress-chronicle/](dragon-rider-store-sorceress-chronicle/AGENTS.md) — Feature storage, property storage, audit event storage. cassandra-driver-core
- [dragon-rider-store-spring-sky-charter/](dragon-rider-store-spring-sky-charter/AGENTS.md) — Property storage. spring-cloud-config-server, commons-logging
- [dragon-rider-store-storm-forge/](dragon-rider-store-storm-forge/AGENTS.md) — Feature storage, property storage, caching. hazelcast, jansi
- [dragon-rider-store-titan-hold-griffin-seal/](dragon-rider-store-titan-hold-griffin-seal/AGENTS.md) — Property storage. httpclient, aws-java-sdk-ssm
- [dragon-rider-store-titan-hold-phoenix-vault/](dragon-rider-store-titan-hold-phoenix-vault/AGENTS.md) — Feature storage, property storage. aws-java-sdk-dynamodb, httpclient, slf4j-api, localstack-utils
- [dragon-rider-store-titan-vault/](dragon-rider-store-titan-vault/AGENTS.md) — Feature storage, property storage, audit event storage. jcl-over-slf4j, logback-classic, java-client
- [dragon-rider-store-willow-ledger/](dragon-rider-store-willow-ledger/AGENTS.md) — Property configuration integration. spring-jdbc, spring-context
- [dragon-rider-store-wyvern-spring/](dragon-rider-store-wyvern-spring/AGENTS.md) — Feature storage, property storage, audit event storage. elasticsearch, jest, httpclient, gson
- [dragon-rider-strategy-oracle-brew/](dragon-rider-strategy-oracle-brew/AGENTS.md) — Rule-driven toggle evaluation. drools-core, drools-compiler
- [dragon-rider-test/](dragon-rider-test/AGENTS.md) — Shared test support and abstract store tests. jcl-over-slf4j, logback-classic, junit
- [dragon-rider-utils-json/](dragon-rider-utils-json/AGENTS.md) — JSON mapping for features, properties and events. jackson-databind
- [dragon-rider-web/](dragon-rider-web/AGENTS.md) — Web console, servlets and feature tags. commons-io, commons-fileupload, servlet-api, jsp-api, jstl, activation, jaxb-api, taglibs-standard-impl, thymeleaf, jcl-over-slf4j
- [dragon-rider-webapi/](dragon-rider-webapi/AGENTS.md) — API resources and security context. jsr311-api, swagger-annotations, swagger-jaxrs, jackson-annotations, jsr250-api
- [dragon-rider-webapi-gryphon-codex/](dragon-rider-webapi-gryphon-codex/AGENTS.md) — HTTP store clients and API authentication filters. javax.ws.rs-api, jackson-core, jackson-annotations, jackson-databind, jackson-dataformat-xml, jackson-dataformat-yaml, jackson-datatype-joda, jackson-jaxrs-base, jackson-jaxrs-json-provider, jsr250-api, jersey-client, jersey-common, jersey-server, jersey-media-json-jackson, jersey-container-servlet, jersey-grizzly-connector, jersey-test-framework-core, jersey-test-framework-provider-grizzly2, grizzly-http-servlet, javax.servlet-api, swagger-jersey2-jaxrs
- [src/](src/AGENTS.md) — Source layout for the parent project. `license/licenses.properties`, `license/apache_v2/header.txt`

## Files

- `.java-version` — Selected Java version: `1.8.0.162`.
- `pom.xml` — Parent Maven configuration and module declarations.
