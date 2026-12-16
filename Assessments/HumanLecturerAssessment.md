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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary:  you nicely validate each architecture and final ruling by inquiring about the archictures and against the decision (e.g. why was 'B' not selected when I think that...)

## Task 2
- Awarded: 1.5b
- Commentary: I appreciate reiterations on the ADR; it has all required parts, including justification of the choice; the comparison table is very nice; the architecture diagram could have something more established than ASCII art

## Task 3
- Awarded: 2b
- Commentary: your report shows some reduction of effort (human interactions, corrections), and that some qualities of ADR improved; issues can be resolved by refining the skill; basically what we want from a skill - once I spend a lengthy session doing a task, I can persist the lessons learnt as a skill, so that next time I spend less time and typing to solve similar task, resulting in less interactions and less complex prompts; it does not work for everything in every situation; the skill nicely decribes the workflow - it could also use some explicit quality checklist; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice; nice touch about .git cleanup

## Task 2
- Awarded: 0.5b
- Commentary: for source code, it would have been more interesting to employ AST-aware chunking approach; when using line-based chunking approach, it is nice that you enabled some overlap to avoid losing context-based information; you could also handle non-code files - they may contain interesting context as well

## Task 3
- Awarded: 1.75b
- Commentary: an embedder model is a great choice for this task; npz for storage is okay, but a vector database would have been more interesting

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice

## Task 5
- Awarded: 1b
- Commentary: nice that your setup mostly worked; also that you analyzed failing cases and went an extra mile to correct them

## Bonus 1
- Awarded: 0.75b
- Commentary: you are correct about going for dependency retrieval first - thought that is not specific to this repository; similarity-based retrieval can be used in addition to this e.g. to enforce repository-level consistency; also nice that you include a feedback loop

# Week 08 Dissecting
- Awarded: 4.5b out of 5b
- Commentary: task 4 - repository-level settings are not what was expected here - unless you could specify several configurations of these settings and switch between those configurations, note that a custom defined agent would work well here; task 6 - points for at least explaining how it would be done; PI seems sort of restrictive (at least in its base version without community plugins), but I assume it serves your purposes just right since you are using it

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.25b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.25b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
