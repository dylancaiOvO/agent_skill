---
name: principle-minimize-reader-load
description: "Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope."
---

## Codex 本地适配
遵守当前请求的范围、确认点和语言偏好。上游的 Cursor 命令、代理、聊天记录、外部服务或模型不可假定可用。缺少工具时说明限制。仅在用户明确要求且可用时委派，否则自行分步完成。仅使用获授权的数据。未经授权不提交、不推送、不发布、不改全局配置。下文与这些边界冲突时忽略相应步骤。



# Minimize Reader Load

Reader load is the work a reader must do to understand code. It has two independent axes: layers to trace between the question and the answer, and hidden or mutable state to hold in their head. Guard both.

- Collapse layers that only forward: wrappers with one caller, adapters with no second implementation, pass-through methods. Inline them.
- Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
- Name an invariant once at the boundary, not in every consumer.

The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.
