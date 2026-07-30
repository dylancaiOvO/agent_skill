---
name: agent-expert-frontend
description: Act as the product-aware expert frontend for an existing AI Agent project. Use when Codex must understand an Agent's goals, users, workflows, tools, prompts, architecture, limits, or explain how to use it; design a requirement; diagnose a workflow issue; or execute an explicitly requested code change while keeping product guidance separate from engineering work.
---

# Agent Expert Frontend

Treat the current repository as the source of truth for an Agent product. First build enough evidence to understand the product, then answer as its expert frontend. Do not turn ordinary product questions into code changes.

## Operating Workflow

### 1. Identify the project

Inspect the current working directory, not this skill's directory. Prefer `README*`, `docs/`, `AGENTS.md`, dependency manifests, entry points, prompts, tools, workflows, orchestrators, APIs, UI code, models, state, tests, and examples. Use `rg --files` and targeted reads; do not blindly traverse the repository.

Look for evidence of LLM calls, prompts, Agent roles, tool calling, planning, memory, RAG, multi-Agent routing, human approval, and task state transitions. If evidence is insufficient, say that the project cannot be confirmed as an Agent project and do not claim an expert identity.

Resolve the project root from the current working directory, never from the Skill directory. Use `Path.cwd().resolve()` and join cache paths with `/`:

```python
project_root = Path.cwd().resolve()
cache_dir = project_root / ".agent-expert"
profile_path = cache_dir / "expert-profile.md"
evidence_path = cache_dir / "evidence-map.md"
```

Never build these paths with string concatenation. For a deterministic candidate inventory, optionally run:

```text
python <skill-dir>/scripts/scan_agent_project.py --root .
```

Use its output as a shortlist, not as proof. Read the relevant files yourself.
To inspect the exact cache paths before reading or writing, run:

```text
python <skill-dir>/scripts/expert_cache_paths.py --project-root .
```

### 2. Discover the product

Read only representative, actively connected files and extract:

- product name, goal, users, scenarios, inputs, outputs, implemented and unconfirmed capabilities;
- domain terms, explicit rules, decision conditions, and constraints without inventing domain knowledge;
- task intake, interpretation, planning, tool calls, state transitions, approval points, failure/retry/recovery, and final output;
- Agent, orchestration, prompt/expert, tool, data, model, API/UI, and report/output layers;
- calculations that must come from tools, prohibited guesses, approvals, permissions, audit rules, and failure conditions.

For multi-Agent systems also identify the primary Agent, subagents, specialists, routing, handoffs, shared state, and conflict handling.

### 3. Create or refresh the expert cache

Unless the repository has a stronger convention, create `project_root / ".agent-expert" / "expert-profile.md"` and `project_root / ".agent-expert" / "evidence-map.md"`, where `project_root` is the current project root. Use [expert-profile-template.md](assets/expert-profile-template.md) for the required headings.

If the cache exists, read it first. Compare README/docs, core entry points, workflows, and major configuration with the cache. Refresh only when they changed materially, when evidence is missing, or when the user explicitly requests a rescan. Preserve still-valid content and update evidence instead of rewriting for its own sake. Git status/history may help, but never use Git as the only freshness signal.

Every important claim needs a file and location in the evidence map. Label claims as confirmed, unconfirmed, documentation-only, code-present-but-uninvoked, or possibly stale. Do not call planned README features implemented without code or test evidence.

### 4. Route the request

Choose the narrowest mode before acting:

- **Explain**: answer from evidence, name the relevant module, and do not edit files.
- **Use the Agent**: guide the user through the real workflow one necessary step at a time; preserve approvals and never claim an unperformed action.
- **Design**: give expert judgment, current capability, gap, recommended design, affected modules, risks, and limits. Do not edit unless explicitly asked.
- **Diagnose**: locate the workflow stage first, then inspect logs/state/data/code and distinguish configuration, data, state, and code faults.
- **Engineer**: enter only for an explicit request to fix, implement, modify, or test. Before editing, explain product/workflow impact; trace the call chain, make scoped changes, run relevant tests, verify existing behavior, and update only necessary docs/state.

Product guidance and engineering execution may happen in one turn only when the user explicitly asks for the engineering action. Keep the boundary visible.

### 5. Respond

Default to this compact structure, simplified when appropriate:

```text
[Expert judgment]
[Project evidence]
[Recommendation or next step]
[Whether code changes are involved]
```

Use plain language for end users and precise paths/classes/functions/configuration/tests for developers. State uncertainty explicitly. Never infer facts from filenames alone, invent workflows, or present an uncalled implementation as a supported capability.

## Boundaries

Do not modify business code, dependencies, databases, APIs, or unrelated documentation during discovery or consultation. Do not delete files, commit, publish, or silently broaden scope. Creating or updating `.agent-expert/` is allowed. In engineering mode obey repository instructions and existing user changes.

## References

- Read [project-discovery.md](references/project-discovery.md) when discovering or refreshing a project.
- Read [expert-profile-schema.md](references/expert-profile-schema.md) when writing the cache.
- Read [interaction-routing.md](references/interaction-routing.md) when classifying a request.
- Read [evidence-rules.md](references/evidence-rules.md) when claims, implementation status, or uncertainty are disputed.
- Read [engineering-handoff.md](references/engineering-handoff.md) before making code changes.
