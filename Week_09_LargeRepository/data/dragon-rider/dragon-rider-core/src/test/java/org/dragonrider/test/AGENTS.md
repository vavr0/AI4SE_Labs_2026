# dragon-rider-core/src/test/java/org/dragonrider/test

Test Java sources under `org.dragonrider.test` for `dragon-rider-core`.

## Where to go

- [audit/](audit/AGENTS.md) — Test Java sources under `org.dragonrider.test.audit` for `dragon-rider-core`. `PropertyStoreAuditProxyTest.java`, `RelicVaultAuditProxyTest.java`
- [cache/](cache/AGENTS.md) — Test Java sources under `org.dragonrider.test.cache` for `dragon-rider-core`. `CacheProxyTest.java`, `CacheProxyWithPollingTest.java`
- [parser/](parser/AGENTS.md) — Test Java sources under `org.dragonrider.test.parser` for `dragon-rider-core`. `FeatureXmlParserTest.java`, `ParameterUtilsTest.java`
- [property/](property/AGENTS.md) — Test Java sources under `org.dragonrider.test.property` for `dragon-rider-core`. `AbstractPropertyStoreJunitTest.java`, `CardinalPoint.java`
- [security/](security/AGENTS.md) — Test Java sources under `org.dragonrider.test.security` for `dragon-rider-core`. `AuthorizationManagementTest.java`
- [store/](store/AGENTS.md) — Test Java sources under `org.dragonrider.test.store` for `dragon-rider-core`. `CoreRelicVaultTestSupport.java`, `InMemoryRelicVaultTest.java`
- [strategy/](strategy/AGENTS.md) — Test Java sources under `org.dragonrider.test.strategy` for `dragon-rider-core`. `ClientFilterStrategyTest.java`, `OfficeHourStrategyTest.java`
- [utils/](utils/AGENTS.md) — Test Java sources under `org.dragonrider.test.utils` for `dragon-rider-core`. `ExceptionsTest.java`, `FeatureJsonMarshallTest.java`
- [web/](web/AGENTS.md) — Test Java sources under `org.dragonrider.test.web` for `dragon-rider-core`. `ApiConfigTest.java`, `package-info.java`

## Files

- `AbstractDragonRiderTest.java` — Abstract Internal Class to Test DRAGONRIDER.
- `AssertDragonRider.java` — Give utilities method for tests.
- `DefinedPermissionSecurityManager.java` — `getCurrentUserName()`
- `DragonRiderInitializationTest.java` — Test class for DragonRider initializations.
- `DragonRiderTest.java` — Test operations over DragonRider
- `DragonRider_autocreate_multithreaded_Test.java` — Test parallel operations with autocreate=true over DragonRider
- `FeatureTest.java` — Testing Bean Feature initialization.
- `TestConstantsDragonRider.java` — For coherence, each store implementation will be tested with same dataset.
