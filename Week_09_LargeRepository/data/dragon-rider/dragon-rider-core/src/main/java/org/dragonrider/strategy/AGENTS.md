# dragon-rider-core/src/main/java/org/dragonrider/strategy

Production Java sources under `org.dragonrider.strategy` for `dragon-rider-core`.

## Where to go

- [el/](el/AGENTS.md) — Production Java sources under `org.dragonrider.strategy.el` for `dragon-rider-core`. `ExpressionFlipStrategy.java`, `ExpressionNode.java`
- [time/](time/AGENTS.md) — Production Java sources under `org.dragonrider.strategy.time` for `dragon-rider-core`. `HourInterval.java`, `OfficeHourStrategy.java`

## Files

- `BlackListStrategy.java` — BLOCK acces for defined list of Clients.
- `ClientFilterStrategy.java` — This strategy will check hostName and flipped only if it's contained in expected list.
- `DarkLaunchStrategy.java` — The Dark Launch devops pattern is the capacity for a system to enable a new feature for a subset of incoming requests and measure if the new feature introduce some overhead.
- `PonderationStrategy.java` — This strategy will flip feature as soon as the release date is reached.
- `RevolvingDoctrine.java` — Super class for ToggleDoctrine implementation with utilities.
- `ServerFilterStrategy.java` — This strategy will check hostName and flipped only if it's contained in expected list.
- `WhiteListStrategy.java` — OPEN ACCES to listed client hostname.
- `package-info.java` — Provides ad-hoc flipping strategies for business and infrastructure Toggles.
