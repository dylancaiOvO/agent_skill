# 选择表

按目标和证据选择，避免只匹配字面词。先处理暂停、只读、仅计划等限制。续做先恢复再切换到具体任务。每行依次为代号、适用情形、技能和执行步骤。未加 @ 的名称默认指[包内 pstack 技能](pstack/SOURCE.md)，先读本表同目录下 `pstack/<技能名>/SKILL.source.md`。p/ 是 principle- 的名称缩写。@ 标记由当前环境按名称提供的可选技能。横线表示直接使用本行步骤。外部技能不可用时沿用本行步骤，并说明相关限制。

## 主要工作流程

|代号|触发条件|技能|操作与结束条件|
|---|---|---|---|
|investigation|只查原理或现状|how|从入口跟到用户可见结果，给出位置和证据。历史动机改选 rationale。|
|feature|新增或改变行为|p/sequence-verifiable-units|写出输入、预期结果和边界，按可验收的小步实施，每步先检查。跨模块加 design。|
|bug-fix|结果不符合预期|p/fix-root-causes|复现，追到首次偏离预期的位置，做最小修复，重跑原例和邻近案例。有便宜测试加 regression。|
|refactoring|行为不变地调整结构|p/subtract-before-you-add p/laziness-protocol|记录外部行为，查调用方，分批简化，每批对照基线，保留仍在使用的接口。|
|prototype|先试想法或交互|p/experience-first|选一个待验证的问题，小范围试做，观察结果，说明哪些部分不能直接上线。|
|visual-parity|复刻布局或排查视觉回归|-|固定数据、视口、字体和状态，分别截图并比较差异。没有基准图只说明观察到的效果。|
|perf-issue|一次性性能排查或修复|benchmark-checklist|固定输入与环境，采样基线，找瓶颈，改一处后重测并检查结果一致性。|
|hillclimb|连续优化单项指标|p/explain-the-number|先定目标、预算和不可退化项。每轮只改一个因素，重复测量并记录，达到目标、预算用尽或无改进时停。|
|runtime-forensics|运行中卡死、泄漏、空闲耗电|-|复现异常时段，采集最小对照样本，对齐时间线，用反例区分可能原因。诊断请求止于证据。|
|trace-forensics|已有 trace、日志或性能录制|-|先确认采样范围与单位，再追关键路径，给时间戳和缺失证据。无需重启线上进程。|
|multi-phase-plan|只做计划或分期设计|-|小项目直接列阶段、交付物和验收标准。涉及复杂的跨模块协调或阶段间依赖时，再加载本表 plan-dependencies 行。只要求计划时到此结束。|
|plan-dependencies|计划涉及复杂的跨模块协调或阶段间依赖|figure-it-out|列清依赖、每阶段交付物、通过条件、回退点和待决问题。只要求计划时到此结束。|
|eval|评估提示词、模型或技能|-|按[评估指南](eval.md)锁定案例、反例和标准，对比基线与候选，记录错误和未测样本。未做盲测就注明。|
|authoring-a-skill|新建或修订技能|@skill-creator|确认触发与排除情形，复用已有技能，验证格式、实际任务及误触发案例。|
|session-pickup|恢复上次工作|recall|只看获准的记录与当前文件，核对已完成项和未提交改动，找出下一步，随后切回主流程。|
|pause-safely|明确暂停或交接|ketchup|停止新动作，在对话中列已完成、未完成、验证结果和恢复操作。未经要求不写交接文件。|
|autonomous-run|明确要求持续执行到目标|show-me-your-work|确定终点和预算，分阶段记录证据。达到目标、遇权限边界或真实阻碍就停。仅在当前可执行时段工作。|
|opening-a-pr|明确要求开 PR|blast-radius|核对分支、差异、测试与敏感文件，写摘要。只要草稿就仅展示文本。创建后核对链接。|
|babysit|查看或跟进现有 PR|-|读当前提交上的检查、冲突和评审，区分等待、失败和待决项。按指定时限检查，默认只汇报。|
|autopilot-stack|处理相互依赖的 PR 且不合并|p/sequence-verifiable-units|画依赖顺序，从底层依次验证，变动后重查下游，报告每项状态，禁止合并。|
|autopilot-full|用户明确委托完整 PR 流程|blast-radius|分项核对变更、独立检查和审批，版本改变则重验。合并另核授权，不绕过保护，报告每项结果。|
|shipping|已确定内容的交付或发布|p/prove-it-works|核对目标、版本、检查结果和回退办法。交付可解压运行的包时，从干净目录解压最终包，按使用说明启动并验证一个核心操作。其他交付核验实际产物或发布状态。|
|worktree-cleanup|整理 Git 工作树|-|先看 git worktree list --porcelain、各目录状态及未合并提交。列出风险与可回收空间。仅处理已授权且确认安全的目标。|

## 按需补充或单独使用

|代号|触发条件|技能|操作与结束条件|
|---|---|---|---|
|tiny|明确的局部小改|-|只改必要位置，并走 verify，不强制做架构评审。|
|clarify|目标宽泛、验收不清|sharpen|提炼目标、原始材料、方法和可观察结果。只问会改变方案的问题。要完成任务时澄清后继续。|
|interview|用户要访谈生成提示词|@interview-me|逐题询问，交付提示词，不执行其中任务。|
|confirm|用户要确认理解|in-your-own-words|用用户能核实的语言复述目标和边界。|
|terms|需要专业术语与重新描述|reframe|给出术语和改写。|
|rationale|追查为何这样设计|why|区分历史记录、推断和未知。|
|explain|系统讲解|teach|用一个贯穿例子解释机制。|
|simple|把上一段说得简单|bro|保留原意和关键限定。|
|summary|总结进度|ketchup|按实际证据汇报变化和待决项。|
|video|明确要求视频回顾|ketchup-video|只用获准素材，工具不足说明限制。|
|docs|编写技术文档|technical-writing|按读者任务组织并核对示例。|
|edit|去掉文案中的 AI 腔|unslop|保留事实、语气与专业限定。|
|design|跨模块或接口设计|architect|比较边界与状态归属，选择最简单的可验收设计。|
|alternatives|需要比较不同设计|p/exhaust-the-design-space|并列比较两三个候选，按相同标准选择。|
|rethink|新要求冲击原有设计|p/redesign-from-first-principles|重新核对必要约束与迁移成本。|
|data|选择核心数据结构|p/foundational-thinking p/model-the-domain|用数据关系表达状态和不变量。|
|boundary|接口、配置、入口校验|p/boundary-discipline|验证外部输入，内部复用已校验的数据。导入会替换现有数据时，先验证整个文件及记录间引用，再交给存储层写入。|
|types|类型设计|p/type-system-discipline|约束非法状态，检查类型边界。|
|ts|涉及 TypeScript 或 TSX|typescript-best-practices|遵循项目编译设置与现有约定。|
|retry|重复运行或重入风险|p/make-operations-idempotent|用相同输入重复执行，核对副作用。|
|shared|并发共享状态|p/separate-before-serializing-shared-state|先隔离不共享的写入，再验证剩余并发约束。|
|migration|替换旧接口或分期迁移|p/migrate-callers-then-delete-legacy-apis p/outcome-oriented-execution|核实全部调用方和兼容要求后再下线旧入口。|
|readable|代码难以跟踪|p/minimize-reader-load|缩小状态范围，减少无意义跳转。|
|tool|重复手工操作|p/build-the-lever|考虑可重跑脚本，先验证一个小样本。|
|regression|明确要求 TDD 或可低成本复现缺陷|tdd|先观察测试因目标缺陷失败，再修复并观察通过。|
|tests|编写或改动测试|p/test-behavior-not-implementation|断言外部可观察结果。|
|impact|评估变更影响|blast-radius|追踪调用者、消费者和外部契约。|
|review|挑错、只读对抗审查|interrogate|区分已证实的问题和推测，不自动修复。|
|verify|交付可执行或可检查的产物|p/prove-it-works|对真实结果做相称的正常、边界与失败验证。首次提供启动器时，通过用户实际使用的入口启动并确认应用就绪。首次实现替换式导入时，按格式挑选代表性的坏样例，比较失败前后的数据，确认原数据完整保留。缺证据不报通过。|
|premise|两次同前提修复均未通过同一检查|p/attack-the-premise|暂停继续打补丁，写明假设，用能区分正反结论的观察检验后再决定。|
|repeated|用户反复纠正同一种错误|correct|找出重复证据，提出能拦截旧错且允许正确样例的检查。区分一次性反馈。|
|lesson|同一约束需要反复提醒|p/encode-lessons-in-structure|优先建议类型、测试或自动检查，避免堆积规则。|
|reflect|明确要求复盘或本轮有可复用经验|reflect|只从本轮提取有依据的长期改进，先列建议和影响，不擅改技能。|
|rules|清理协作规则或系统审计|@petatoRule|只读清单后等待确认，再按已确认范围实施。|
|prose|专项审查冗余指令|no-prose|判断哪条可以自动检查，保留必要判断。|
|comments|专项清理注释|no-comments|保留约束、许可和工具指令。|
|create-check|为项目创建验收技能|create-verification-skill|按真实用户路径设计可重复验证，使用 Codex 技能目录。|
|update-check|维护已有验收技能|maintain-verification-skill|对照现有入口修复过期检查。|
|formal|创建形式验证技能|create-formal-verification-skill|先确认模型范围与工具支持。|
|formal-update|维护形式验证技能|maintain-formal-verification-skill|核对模型、实现与验证结果。|
|model-check|检查 TLA+ 或 Lean 证明并可视化|statechart|区分已验证属性和未覆盖行为。|
|bot|用户明确要 webhook 机器人界面|make-bot-ui|先确认目标服务可用，不暴露密钥，不擅自联网发布。|
|personalize|用户要从样例定制模式|automate-me|仅分析指定材料，先给出建议。|
|compare|要求多候选竞争|arena|同一验收条件下比较，独立运行需有真实证据。|
|parallel|明确要求并行代理|swarm|划分互不冲突的边界，汇总后复核。|
|context|超长材料或大量输出|p/guard-the-context-window|按需分段提取证据，保持可追溯性。|
|continue|明确要求免打扰地推进可逆工作|p/never-block-on-the-human|只处理已授权范围，遵守用户确认点。|
|help|请求技能选择帮助|poteto-help|从选择表说明可用流程并举例。若环境提供 poteto-mode 且它会转回本模式，视为同一入口。|
