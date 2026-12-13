# Git workflow

GitHub flow: `main` is always buildable, and every change goes through a short-lived branch and a pull request.

## Branches

| Prefix | For | Example |
|---|---|---|
| `feat/` | New functionality | `feat/tap-endpoint` |
| `fix/` | Bug fixes | `fix/uid-byte-order` |
| `docs/` | Documentation only | `docs/wiring-diagram` |
| `chore/` | Tooling, dependencies, cleanup | `chore/bump-deps` |
| `ci/` | Workflows | `ci/firmware-build` |

Lowercase, hyphens, short. One task per branch. Agents get their own branches and never share one.

## Day to day

```bash
git switch main
git pull
git switch -c feat/tap-endpoint

# work, then
git add -A
git commit -m "feat(backend): accept tap events"
git push -u origin feat/tap-endpoint
# open a pull request on GitHub (or: gh pr create --fill)
```

After the CI checks pass, **squash and merge**, then clean up:

```bash
git switch main
git pull
git branch -D feat/tap-endpoint   # -D: squash merges are not recognised by -d
```

## Commit messages

Conventional Commits: `type(scope): summary`, for example `feat(backend): add reader list`, `fix(firmware): debounce repeated taps`, `docs: add wiring notes`. Scopes follow the repository's top-level areas (for example `firmware`, `backend`, `frontend`, `agent`, `docs`, `ci`).

## Branch protection on `main`

Configured on GitHub (Settings → Rules → Rulesets):

- Require a pull request before merging (0 approvals, since this is a solo project).
- Require the CI status checks to pass. Do not path-filter pull request triggers for required checks: a check that never runs never reports, and blocks the merge.
- Block force pushes and deletion of `main`.
- Allow squash merging only; delete head branches automatically after merge.

On GitHub Free, rulesets are enforced only on **public** repositories. On a private repository they need GitHub Pro (included in the GitHub Student Developer Pack), or follow the workflow by habit.
