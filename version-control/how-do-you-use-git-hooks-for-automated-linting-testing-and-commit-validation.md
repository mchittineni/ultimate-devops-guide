---
title: "How do you use Git hooks for automated linting, testing, and commit validation?"
id: 254
category: "Version Control"
difficulty: "Beginner"
tags:
  - devops
  - version-control
  - interview-questions
---

# How do you use Git hooks for automated linting, testing, and commit validation?

**Short answer:** Use Git hooks (custom scripts executed automatically on Git events like `pre-commit`, `commit-msg`, and `pre-push`) to shift security and quality checks left by automatically formatting code, running linters, enforcing Conventional Commits formatting, and scanning for leaked credentials before code reaches remote repositories.

## Detail

Git hooks are event-driven shell scripts located in `.git/hooks/` that execute automatically during Git lifecycle events:

### 1. Client-Side vs Server-Side Git Hooks

- **Client-Side Hooks:** Executed on developer workstations before commits or pushes.
  - `pre-commit`: Runs linters (ESLint, Flake8), code formatters (Prettier, Black), and secret scanners (`gitleaks`). Aborts commit if checks fail.
  - `commit-msg`: Validates commit message formatting (e.g., Conventional Commits: `feat:`, `fix:`, `docs:`).
  - `pre-push`: Runs fast unit test suites prior to pushing to remote origin.
- **Server-Side Hooks:** Executed on Git remote servers (GitHub Enterprise, GitLab, Bitbucket) before accepting pushes.
  - `pre-receive`: Evaluates pushed commits and rejects branch updates if corporate policies are violated.

### 2. Standardizing Hooks with `pre-commit` Framework & Husky

Git hooks inside `.git/hooks/` are not committed to version control by default. To share hooks across engineering teams:

- **Python `pre-commit` Framework:** Uses `.pre-commit-config.yaml` to pull version-controlled, pinned hook repositories; each developer runs `pre-commit install` once (or `pre-commit install --hook-type commit-msg` for message hooks) to write the shim into `.git/hooks/`. CI runs `pre-commit run --all-files` so the same checks cannot be skipped.
- **`core.hooksPath`:** Git itself can point at a tracked directory (`git config core.hooksPath .githooks`), sharing plain scripts without any framework.
- **Husky (Node.js ecosystem):** Configures client hooks inside `.husky/` directory tracked in Git.

## Example

**1. Shared Python `pre-commit` configuration file (`.pre-commit-config.yaml`):**

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v6.0.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
        args: ['--maxkb=500']

  - repo: https://github.com/psf/black
    rev: 26.5.1
    hooks:
      - id: black

  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.30.1
    hooks:
      - id: gitleaks

  - repo: https://github.com/compilerla/conventional-pre-commit
    rev: v4.4.0
    hooks:
      - id: conventional-pre-commit
        stages: [commit-msg]
        args: [feat, fix, chore, docs, style, refactor, perf, test]
```

**2. Executable bash shell script for `pre-commit` hook (`.git/hooks/pre-commit`):**

```bash
#!/usr/bin/env bash
set -euo pipefail

echo "Running pre-commit quality checks..."

# Run code formatter check
if ! npx prettier --check "src/**/*.{js,ts,json,md}"; then
    echo "Code formatting errors found! Run 'npx prettier --write .' to fix."
    exit 1
fi

# Run secret scanning
if command -v gitleaks &> /dev/null; then
    gitleaks git --pre-commit --staged --verbose   # replaces the deprecated 'protect --staged'
fi

echo "Pre-commit checks passed successfully!"
```

## Interview tips

- Highlight why manual `.git/hooks/` scripts fail in team settings: `.git/` folder is ignored by version control. Frameworks like `pre-commit` or `husky` solve this by storing configuration in root project files.
- Mention `git commit --no-verify`: developers can bypass client-side hooks; therefore, server-side CI/CD pipeline checks are still mandatory as a final enforcement gate. On hosted forges you usually cannot install `pre-receive` hooks; the equivalents are branch protection/rulesets with required status checks and push protection for secrets.
- Keep hooks fast (seconds, staged files only). A slow `pre-commit` hook is the fastest way to teach a team to use `--no-verify`.
- Connect Git hooks to DevSecOps: running `gitleaks` or `trufflehog` in a `pre-commit` hook prevents secrets from ever entering `.git` history on developer machines.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do you integrate automated secret scanning into pre-commit and CI pipelines to prevent credential leaks?]] (`#705`): [How do you integrate automated secret scanning into pre-commit and CI pipelines to prevent credential leaks?](../devsecops/how-do-you-integrate-automated-secret-scanning-into-pre-commit-and-ci-pipelines-to-prevent-credential-leaks.md)
- [[How do you prevent and handle secret leaks in CI/CD pipelines?]] (`#237`): [How do you prevent and handle secret leaks in CI/CD pipelines?](../cicd/how-do-you-prevent-and-handle-secret-leaks-in-ci-cd-pipelines.md)
- [[What is Shift-Left and how is it practically implemented across the SDLC?]] (`#510`): [What is Shift-Left and how is it practically implemented across the SDLC?](../core-devops-concepts/what-is-shift-left-and-how-is-it-practically-implemented-across-the-sdlc.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Version Control](./README.md) · [All topics](../README.md)
