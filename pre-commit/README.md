# Pre-commit standards

Active Python repositories should include this baseline in `.pre-commit-config.yaml`:

- `pre-commit/pre-commit-hooks`: `check-added-large-files`, `check-case-conflict`,
  `check-merge-conflict`, `check-vcs-permalinks`, `check-yaml`, `debug-statements`,
  `end-of-file-fixer`, `fix-byte-order-marker`, `mixed-line-ending`,
  `no-commit-to-branch`, `trailing-whitespace`
- `astral-sh/ruff-pre-commit`: `ruff-check`, `ruff-format`
- `crate-ci/typos`: `typos`
- `zizmorcore/zizmor-pre-commit`: `zizmor`

Pin every `rev` to a commit hash with a `# frozen: <tag>` comment, and keep
`ci: autoupdate_schedule: monthly` so pre-commit.ci maintains the pins. Dependabot
maintains GitHub Actions and `uv` dependencies; do not add the Dependabot
`pre-commit` ecosystem because it would duplicate pre-commit.ci updates.

Additional hooks are optional depending on the repository:

- `pre-commit/pygrep-hooks` where it does not conflict with intentional patterns
  such as `eval()`
- `dosisod/refurb` and `econchick/interrogate` for code quality and docstring coverage
- `astral-sh/uv-pre-commit` (`uv-lock`) where `uv.lock` is committed
- `executablebooks/mdformat` and local hooks for documentation
- `kynan/nbstripout` for notebooks

Intentional exceptions:

- `.github` (documentation and organization metadata) uses `mdformat`, `typos`,
  and `zizmor` only.
- `misc` has no workflows or pre-commit configuration.
- Cookiecutter templates must keep shared hook revisions in sync with their root
  repository's `.pre-commit-config.yaml`; template-specific hooks are allowed.
