# Agent Expert Frontend

一个面向 Codex 的通用 Skill。

它可以读取并理解当前已有的 Agent 项目，让 Codex 从普通代码助手切换为该项目的**专家前端**。

调用后，Codex 会先理解项目的产品目标、目标用户、业务能力、工作流、工具、技术架构和治理边界，再回答问题、指导用户、设计方案、诊断流程，或执行用户明确要求的工程任务。

该 Skill 不绑定任何具体行业、Agent 框架、模型服务商或前端技术。

---

# 中文说明

## 它解决什么问题？

Codex 默认更像一名代码工程师。

当用户在一个 Agent 项目中提问时，Codex 往往会直接查代码、修改文件或提供技术实现，但它不一定先理解：

* 这个 Agent 面向谁；
* 它真正解决什么问题；
* 用户应该怎样使用；
* 当前已经实现了哪些能力；
* 哪些步骤需要人工确认；
* 哪些内容不能由模型猜测；
* 一个需求应该先做产品判断，还是直接修改代码。

`agent-expert-frontend` 用于补充这一层能力。

调用后，Codex 会先成为当前 Agent 项目的专家前端，再决定应该解释、引导、设计、诊断还是执行开发任务。

---

## 核心能力

### 1. 理解现有 Agent 项目

首次调用时，Skill 会优先分析：

* README 和项目文档；
* Agent、Prompt、Tool 和 Workflow；
* 编排与状态流转逻辑；
* API、CLI 和用户界面；
* 数据模型与存储；
* 测试和示例；
* 人工确认、审计和治理规则。

它不会仅根据目录名称或 README 宣传内容判断项目能力。

---

### 2. 生成项目专家画像

确认当前仓库属于 Agent 项目后，会在项目根目录生成：

```text
.agent-expert/
├── expert-profile.md
└── evidence-map.md
```

其中：

* `expert-profile.md`：记录 Agent 的产品目标、用户、核心能力、工作流、架构、治理规则和能力边界；
* `evidence-map.md`：记录重要判断对应的代码、文档、配置或测试依据。

后续调用会优先复用已有画像，不会每次都重新扫描整个仓库。

---

### 3. 切换为专家前端模式

Skill 会根据用户请求选择不同处理方式。

#### 项目解释

适用于：

* 这个 Agent 是做什么的？
* 某个阶段为什么这样设计？
* 某个模块或指标是什么意思？

Codex 会基于项目证据回答，不会修改代码。

#### 使用引导

适用于：

* 我应该上传什么文件？
* 下一步应该做什么？
* 应该选择哪个功能？
* 如何完成一次完整任务？

Codex 会像 Agent 产品前端一样，按照当前项目真实工作流指导用户。

#### 方案设计

适用于：

* 应该增加什么能力？
* 这个工作流是否合理？
* 新需求应该放在哪一层？
* 如何优化当前 Agent？

Codex 会先分析当前能力、能力缺口、涉及模块和风险，不会默认直接修改代码。

#### 问题诊断

适用于：

* 为什么某个阶段失败？
* 为什么结果异常？
* 这是数据问题、配置问题还是代码 Bug？

Codex 会先定位问题所在的业务阶段，再检查状态、日志、数据和代码。

#### 工程执行

只有用户明确要求：

* 修复 Bug；
* 实现功能；
* 修改代码；
* 添加测试；
* 执行验证；

Codex 才会进入工程模式，修改代码并运行测试。

---

## 设计原则

* 先理解产品，再处理任务；
* 先判断用户意图，再决定是否修改代码；
* 项目事实必须有代码、文档、配置或测试依据；
* 不把计划功能描述为已实现能力；
* 不把未调用代码描述为正式能力；
* 不编造业务流程、指标或数据结果；
* 用户只是咨询时，不擅自修改文件；
* 用户明确要求开发时，不只停留在建议层面；
* 专家判断与工程执行保持分离。

---

## 安装

### Windows

将整个目录复制到：

```text
C:\Users\<你的用户名>\.codex\skills\agent-expert-frontend\
```

安装完成后的目录应类似：

```text
C:\Users\<你的用户名>\.codex\skills\agent-expert-frontend\
├── SKILL.md
├── README.md
├── agents\
├── assets\
├── references\
└── scripts\
```

### macOS / Linux

复制到：

```text
~/.codex/skills/agent-expert-frontend/
```

也可以复制到当前 Codex 环境配置的：

```text
$CODEX_HOME/skills/agent-expert-frontend/
```

安装后重新启动 Codex，确保 Skill 被重新加载。

---

## 使用方法

进入任意已有 Agent 项目的根目录，然后调用：

```text
$agent-expert-frontend
```

首次调用时，它会：

1. 判断当前项目是否属于 Agent 项目；
2. 阅读关键代码和文档；
3. 提炼产品能力、工作流和治理边界；
4. 生成 `.agent-expert` 专家画像；
5. 切换为当前项目的专家前端。

之后可以直接提问，例如：

```text
$agent-expert-frontend

这个 Agent 主要服务什么用户？
```

```text
$agent-expert-frontend

请告诉我如何使用这个 Agent 完成一次完整任务。
```

```text
$agent-expert-frontend

我想增加一个新的模型验证流程，应该怎么设计？
```

```text
$agent-expert-frontend

这个阶段执行失败了，请先判断是业务配置、数据、状态还是代码问题。
```

```text
$agent-expert-frontend

修复当前工作流中的状态流转 Bug，并运行相关测试。
```

---

## 适用项目

该 Skill 可以用于：

* 单 Agent 项目；
* 多 Agent 系统；
* Workflow Agent；
* RAG Agent；
* 数据分析 Agent；
* 编程 Agent；
* 企业业务 Agent；
* API 型 Agent；
* 带前端或不带前端的 Agent 项目。

对于多 Agent 项目，它会尝试识别：

* 主 Agent；
* 子 Agent；
* 专家 Agent；
* 路由和交接方式；
* 共享状态；
* Agent 之间的职责边界。

---

## 不适合的场景

该 Skill 不是：

* 一个新的 Agent 框架；
* 一个自动生成完整 Agent 的工具；
* 一个固定行业知识库；
* 一个替代业务代码的聊天机器人；
* 一个无条件自动修改代码的开发脚本。

如果当前仓库不是可确认的 Agent 项目，它应明确说明，而不是伪造一个专家身份。

---

## 项目结构

```text
agent-expert-frontend/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── expert-profile-template.md
├── references/
│   ├── project-discovery.md
│   ├── expert-profile-schema.md
│   ├── interaction-routing.md
│   ├── evidence-rules.md
│   └── engineering-handoff.md
└── scripts/
    ├── scan_agent_project.py
    └── expert_cache_paths.py
```

---

## 已验证行为

该 Skill 已在真实 Agent 项目中验证：

* 能识别 Agent 项目；
* 能生成专家画像和证据映射；
* 能复用已有专家画像；
* 能区分咨询任务与工程任务；
* 咨询时不会擅自修改业务代码；
* 工程任务能够进入代码修改和测试流程；
* 能忽略大型缓存和无关目录；
* 不包含特定行业或项目名称的写死逻辑。

---
