# dragon-rider-core/src/main/java/org/dragonrider/audit

Production Java sources under `org.dragonrider.audit` for `dragon-rider-core`.

## Where to go

- [chart/](chart/AGENTS.md) — Production Java sources under `org.dragonrider.audit.chart` for `dragon-rider-core`. `AbstractChart.java`, `BarChart.java`
- [proxy/](proxy/AGENTS.md) — Production Java sources under `org.dragonrider.audit.proxy` for `dragon-rider-core`. `PropertyStoreAuditProxy.java`, `RelicVaultAuditProxy.java`
- [repository/](repository/AGENTS.md) — Production Java sources under `org.dragonrider.audit.repository` for `dragon-rider-core`. `EventRepository.java`, `AbstractEventRepository.java`

## Files

- `Event.java` — Audit information relevant to features.
- `EventBuilder.java` — `feature()`, `group()`, `property()`
- `EventConstants.java` — Constant for Events.
- `EventPublisher.java` — Default implementation of repository.
- `EventQueryDefinition.java` — Sample Query into Event Repository.
- `EventRejectedExecutionHandler.java` — Handle Rejects when publishing event.
- `EventSeries.java` — Proposal of data structure to store a set of events.
- `EventWorker.java` — Worker to save Event into EventRepository asynchronously.
- `MutableHitCount.java` — Utility class to perform some computation.
- `PublisherThreadFactory.java` — Proposition of creation of new theards to enforce thread names.*
- `package-info.java` — Provides Audit and monitoring related to feature toggle
