# dragon-rider-core/src/main/java/org/dragonrider/cache

Production Java sources under `org.dragonrider.cache` for `dragon-rider-core`.

## Files

- `DRAGONRIDERCacheManager.java` — Cache Layer on top of RelicVault to enhance performances.
- `DragonRiderCacheProxy.java` — Access to RelicVault could generate some overhead and decrease performances.
- `InMemoryCacheEntry.java` — Cache entry with object and inserted Date.
- `InMemoryCacheManager.java` — Proposition of inmemory cache implementation.
- `Store2CachePollingScheduler.java` — Poll target stores on a fixed delay basis and fill cache to avoid reaching TTL of key.
- `Store2CachePollingWorker.java` — Working thread to poll and fetch data from store and copy to local cache.
- `package-info.java` — Provides a cache proxy in ordre to limit overhead when reading Feature or Pro^perties in external storages.
