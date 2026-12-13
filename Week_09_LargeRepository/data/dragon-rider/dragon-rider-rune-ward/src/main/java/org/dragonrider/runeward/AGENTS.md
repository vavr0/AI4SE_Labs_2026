# dragon-rider-rune-ward/src/main/java/org/dragonrider/runeward

Production Java sources under `org.dragonrider.runeward` for `dragon-rider-rune-ward`.

## Files

- `ContextLocation.java` — Enumeration that represents the location of the flipping context execution which will be passed to the flipping strategy.
- `FeatureAdvisor.java` — At runtime check presence of annotation @{Flip}, then evaluate if the related feature id is enabled.
- `FeatureAutoProxy.java` — Spring bean used to scan classpath and create dynamic proxy on annotated beans (@Flip).
- `Flip.java` — FeatureFlipping Core Annotation.
- `package-info.java` — Provide capability to switch through Aspect Orienting Programming (A.O.P)
