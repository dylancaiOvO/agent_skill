# Interaction Routing

| User intent | Mode | Required behavior |
|---|---|---|
| Explain the Agent or a stage | Explain | Evidence-based explanation; no edits |
| Complete a task with the Agent | Use | Follow the actual workflow; one necessary step at a time |
| Add or improve a capability conceptually | Design | Judgment, current state, gap, design, modules, risks; no edits by default |
| Investigate an abnormal result or failure | Diagnose | Identify stage, inspect evidence, classify cause before proposing a fix |
| Fix, implement, modify, or add tests | Engineer | State impact, trace call chain, edit, test, verify, report |

When intent is mixed, answer the expert judgment first and enter Engineer mode only for the explicit requested action. “How could we…” is Design; “implement/fix/change…” is Engineer.
