# Contributing

## Branches
| Branch | Created from | Merged into | Purpose |
| --- | --- | --- | --- |
| `main` | - | `develop` (after a release or fix) | Released code only |
| `develop` | `main` | through `release/*` | Integration of finished tasks |
| `feature/`, `bugfix/`, `chore/`, `memory-shelf-init/memory-shelf/docs` + `NNN-name` | `develop` | `develop` | All regular tasks |
| `release/X.Y.Z` | `develop` | `main` | Release preparation |
| `hotfix/X.Y.Z-name` | `main` | `main` | Urgent fixes only |

Never commit directly to `main` or `develop`. Only release and hotfix branches
are merged into `main`. Merge with `--no-ff` to keep branch history.

## Task types
| Type | Issue and PR label | Branch | Commit |
| --- | --- | --- | --- |
| Feature | `type: feature` | `feature/` | `feat:` |
| Bug | `type: bug` | `bugfix/` | `fix:` |
| Chore | `type: chore` | `chore/` | `chore:` |
| Documentation | `type: docs` | `memory-shelf-init/memory-shelf/docs` | `docs:` |
| Hotfix | `type: hotfix` | `hotfix/` | `fix:` |
| Release | `type: release` | `release/` | `chore:` |

A branch may also contain supporting commits of other types (`docs:`, `test:`).
Git tags mark releases only: `vX.Y.Z` on `main`.

## Tasks
1. Before work, describe the task in `docs/tasks/NNN-name.md` and open a GitHub
   issue with the same text.
2. Create a working branch from `develop`.
3. After work, split the changes into small logical commits.
4. Write the PR description in `docs/pr/NNN-name.md` and open a PR into `develop`.

## Releases
1. When `develop` has the planned tasks, create `release/X.Y.Z` from it.
2. In that branch, update the documentation: `README.md`, `CHANGELOG.md`,
   version number, user guide. Only release fixes are allowed besides this.
3. Open a PR into `main` and merge it.
4. Tag `main` as `vX.Y.Z` and publish the release with notes from the changelog.
5. Merge `main` back into `develop` to align the history.

## Hotfixes
Branch from `main`, fix, update `CHANGELOG.md`, merge into `main`, tag a patch
release, then merge `main` back into `develop`.

## Conventions
- Versions follow Semantic Versioning (`MAJOR.MINOR.PATCH`).
- Commit messages follow Conventional Commits (`feat:`, `fix:`, `docs:`, ...).
- Documentation, comments, docstrings and commit messages are in English.

## GitHub setup (once)
1. Push `main` and `develop`.
2. Make `develop` the default branch: GitHub reads templates from it, and
   `Closes #N` closes issues only on merges into the default branch.
3. Run `gh auth login`, then `python scripts/sync_labels.py`.
4. Protect `main` and `develop`: require pull requests.
