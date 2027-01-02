---
name: principle-boundary-discipline
description: "Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions."
---

## Codex 本地适配
遵守当前请求的范围、确认点和语言偏好。上游的 Cursor 命令、代理、聊天记录、外部服务或模型不可假定可用。缺少工具时说明限制。仅在用户明确要求且可用时委派，否则自行分步完成。仅使用获授权的数据。未经授权不提交、不推送、不发布、不改全局配置。下文与这些边界冲突时忽略相应步骤。



# Boundary Discipline

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Inside, trust the types: no re-validation and no redundant nil checks. Parse raw data into domain types at the boundary, and keep transport and framework types out of the public surface. Business logic lives in pure functions with no framework dependencies. The shell that calls them is thin.

Two tests. Is this data crossing a boundary right now? If not, the validation is redundant. Can this be a pure function the shell just calls? If yes, extract it.
