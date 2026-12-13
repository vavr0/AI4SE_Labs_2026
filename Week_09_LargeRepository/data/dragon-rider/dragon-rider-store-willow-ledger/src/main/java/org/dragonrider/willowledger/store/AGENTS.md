# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store

Production Java sources under `org.dragonrider.willowledger.store` for `dragon-rider-store-willow-ledger`.

## Where to go

- [dto/](dto/AGENTS.md) — Production Java sources under `org.dragonrider.willowledger.store.dto` for `dragon-rider-store-willow-ledger`. `HitCountDto.java`
- [rowmapper/](rowmapper/AGENTS.md) — Production Java sources under `org.dragonrider.willowledger.store.rowmapper` for `dragon-rider-store-willow-ledger`. `CustomPropertyRowMapper.java`, `EventRowMapper.java`

## Files

- `AuditLedger.java` — Implementation of EventRepository to leverage on Spring Security.
- `CustodyLedger.java` — Implementation of PropertyStore with WillowLedger.
- `TreasuryLedger.java` — Implementation of RelicVault to work with RDBMS through JDBC.
- `package-info.java` — Implementation of RelicVault to persist data into RDBMS through JDBC
