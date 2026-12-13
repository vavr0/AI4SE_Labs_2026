# Week 09 — Comparing four ways to answer repository questions

| Setup | Q1: Spring injection | Q2: Per-app flag | Q3: Console CSS | Q4: Database tables | Total |
|---|---:|---:|---:|---:|---:|
| Baseline | 8 | 9 | 7 | 10 | 34/40 |
| Rude feedback | 9 | 6 | 8 | 10 | 33/40 |
| Hierarchical `AGENTS.md` | 9 | 9 | 7 | 10 | **35/40** |
| `AGENTS.md` + grep | 8 | 8 | 8 | 10 | 34/40 |

**The hierarchical `AGENTS.md` setup scored highest, by one point.** On Q1 it fixed the existing provider rather than replacing the servlet. On Q2 it kept one shared feature and showed how to enable it for one application but not the other. The rude-feedback answer to Q2 also produced independent behavior, but its main proposal separated all feature tables to solve a problem with one flag.

The guides did not win every question. On Q3, the grep answer started with the clipped table in the browser to identify which stylesheet was actually loaded. That was more useful than starting with a text-wrapping rule when the cause of clipping was unknown. All four setups earned full marks on Q4: each showed the single call that creates tables in all three stores.

The baseline used the fewest tokens (132,203). Rude feedback had the shortest measured inference time (71.975 s) but the lowest score. It also inherited the baseline conversation. With four questions and one run per setup, these results describe this exercise; they do not establish that tone or guides caused the differences.

[Individual ratings and reasons](ratings.json) · [Answers and measurements](results.json)
