#!/usr/bin/env python3
"""Check the latest commit and print a Markdown pull request checklist."""

from __future__ import annotations

import re
import subprocess
import sys


CONVENTIONAL_PREFIXES = ("feat", "fix", "docs", "chore")
DCO_LINE = re.compile(r"(?m)^Signed-off-by:\s+([^<>\n]+?)\s+<([^<>\s]+@[^<>\s]+)>\s*$")
COMMIT_PREFIX = re.compile(r"^([a-z]+)(?:\([^)]+\))?!?:\s+\S")


class GitError(RuntimeError):
    """Raised when a required git command fails."""


def git(*args: str) -> str:
    """Run git and return stdout, or raise a readable error."""
    result = subprocess.run(
        ["git", *args], capture_output=True, text=True, check=False
    )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip() or "unknown git error"
        raise GitError(f"git {' '.join(args)} failed: {detail}")
    return result.stdout.rstrip("\n")


def main() -> int:
    try:
        branch = git("branch", "--show-current")
        message = git("log", "-1", "--format=%B")
        subject = git("log", "-1", "--format=%s")

        dco_ok = DCO_LINE.search(message) is not None
        match = COMMIT_PREFIX.match(subject)
        convention_ok = bool(match and match.group(1) in CONVENTIONAL_PREFIXES)

        comparison = "HEAD~1" if branch == "main" else "main...HEAD"
        files_output = git("diff", "--name-only", comparison)
        files = [line for line in files_output.splitlines() if line]
    except GitError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print("## PR Checklist")
    print()
    print(f"- [{'x' if dco_ok else ' '}] Latest commit has a valid `Signed-off-by: Name <email>` line")
    print(f"- [{'x' if convention_ok else ' '}] Latest commit uses a conventional prefix (`feat:`, `fix:`, `docs:`, or `chore:`)")
    print(f"- [{'x' if files else ' '}] Review changed files compared to `{comparison}`")
    if files:
        for path in files:
            print(f"  - `{path}`")
    else:
        print("  - No changed files found")
    print("- [ ] Tests pass and relevant checks have been run")
    print("- [ ] PR description explains the change and its impact")
    print("- [ ] Review the checklist and add any repository-specific items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
