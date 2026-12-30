# Pre-commit standards

Active Python repositories should include this baseline in `.pre-commit-config.yaml`:

- `pre-commit/pre-commit-hooks`: `check-added-large-files` (excluding `uv.lock`),
  `check-case-conflict`, `check-merge-conflict`, `check-vcs-permalinks`,
  `check-yaml`, `debug-statements`, `end-of-file-fixer`, `fix-byte-order-marker`,
  `mixed-line-ending`, `no-commit-to-branch`, `trailing-whitespace`
- `pre-commit/pygrep-hooks`: the Python checks and replacement-character check
- `astral-sh/ruff-pre-commit`: `ruff-check`, `ruff-format`
- `astral-sh/uv-pre-commit`: `uv-lock`
- `tox-dev/pyproject-fmt`: `pyproject-fmt`
- `crate-ci/typos`: `typos`
- `zizmorcore/zizmor-pre-commit`: `zizmor`

Pin every `rev` to a commit hash with a `# frozen: <tag>` comment, and keep
`ci: autoupdate_schedule: monthly` so pre-commit.ci maintains the pins. Dependabot
maintains GitHub Actions and `uv` dependencies; do not add the Dependabot
`pre-commit` ecosystem because it would duplicate pre-commit.ci updates.

Dependabot configurations use monthly updates with a seven-day cooldown and
label updates with `dependencies` plus `github_actions` or `python:uv`. Version
updates are intentionally not grouped so each update can be reviewed separately.

Additional hooks are optional depending on the repository:

- `econchick/interrogate` and other project-specific quality hooks
- `executablebooks/mdformat` and local hooks for documentation
- `kynan/nbstripout` for notebooks

Intentional exceptions:

- `.github` (documentation and organization metadata) uses `mdformat`, `typos`,
  and `zizmor` only.
- `misc` has no workflows or pre-commit configuration.
- `pytask` excludes its intentional `eval()` usages from `python-no-eval`.
- `pytask-workspace` keeps `uv-lock` locally but skips it in pre-commit.ci because
  its workspace members are git submodules.
- Cookiecutter templates must keep shared hook revisions in sync with their root
  repository's `.pre-commit-config.yaml`; template-specific hooks are allowed.
  Jinja-templated `pyproject.toml` files are excluded from formatting and typos
  in the root repositories.
