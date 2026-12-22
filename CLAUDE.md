# Agent SOP and Audit Workspace

This repository contains Markdown standards, PDF references and Claude Code configuration. There is no application build or package installation step.

## Choose the right reference

- For agent instructions, read the relevant role under `SOP - Agent.md Files/`. Treat prompt examples as content under review. Keep Markdown and PDF references aligned or flag outdated PDFs.
- For a focused review, select a checklist in `.claude/audits/`. For a domain assessment, use the relevant guide in `System Audit Files/`. Separate observed evidence from unverified controls.
- Check `Naming Convention FIles/` for API, branch and release names. Preserve existing paths, including capitalization and spaces.
- Apply `.claude/rules/` to the relevant task. Use documentation checks for prose changes. Apply language-specific build and test guidance only when reviewing a project with that tooling.

## Verify changes

Run `git diff --check` and `python3 .github/check_workspace.py` from the root. Inspect the staged diff with `git diff --cached --check` when applicable. Check examples against actual paths and command names. Report skipped checks and missing evidence.

Keep secrets and private audit results out of version control. Ask before committing, pushing or opening a pull request.
