# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The submission implements a five-node LangGraph pipeline (load → extract → refine → review → render) with three distinct LLM-invoking nodes on allowed models (gpt-5.6-luna, gpt-6-luna, gpt-5.4-nano), two deterministic Python nodes, and a bounded review-to-refine feedback loop capped at two revisions. All 5 ANS and all 9 OS requirements are met: the output document carries unique REQ-001–REQ-074 IDs, paragraph explanations, per-requirement source tracing, an explained priority scale with Explicit/Inferred bases, a dedicated blacklist section, and completeness safeguards (candidate accounting plus provisional retention of unmapped candidates). Notable strengths are prompt-injection defenses, deterministic ID/filename attachment, and honest reporting (final review status is disclosed as "Needs attention" rather than forced approval); the main gaps are some overlapping report requirements and an empty blacklist in this run, both acknowledged by the report.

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

### Evidence for each met requirement

<!-- For every met requirement, provide:
     **ANSx / OSx** - <file:line> — <symbol/function/field/prompt-line> — <one sentence explaining why this satisfies the requirement>
     Leave COMMENTARY blank in the table for met rows; only fill COMMENTARY for rows that are NOT met.
-->

- **ANS1** - `Week_04_Requirements/Task_1/requirements_agent.py:168,218,322` — `extract_candidates`, `refine_candidates`, `review_requirements` — Three separate graph nodes each call the OpenAI API (`client.responses.parse`) and are registered as graph nodes at lines 426–428.
- **ANS2** - `Week_04_Requirements/Task_1/requirements_agent.py:137,367` — `load_documents`, `render_document` — Two pure-Python nodes (directory reading with `rglob`, deterministic Markdown rendering with `REQ-{n:03d}` IDs) perform no LLM calls; they are registered at lines 425 and 429.
- **ANS3** - `Week_04_Requirements/Task_1/requirements_agent.py:360-364,434-438` — `route_after_review` + `graph.add_conditional_edges` — When the review is not approved and `revision_count < MAX_REVISIONS` (2, line 38), the conditional edge routes back to `refine_candidates`, forming a real feedback loop with the previous draft and review feedback injected (lines 241–247).
- **ANS4** - `Week_04_Requirements/Task_1/requirements_agent.py:16,251,327` — `EXTRACTION_MODEL="gpt-5.6-luna"`, model `"gpt-6-luna"` (refine), model `"gpt-5.4-nano"` (review) — Three distinct models from the assignment's allowed list are used by the three LLM nodes.
- **ANS5** - `Week_04_Requirements/Task_1/requirements_agent.py:11,424-440` — `from langgraph.graph import END, START, StateGraph`; `StateGraph(RefinementState)` … `graph.compile()` — The network is built and executed with Python's LangGraph framework (`build_graph(...).invoke(...)` at line 467).
- **OS1** - `Week_04_Requirements/Task_1/requirements_agent.py:367-408` — `render_document` → `requirements_markdown` (written to `requirements.md`, line 470-471) — The pipeline emits one structured Markdown document containing priority scale, requirements, blacklist, review notes, and input-document sections, as confirmed by `requirements.md` (lines 1–632).
- **OS2** - `Week_04_Requirements/Task_1/requirements_agent.py:380-383` — `f"### REQ-{number:03d} — {requirement['name']}"` — IDs are assigned deterministically and sequentially in Python; `requirements.md` contains unique IDs REQ-001 through REQ-074 (and BL-IDs at lines 393–395).
- **OS3** - `Week_04_Requirements/Task_1/requirements_agent.py:41,62` — `REFINEMENT_PROMPT` ("Merge semantic duplicates without losing capabilities…") and `REVIEW_PROMPT` ("Check omissions, semantic duplicates…") — Duplicate handling is explicitly required of the refiner and independently checked by the reviewer; the output shows no fully duplicated requirements (overlaps such as REQ-043/REQ-073 are distinct framings with distinct sources).
- **OS4** - `Week_04_Requirements/Task_1/requirements_agent.py:282,381,387` — `fields["source_ids"] = sorted({by_id[cid]["source_id"] …})` then `f"**Sources:** {sources}"` — Python attaches real source filenames through merging (models cannot invent them), and every requirement in `requirements.md` lists its source documents (e.g. lines 21, 29, 405).
- **OS5** - `Week_04_Requirements/Task_1/requirements_agent.py:79-90,22-23,41,383-384` — Pydantic fields `name`/`explanation`; prompts require "a short name and a paragraph explanation"; rendered as `### REQ-nnn — <name>` followed by the paragraph — Each requirement in `requirements.md` has a descriptive heading and a paragraph-long explanation (e.g. REQ-001, lines 15–21).
- **OS6** - `Week_04_Requirements/Task_1/requirements_agent.py:31-35,253-254,376-378,385-386` — `PRIORITY_SCALE` dict, appended to the refinement prompt, rendered as `## Priority scale` plus per-requirement `**Priority:** … (Explicit/Inferred)` and `**Priority reason:** …` — `requirements.md` explains the High/Medium/Low scale (lines 7–11) and gives every requirement a priority with basis and reason.
- **OS7** - `Week_04_Requirements/Task_1/requirements_agent.py:42,63` — `REFINEMENT_PROMPT` ("Use consistent vocabulary…") and `REVIEW_PROMPT` (checks "inconsistent vocabulary… contradictions") — Consistency and non-contradiction are enforced by the refiner and audited by the reviewer; the output uses uniform terminology and preserves unresolved alternatives (e.g. REQ-025, REQ-028) instead of asserting conflicting decisions.
- **OS8** - `Week_04_Requirements/Task_1/requirements_agent.py:143-165,44,302-312,62` — recursive loader over all `.txt`/`.eml`; "Account for every input candidate_id in retained requirements or the blacklist"; unmapped candidates retained as provisional requirements with warnings; reviewer checks "omissions" — Every document is extracted, every candidate is accounted for (or provably retained), and `report.md` states per-requirement citations cover all 20 input documents.
- **OS9** - `Week_04_Requirements/Task_1/requirements_agent.py:97-100,51-52,392-401` — `RejectedCandidate` schema with `reason_type: Literal["conflicting","nonsensical"]` and `reason`; prompt limits blacklisting to conflicting/nonsensical candidates with source-backed reasons; rendered as a `## Blacklist` section with `BL-nnn`, reason type, reason, and source — The output document contains the dedicated blacklist section (`requirements.md` lines 607–609; "No requirements were discarded" because this run discarded nothing), with the recording mechanism fully implemented.
