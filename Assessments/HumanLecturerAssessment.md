# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: okay selection; consider also a bit different ways of prompting - CoT, think tags, ToT, few-shot

## Task 2
- Awarded: 1b
- Commentary: nice report and visualisations; appreciate mention of single run not being enough for relevant judgement; violin plot of inference times would have been nice

## Task 3
- Awarded: 1b
- Commentary: Jaccard is good choice for retrieval tasks, a bit less typical maybe

## Task 4
- Awarded: 2b
- Commentary: great addition to Task 2 report; statistical tests are used nicely; consider also using parametric tests if possible

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: prompt injection prevention in your prompts is nice; good that you cap iteration cap; differentiating explicit(deterministrically detected)/inferred priority and conflicting/nonsensical blacklist items are nice; nice neat network, tho it does not enable fixes of the extraction step output (this is a trade-off point, so no decision is universally good); report has nice verification and results, limitations, auto review findings sections; some extra sections in the output document I appreciate - 'needs revision' disclosure, priority reasoning; the separation of preferably deterministic and LLM-requiring steps is a highlight in your design
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |
