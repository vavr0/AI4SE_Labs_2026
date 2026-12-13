# dragon-rider-core/src/test/java/org/dragonrider/test/store

Test Java sources under `org.dragonrider.test.store` for `dragon-rider-core`.

## Files

- `CoreRelicVaultTestSupport.java` — For different store.
- `InMemoryRelicVaultTest.java` — All TEST LOGIC is in super class to be processed on EACH STORE.
- `JdbcFeatureDataSourceTest.java` — This test is meant to access a Jfeature store in 'pure' JDBC.
- `RelicLedgerCoreTest.java` — `initStore()`, `setUp()`, `tearDown()`
- `RelicLedgerErrorTest.java` — `testExecuteUpdate()`, `testgetiStableExist()`, `testJdbcUtilCloseStatement()`
- `RelicLedgerPrefixTest.java` — `initStore()`, `setUp()`, `tearDown()`
- `RelicLedgerSchemaTest.java` — Check DB and create Schema.
- `RelicLedgerTestInvalidData.java` — This test is meant to access a Jfeature store in 'pure' JDBC.
- `RelicLedgerXmlTest.java` — `initStore()`, `tearDown()`
