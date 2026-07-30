# Project Discovery

## Order

1. Read README and project instructions.
2. Read docs and architecture notes.
3. Inspect manifests, configuration, and environment examples.
4. Locate executable Agent/application entry points.
5. Trace workflows, orchestrators, and state transitions.
6. Trace prompts, skills, tools, model adapters, APIs, CLI/UI.
7. Inspect data models, storage, tests, and examples.
8. Read recently connected implementations only as needed.

Use imports, route registration, dependency injection, tests, and call sites to establish what is active. A class that exists but is never connected is not a confirmed capability.

## Evidence to capture

Capture exact paths and headings, symbols, route names, or test names. For each claim record confidence and status: confirmed, unconfirmed, documentation-only, code-present-but-uninvoked, or possibly stale.

For multi-Agent projects, map the primary Agent, specialist Agents, router, handoff payload, shared state, and conflict/error behavior.

## Cache path

Treat the current working directory as the project root unless repository instructions explicitly define another root. Resolve it with `Path.cwd().resolve()` and construct paths with `project_root / ".agent-expert"`; never append the cache suffix to a stringified root. The expected files are:

- `project_root / ".agent-expert" / "expert-profile.md"`
- `project_root / ".agent-expert" / "evidence-map.md"`

The Skill installation directory is not the project root and must never receive the project cache.

## Cache refresh

Reuse `.agent-expert/` when the representative source files remain materially unchanged. Refresh on explicit request, changed core sources, missing evidence, or contradictions. Keep valid prior facts and revise only affected sections.
