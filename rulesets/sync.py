"""Compare main branch rulesets with the pytask-dev policy, or apply it explicitly."""

import argparse
import json
import subprocess
from pathlib import Path

REPOS = (
    "pytask",
    "pytask-julia",
    "pytask-latex",
    "pytask-parallel",
    "pytask-r",
    "pytask-stata",
    "cookiecutter-pytask-plugin",
    "cookiecutter-pytask-project",
)


def policy(repo):
    spec = json.loads(Path(__file__).with_name("main.json").read_text(encoding="utf-8"))
    rules = spec["rules"]
    checks = next(
        r["parameters"] for r in rules if r["type"] == "required_status_checks"
    )
    if repo == "pytask-parallel":
        checks["required_status_checks"].append(
            {"context": "Build distribution 📦", "integration_id": 15368}
        )
    if repo == "cookiecutter-pytask-plugin":
        # Preserve its unrestricted writer list and strict base-branch checks.
        rules[:] = [r for r in rules if r["type"] != "update"]
        checks["strict_required_status_checks_policy"] = True
    return spec


def api(endpoint, method="GET", spec=None):
    cmd = ["gh", "api", endpoint, "--method", method]
    data = None
    if spec is not None:
        cmd.extend(["--input", "-"])
        data = json.dumps(spec).encode()
    return json.loads(subprocess.check_output(cmd, input=data))


def matches(actual, expected):
    # GitHub adds defaults and metadata, and may reorder rules and checks.
    if isinstance(expected, dict):
        return isinstance(actual, dict) and all(
            matches(actual.get(k), v) for k, v in expected.items()
        )
    if isinstance(expected, list):
        return (
            isinstance(actual, list)
            and len(actual) == len(expected)
            and all(
                any(matches(item, target) for item in actual) for target in expected
            )
        )
    return actual == expected


def sync(repo, apply):
    spec = policy(repo)
    endpoint = f"repos/pytask-dev/{repo}/rulesets"
    found = [
        r
        for r in api(endpoint + "?includes_parents=false&per_page=100")
        if r["name"] == spec["name"]
    ]
    if len(found) > 1:
        raise ValueError(f"{repo}: multiple rulesets with the same name")
    if found:
        endpoint += f"/{found[0]['id']}"
        current = api(endpoint)
        if matches(current, spec):
            print(repo, "in sync", current["id"])
            return True
    if not apply:
        print(repo, "differs" if found else "missing")
        return False
    result = api(endpoint, "PUT" if found else "POST", spec)
    if not matches(api(f"repos/pytask-dev/{repo}/rulesets/{result['id']}"), spec):
        raise RuntimeError(f"{repo}: could not verify the saved ruleset")
    print(repo, "verified", result["id"])
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repos", nargs="+", choices=REPOS)
    parser.add_argument(
        "--apply", action="store_true", help="Create or update Protect main"
    )
    args = parser.parse_args()
    results = [sync(repo, args.apply) for repo in args.repos]
    raise SystemExit(0 if all(results) else 1)
