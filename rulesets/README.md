# Main branch rulesets

`main.json` defines the **Protect main** branch ruleset for the eight repositories
listed in `sync.py`. The script uses the authenticated GitHub CLI. Check the
current policy from the repository root with

```sh
uv run rulesets/sync.py pytask pytask-parallel
```

A nonzero exit means a difference or an API error. Inspect differences before
applying. The script compares the configured fields, ignoring extra GitHub
metadata and defaults. To replace the named ruleset in one repository, run

```sh
uv run rulesets/sync.py pytask --apply
```

This updates the entire named ruleset, including bypass actors. It leaves other
rulesets and classic branch protections untouched. Save a copy of the previous
ruleset before applying changes. Only apply after the repository emits the
required checks for both pull requests and merge groups.

The test matrix reports **All tests passed**. Keep this job name stable when
changing Python versions. Type checking and pre-commit.ci are separate checks.
The parallel plugin also requires its distribution build. The plugin
cookiecutter keeps strict status checks.

Require pull requests and the merge queue to control updates to main. Leave
**Restrict updates** disabled so eligible pull requests can enter the queue
without an administrator bypass.

The queue uses squash merges and requires every entry to pass. Administrators
can bypass the ruleset. A bypass skips all its requirements, so inspect the
individual checks and confirm the exact pull request head before using it.
