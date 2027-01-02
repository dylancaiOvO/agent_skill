---
name: principle-subtract-before-you-add
description: "Apply when sequencing an addition, refactor, or rewrite. Remove dead code, redundant validators, and stub references first, then build on the simpler base."
---

## Codex 本地适配
遵守当前请求的范围、确认点和语言偏好。上游的 Cursor 命令、代理、聊天记录、外部服务或模型不可假定可用。缺少工具时说明限制。仅在用户明确要求且可用时委派，否则自行分步完成。仅使用获授权的数据。未经授权不提交、不推送、不发布、不改全局配置。下文与这些边界冲突时忽略相应步骤。



# Subtract Before You Add

When evolving a system, remove complexity first, then build. Default to subtraction.

Make simplification a continual investment. Leave the design slightly simpler and more capable behind the same or smaller surface than you found it.

- Sequence removal before construction
- Cut before you polish (get to the minimum before investing in quality)
- Design for observed usage, not speculative edge cases
- No speculative validators, parsers, or guards beyond what the spec demands
- Simplify prompts (remove redundant instructions, excessive templates)
- When a reference has no novel content, delete it rather than leaving a stub
