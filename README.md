# Agent SOP and Audit Workspace

Use this workspace to choose engineering standards, run a system audit, or set up Claude Code in a project.

| Task | Start here |
| --- | --- |
| Set up Claude Code | [Claude Code Starter](claude-code-starter/README.md#getting-started) |
| Choose a role-specific prompt | [Agent SOPs](SOP%20-%20Agent.md%20Files/readme.md) |
| Review a system | [System audits](System%20Audit%20Files/README.md) |
| Name APIs, branches and releases | [Naming conventions](Naming%20Convention%20FIles/README.md) |

## Get the workspace

```sh
git clone https://github.com/SerhatKumas/AI--AgentSOPandAuditWorkspace.git
cd AI--AgentSOPandAuditWorkspace
```

Or select **Code → Download ZIP** on GitHub and extract the archive.

## Use the Claude Code starter

The [starter](claude-code-starter/) contains project instructions, rules, agents, commands, skills, audit checklists and optional GitHub workflows. Its settings and workflows stay inside the template until you copy them into a project root. Review permissions and replace the placeholders in [CLAUDE.md](claude-code-starter/CLAUDE.md) before use. The [MIT license](claude-code-starter/LICENSE) covers the starter.

For a quick review, use the [starter checklists](claude-code-starter/.claude/audits/). For a full assessment, use the domain audits below.

## Token Usage Warning

**READ CAREFULLY BEFORE USE:** 
Many of the files in this repository (specifically within the `SOP - Agent.md Files` directory) contain extensive, highly detailed prompts designed to act as system instructions for Large Language Models (LLMs) and autonomous coding agents.

* **High Token Consumption:** Copying and pasting these prompts into web interfaces (like ChatGPT, Claude, etc.) or utilizing them via automation API calls may consume **a lot of tokens**. 

---

## 📂 Folder Structure & Usage Guide

The following reference collections can be used independently of Claude Code.

### 1. `Naming Convention FIles/`
* **What it is:** A collection of exact semantic rules for naming everything across the software lifecycle.
* **What's inside:** API & Database Conventions, Git Branch Naming strategies, and Release/Semantic Versioning guidelines.
* **When to use it:** 
  * Reference before creating new database schemas, API routes, or deciding on JSON payload structures.
  * Use the Git rules before cutting a new development branch to ensure pipeline consistency.
  * Use the Release guidelines when tagging deployments and updating changelogs.

### 2. `System Audit Files/`
* **What it is:** A robust suite of 9 comprehensive checklists and evaluation documents spanning all technical domains to maintain overall system health.
* **What's inside:** AWS Architecture Audits, Security & IAM Audits, DevOps Audits, Frontend/Backend health checks, Database Audits, Privacy Compliance, etc.
* **When to use it:** 
  * Establish a proactive team calendar (e.g., run a Security Audit quarterly, or an AWS Cost Audit monthly).
  * Assign an engineer to duplicate the relevant `.md` file, fill it out with your system's current state, and generate action items (Jira/Linear tickets) to resolve the findings.

### 3. `SOP - Agent.md Files/`
* **What it is:** Highly specialized Standard Operating Procedure (SOP) instructions intended to act as **System Prompts** or context windows for AI Coding Agents.
* **What's inside:** Tailored prompt files including `Base Agent`, `Frontend Agent`, `Backend Agent`, `DevOps Agent`, `Testing Agent`, and `LLM Integration Agent`.
* **When to use it:** 
  * Feed the relevant `.md` file as context to your AI IDE assistant (e.g., Cursor, GitHub Copilot) or custom autonomous agents to strictly enforce your coding paradigms, technology stacks, and architectural patterns.
  * *Read the Token Usage Warning above before blindly utilizing these instructions.*

---

## 👤 Author & Contributions

**Author:** Serhat Kumas

- Email: serhatkumas@outlook.com
- LinkedIn: [linkedin.com/in/serhatkumas](https://www.linkedin.com/in/serhatkumas/)
- GitHub: [github.com/SerhatKumas](https://github.com/SerhatKumas)
- Website: [serhatkumas.github.io](https://serhatkumas.github.io/)

This compilation of software engineering standards represents industry best practices synthesized for modern, AI-assisted development teams. If you are using this within a startup or enterprise, you are highly encouraged to fork the repository and tailor the agent prompts, internal naming rules, and audit schedules to fit your specific tech stack. 

*If you spot a typo or want to contribute an even stricter convention, feel free to open a Pull Request!*
