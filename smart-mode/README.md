# Smart Mode 2.0

Smart Mode 根据任务选用技能并检查结果。包内含 58 个 pstack 适配技能及相关资料。适配来源见 [pstack 来源与许可](references/pstack/SOURCE.md)。

## 使用

把整个 `smart-mode` 目录复制到 Codex 项目的 `.agents/skills/`，保留子目录结构。用 `$smart-mode` 手动调用，例如：

> $smart-mode 帮我给一个本地工具做开发计划，先列验收条件，等我确认。

Smart Mode 优先读取包内技能。选择表中标记 @ 的 `skill-creator`、`petatoRule` 和 `interview-me` 由环境按需提供。其他工具只在对应任务需要时检查可用性，例如 `statechart` 的模型检查工具。

可选的 `scripts/load.py` 用 Python 读取流程和技能正文。进入本目录运行 `python scripts/load.py design review reflect` 即可查看。也可直接读 [选择表](references/routes.md)。
