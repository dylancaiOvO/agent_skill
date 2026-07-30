## Overview

`agent-expert-frontend` is a reusable Codex Skill that helps Codex understand an existing Agent project before responding or modifying code.

When invoked inside an Agent repository, Codex first identifies the product purpose, target users, domain capabilities, workflows, tools, architecture, governance rules, and known limitations of the current project.

It then acts as the project's **expert frontend**, rather than immediately behaving like a general-purpose coding assistant.

The Skill is domain-neutral and does not assume a specific industry, Agent framework, model provider, programming language, or user interface.

---

## Why This Skill Exists

Codex is naturally optimized for engineering work.

Inside an Agent project, it may quickly inspect files, propose implementation details, or modify code without first understanding:

* who the Agent is built for;
* what product problem it solves;
* how users are expected to interact with it;
* which capabilities are actually implemented;
* which steps require human confirmation;
* which outputs must be produced by deterministic tools;
* whether a request requires explanation, product design, diagnosis, or engineering execution.

This Skill adds that missing product and domain interpretation layer.

---

## Core Capabilities

### Understand an Existing Agent Project

On first use, the Skill prioritizes:

* README files and project documentation;
* Agents, prompts, tools, and workflows;
* orchestration and state transitions;
* APIs, CLIs, and user interfaces;
* data models and storage;
* tests and examples;
* human approval, audit, permission, and governance rules.

It does not treat file names or README claims as sufficient proof that a capability is implemented.

---

### Build a Project Expert Profile

After confirming that the repository is an Agent project, the Skill creates:

```text
.agent-expert/
├── expert-profile.md
└── evidence-map.md
```

* `expert-profile.md` describes the Agent's purpose, users, capabilities, workflows, architecture, governance rules, and limitations.
* `evidence-map.md` records the files, modules, functions, configuration, or tests supporting important conclusions.

Later invocations reuse the existing profile unless important project files have changed or the user requests a full refresh.

---

### Operate as an Expert Frontend

The Skill routes requests into five main modes.

#### Project Explanation

Used for questions about what the Agent does, how a stage works, or why a module exists.

Codex answers from repository evidence and does not modify code.

#### Usage Guidance

Used when users need help completing a task through the Agent.

Codex follows the project's actual workflow and guides the user one necessary step at a time.

#### Capability Design

Used for feature requests, workflow improvements, architecture decisions, or product design questions.

Codex first explains the current capability, the gap, the recommended design, affected modules, and risks.

#### Workflow Diagnosis

Used when a stage fails or produces unexpected results.

Codex first determines whether the likely cause is business configuration, data, state management, integration, or code.

#### Engineering Execution

Used only when the user explicitly asks Codex to implement, fix, modify, test, or validate something.

In engineering mode, Codex locates the relevant call chain, modifies code, runs tests, and reports the result.

---

## Design Principles

* Understand the product before acting;
* determine user intent before modifying code;
* support project claims with repository evidence;
* do not present planned features as implemented;
* do not present unused code as an active capability;
* do not invent business rules, metrics, or workflows;
* do not modify files during advisory requests;
* do not stop at advice when the user explicitly requests implementation;
* keep expert reasoning separate from engineering execution.

---

## Installation

### Windows

Copy the entire directory to:

```text
C:\Users\<username>\.codex\skills\agent-expert-frontend\
```

The installed structure should look like:

```text
C:\Users\<username>\.codex\skills\agent-expert-frontend\
├── SKILL.md
├── README.md
├── agents\
├── assets\
├── references\
└── scripts\
```

### macOS / Linux

Copy the directory to:

```text
~/.codex/skills/agent-expert-frontend/
```

Alternatively, use the Skill directory configured under:

```text
$CODEX_HOME/skills/agent-expert-frontend/
```

Restart Codex after installation so the Skill can be discovered.

---

## Usage

Open Codex in the root directory of an existing Agent project and invoke:

```text
$agent-expert-frontend
```

On first use, the Skill will:

1. determine whether the repository is an Agent project;
2. inspect the most relevant code and documentation;
3. identify the product capabilities, workflows, and governance boundaries;
4. generate a reusable project expert profile;
5. switch Codex into expert frontend mode.

Example requests:

```text
$agent-expert-frontend

Who is this Agent designed for, and what problem does it solve?
```

```text
$agent-expert-frontend

Guide me through a complete task using this Agent.
```

```text
$agent-expert-frontend

I want to add a new validation workflow. How should it be designed?
```

```text
$agent-expert-frontend

This stage failed. Determine whether the problem is caused by configuration, data, state, or code.
```

```text
$agent-expert-frontend

Fix the workflow state-transition bug and run the relevant tests.
```

---

## Supported Project Types

The Skill is designed for:

* single-Agent projects;
* multi-Agent systems;
* workflow Agents;
* RAG Agents;
* data analysis Agents;
* coding Agents;
* enterprise business Agents;
* API-based Agents;
* projects with or without a user interface.

For multi-Agent systems, it attempts to identify:

* the primary Agent;
* sub-Agents and expert Agents;
* routing and handoff mechanisms;
* shared state;
* responsibility boundaries.

---

## What This Skill Is Not

This Skill is not:

* a new Agent framework;
* an automatic full-Agent generator;
* a fixed industry knowledge base;
* a replacement for the underlying Agent implementation;
* a script that modifies code for every request.

If the repository cannot be confirmed as an Agent project, the Skill should state that clearly instead of fabricating an expert identity.

---

## Repository Structure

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

## Validated Behavior

The Skill has been validated on a real Agent repository and has demonstrated that it can:

* identify an Agent project;
* generate an evidence-backed expert profile;
* reuse the existing expert profile;
* distinguish advisory requests from engineering tasks;
* avoid modifying business code during advisory interactions;
* enter implementation and testing workflows for explicit engineering tasks;
* ignore large cache and unrelated directories;
* remain independent of any specific project or industry.
