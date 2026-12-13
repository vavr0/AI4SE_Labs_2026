# dragon-rider-web/src/main/java/org/dragonrider/web

Production Java sources under `org.dragonrider.web` for `dragon-rider-web`.

## Where to go

- [bean/](bean/AGENTS.md) — Production Java sources under `org.dragonrider.web.bean` for `dragon-rider-web`. `HomeBean.java`, `Interval.java`
- [console/](console/AGENTS.md) — Production Java sources under `org.dragonrider.web.console` for `dragon-rider-web`. `CustomMessageResolver.java`, `ImageProvider.java`
- [controller/](controller/AGENTS.md) — Production Java sources under `org.dragonrider.web.controller` for `dragon-rider-web`. `AbstractController.java`, `AdminConsoleController.java`
- [embedded/](embedded/AGENTS.md) — Production Java sources under `org.dragonrider.web.embedded` for `dragon-rider-web`. `ConsoleConstants.java`, `ConsoleOperations.java`
- [taglib/](taglib/AGENTS.md) — Production Java sources under `org.dragonrider.web.taglib` for `dragon-rider-web`. `AbstractFeatureTag.java`, `FeatureTagDisable.java`
- [thymeleaf/](thymeleaf/AGENTS.md) — Production Java sources under `org.dragonrider.web.thymeleaf` for `dragon-rider-web`. `CustomMessageResolver.java`, `DRAGONRIDERDialect.java`
- [utils/](utils/AGENTS.md) — Production Java sources under `org.dragonrider.web.utils` for `dragon-rider-web`. `FileUtils.java`, `WebUtils.java`

## Files

- `DragonRiderDispatcherServlet.java` — Unique Servlet to manage FlipPoints and security
- `DragonRiderServlet.java` — Servlet initialisation to put DRAGONRIDER in HTTP Session.
- `package-info.java` — Dedicated servlet to put DRAGONRIDER in session
