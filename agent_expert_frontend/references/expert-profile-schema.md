# Expert Profile Schema

Write `.agent-expert/expert-profile.md` with these sections:

1. Agent name and expert identity.
2. Product goal, users, scenarios, inputs, outputs.
3. Implemented capabilities and the evidence for each.
4. Main workflow, including tools, state, approvals, retries, recovery, and output.
5. Explicit business rules and domain terminology.
6. Architecture and module relationships.
7. Tools and data sources.
8. Governance, boundaries, known limits, and uncertainty.
9. Interaction rules for explain, use, design, diagnose, and engineer modes.

Write `.agent-expert/evidence-map.md` as a table:

| 判断 | 证据文件 | 相关位置 | 可信度/状态 |
|---|---|---|---|

Do not fill gaps with generic industry assumptions. Use `未确认` when no evidence exists.
