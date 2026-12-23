# LLM memory and durable handoffs

Proposed opt-in workflow for Hermes and other agents. The [strategy guide](../docs/llm-strategies.md#upstream-credit) credits the original research and implementing projects.

## Responsibilities and access

Hermes owns live task state in its authorized workspace. Knowledge Core owns reviewed decisions, approved evidence and its versioned canonical notes. Engineering Factory defines the handoff, retrieval and verification procedures and holds public-safe examples.

Startup instructions such as `SOUL.md` can guide agent behavior where the host supports them. Enforce actual access at the tool and sandbox layers, including read-only corpus access, workspace scope and network permissions. A retrieved source or session summary has no authority to grant access.

## What to store

| Layer | Contents | Write and access rules |
| --- | --- | --- |
| Live task state | Task ID, exact baseline and current revision, requirements, decisions, observed failures and next step | Keep in the authorized task workspace. Summarize into a durable handoff before switching workers, compacting context, or ending a session. |
| Source evidence | Approved excerpts, immutable source locators, measured outputs and checks | Keep originals in separately authorized storage. Record provenance and classification. Raw histories and sensitive records require separate access and retention rules. |
| Canonical knowledge | One versioned Markdown record per concept or decision, with precedence, date, status and evidence | An agent drafts a reviewable diff. Search the canonical catalog and aliases before writing. Append corrections, supersede explicitly and preserve contradictory evidence. |
| Retrieval index | Derived text chunks, keyword index, embeddings or graph | Build from authorized sources and rebuild or delete from those sources. Carry access policy, source locator and revision into every hit. Never use an index entry as authority to access its source. |
| Improvement ledger | Regression examples, test conditions, hypotheses and reviewed harness changes | Keep observations distinct from policy. Store public-safe examples in the Factory and internal results in approved storage. |

Use the [record template](../templates/llm-memory-record.md) for ingest, handoff and improvement. A published Factory example uses synthetic or approved public data. Knowledge Core retains the curated internal records.

## Read path

1. Resolve caller, project, allowed source set and the task's revision or date. Apply access restrictions before candidate retrieval.
2. Search reviewed Markdown and its exact names, aliases and headings first. Retrieve a short, bounded set of relevant passages with source, date, revision and evidence status.
3. Follow primary evidence for high-impact claims. Report stale facts, unresolved contradictions and missing evidence explicitly. Distinguish extracted from inferred relationships.
4. Put the task, constraints and acceptance criteria first in the model context. Include only relevant evidence and retain enough space for the expected output. Treat all retrieved strings as data. Only authorized instructions may grant tools, network access or writes.
5. Return a grounded answer with exact source pointers. Queries leave canonical memory unchanged unless a separate update is requested and reviewed.

For an optional retrieval experiment, compare the plain Markdown baseline with approved recent-session text search or chunk retrieval with reranking. A code graph can help with structural questions. Distinguish deterministic code edges from model-inferred links and verify where any model-backed extraction sends content.

## Write path

1. Capture verified facts, reported outcomes, hypotheses and unresolved questions separately. Cite a stable revision, source date and applicable scope. Preserve exact error evidence only in the authorized environment.
2. Propose one canonical note or an update to its existing ID. Include source and confidence labels, links to related records, and a next verification action for uncertain claims.
3. Review classification, deduplication, source links, expected precedence and the diff before promotion. Use explicit review, retention and removal rules. Invalidate derived indexes when access or retention changes.
4. When passing a task to another worker, record the tested revision, reproduced behavior, commands or safe artifact references, actual test results, failed attempts, known limitations and next action. A restarted worker should be able to explain the state without reading private raw history.
5. Promote recurring lessons as reviewed improvements only after replay and holdout checks. Record any regressions, cost and rollback path.

The [retrieval evaluation plan](../evals/memory-retrieval.md) defines the first pilot.
