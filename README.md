# PR Checklist Validator

A lightweight, dependency-free Python CLI for checking the latest commit on your current Git branch and generating a Markdown pull request checklist.

## Requirements

- Python 3.8 or later
- Git, with the repository's `main` branch available locally

## Usage

From anywhere inside your Git repository, run:

```sh
python path/to/pr_check.py
```

The script checks the latest commit for a `Signed-off-by: Name <email>` line and a basic conventional commit prefix (`feat:`, `fix:`, `docs:`, or `chore:`). It lists files changed from the merge base with `main` when run on another branch. When run on `main`, it compares `HEAD` with `HEAD~1` instead.

The checklist is printed as Markdown so you can copy it into a pull request. The DCO and commit convention items are checked automatically. Test status and PR description are left unchecked for you to confirm.

## Sample output

```markdown
## PR Checklist

- [x] Latest commit has a valid `Signed-off-by: Name <email>` line
- [x] Latest commit uses a conventional prefix (`feat:`, `fix:`, `docs:`, or `chore:`)
- [x] Review changed files compared to `main...HEAD`
  - `pr_check.py`
  - `README.md`
- [ ] Tests pass and relevant checks have been run
- [ ] PR description explains the change and its impact
- [ ] Review the checklist and add any repository-specific items
```

Changed paths are shown under the file review item. Git errors, such as a missing local `main` branch or no parent commit when running on `main`, are reported on stderr with a nonzero exit status.
