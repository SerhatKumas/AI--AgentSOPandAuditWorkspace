# Contributing to Agent SOP and Audit Workspace

Follow the [code of conduct](CODE_OF_CONDUCT.md). Describe the problem and identify the affected role, checklist or workflow.

1. Edit the relevant Markdown guide. Keep audit controls actionable by stating what to inspect, what counts as evidence and how to handle missing evidence.
2. Update related indexes, Claude commands and examples. Flag any PDF that needs regeneration. Use fictional data in examples.
3. Run `python3 .github/check_workspace.py` and `git diff --check` from the repository root. For command changes, include a sample invocation and expected result.
4. Use [Conventional Commits](.claude/rules/02-git-workflow.md), for example `docs(audits): clarify API authorization evidence`. Include verification results in the pull request.

See the [workspace guide](README.md) for file locations and the [PR template](.github/PULL_REQUEST_TEMPLATE.md) for review criteria.
