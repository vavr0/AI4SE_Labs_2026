# dragon-rider-core/src/main/java/org/dragonrider/store

Production Java sources under `org.dragonrider.store` for `dragon-rider-core`.

## Where to go

- [kv/](kv/AGENTS.md) — Production Java sources under `org.dragonrider.store.kv` for `dragon-rider-core`. `KeyValueDriver.java`, `KeyValueEventRepository.java`

## Files

- `AbstractRelicVault.java` — SuperClass for stores.
- `InMemoryRelicVault.java` — Storing states of feature inmemory with initial values.
- `JdbcEventMapper.java` — Map resultset into Event
- `JdbcFeatureMapper.java` — Map resultset into Feature
- `JdbcQueryBuilder.java` — Create JDBC queries for DRAGONRIDER with capabilities to
- `JdbcStoreConstants.java` — Specialization of a Feature store to add sql query.
- `RelicLedger.java` — Implementation of RelicVault to work with RDBMS through JDBC.
- `package-info.java` — Provides default stores to persist features (InMemory and JDBC).
