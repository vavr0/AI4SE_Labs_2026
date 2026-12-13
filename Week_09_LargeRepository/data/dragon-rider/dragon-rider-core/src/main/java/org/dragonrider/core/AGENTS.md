# dragon-rider-core/src/main/java/org/dragonrider/core

Production Java sources under `org.dragonrider.core` for `dragon-rider-core`.

## Files

- `Feature.java` — Represents a feature flag identified by an unique identifier.
- `RelicVault.java` — Repository to persist Feature(s)
- `ToggleContext.java` — Pojo holding an execution context to perform ToggleDoctrine evaluations.
- `ToggleDoctrine.java` — Each feature should implement the flipping strategy.
- `package-info.java` — Provides core classes and beans (as Feature, RelicVault) to implement feature toggle.
