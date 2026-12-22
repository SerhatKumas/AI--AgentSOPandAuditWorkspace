# Agent SOP and Audit Workspace

Use this repository to define how engineering agents work, review a system against documented standards, and keep the guidance consistent as it changes. The Markdown guides work on their own. Claude Code uses the instructions and tools in this same checkout.

## Start here

| I want to… | Open | How to use it |
| --- | --- | --- |
| Give an agent a role | [Agent SOPs](SOP%20-%20Agent.md%20Files/readme.md) | Start with the base instructions, then select backend, frontend, mobile, DevOps, testing or LLM guidance. Markdown is editable and PDFs are reference copies. |
| Review a change | [Quick checklists](.claude/audits/) | Pick security, code quality, performance, accessibility or pre-release checks based on the change. |
| Assess a whole system | [System audits](System%20Audit%20Files/README.md) | Choose one of nine domain guides. Record evidence, gaps and follow-up actions for each applicable control. |
| Name an API, branch or release | [Naming conventions](Naming%20Convention%20FIles/README.md) | Check the relevant examples before proposing names or version tags. |

Some SOPs and audits are long. Select the sections you need to limit context and token usage.

## Work with Claude Code

Clone the workspace and launch Claude Code from its root if installed.

```sh
git clone https://github.com/SerhatKumas/AI--AgentSOPandAuditWorkspace.git
cd AI--AgentSOPandAuditWorkspace
claude
```

For example, to improve the backend audit, run these commands one at a time in Claude Code.

```text
/explain System Audit Files/Backend & API Audit.md
/audit System Audit Files/Backend & API Audit.md
/plan-feature Add an evidence example for each API authentication check
```

Review the plan and ask Claude to make the agreed edits. Run `/ship` to check the changes and prepare a pull request summary. Reviewing a guide can reveal missing criteria. Assessing a live system requires evidence from that system.

## How the files work together

| File or directory | Purpose in this workspace |
| --- | --- |
| [CLAUDE.md](CLAUDE.md) | Gives Claude the project layout, editing conventions and verification steps. |
| [Rules](.claude/rules/) | Cover core principles, style, Git, testing, security, documentation, architecture and dependencies. Apply engineering rules when evaluating relevant code or examples. |
| [Commands](.claude/commands/) | Define the four slash commands demonstrated above. |
| [Agents](.claude/agents/) | The code reviewer looks for defects, the security auditor evaluates risks and the test writer develops verification cases. The longer SOPs provide domain guidance. |
| [Skills](.claude/skills/) | Provide repeatable steps for implementing features, fixing bugs and refactoring safely. |
| [Templates](.claude/templates/) | Give Claude consistent formats for architecture decisions, issues and pull requests. |
| [Shared settings](.claude/settings.json) | Define permission prompts and restrictions. Review them before use. Copy the [personal example](.claude/settings.local.json.example) to `.claude/settings.local.json` for local overrides. Git ignores that file. |
| [GitHub configuration](.github/) | Supplies issue and pull request forms, weekly Dependabot checks for Actions, and manually triggered stale-item triage. |
| [Continuous integration](.github/workflows/ci.yml) | Checks repository hygiene, documentation links, settings JSON and secrets. Pull requests also receive commit checks and eligible dependency reviews. |

## Contributing

Read the [contribution guide](CONTRIBUTING.md) and [code of conduct](CODE_OF_CONDUCT.md). The [MIT license](LICENSE-Claude-Code) applies to the imported Claude Code materials and their accompanying GitHub configuration.

Maintained by [Serhat Kumas](https://github.com/SerhatKumas) · [Website](https://serhatkumas.github.io/) · [Email](mailto:serhatkumas@outlook.com)
