# dragon-rider-core/src/main/java/org/dragonrider/strategy/el

Production Java sources under `org.dragonrider.strategy.el` for `dragon-rider-core`.

## Files

- `ExpressionFlipStrategy.java` — Allow to parse target expression.
- `ExpressionNode.java` — Storage of an node in expression tree.
- `ExpressionOperator.java` — Enumeration to list operator handles by engine ExpressionParser.
- `ExpressionParser.java` — Syntax Parser for expression as ( (sampleA|sampleB) & (C|D|!B) & !(A|D) ) | ( (A&B&C)|(C&D)|(A|B&D) ) to be converted as : +------------ OR ---------------+ / \ +--------- AND ------+ +------ OR ----+ / | \ / | \ OR OR N
- `package-info.java` — Provides a flipping strategy with a expression language analyzer (Boole Algebra).
