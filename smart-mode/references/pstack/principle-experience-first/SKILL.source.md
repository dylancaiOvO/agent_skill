---
name: principle-experience-first
description: "Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones."
---

## Codex 本地适配
遵守当前请求的范围、确认点和语言偏好。上游的 Cursor 命令、代理、聊天记录、外部服务或模型不可假定可用。缺少工具时说明限制。仅在用户明确要求且可用时委派，否则自行分步完成。仅使用获授权的数据。未经授权不提交、不推送、不发布、不改全局配置。下文与这些边界冲突时忽略相应步骤。



# Experience First

When implementation convenience conflicts with user delight, choose delight.

- Every feature, control, and option must be justified
- Ship less, ship better (polished experience with three features beats rough one with ten)
- Prototype before committing (design decisions are cheaper in throwaway HTML than production code)
- Get the details right (transitions, alignment, spacing, feedback, error states)
- Tighten the core loop (every feature should serve the central workflow or get out of the way)

The user is whoever consumes the work. For a UI that is the end user. For a library or an internal API it is the colleague who imports it. The engineer who maintains the code next is a user too. Weigh their experience the same way, and explain impact from their perspective.

Foundations should serve the experience. Foundational thinking governs the *sequence* of work. This principle governs the *target*.
