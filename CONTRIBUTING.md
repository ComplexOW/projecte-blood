# Contributing

Changes reach `main` only through pull requests. Direct pushes, force pushes and deleting `main` are blocked for everyone.

## Open a pull request

1. Fork the repository, or clone it if you have write access. [README.md](README.md#build) lists what you need to build.
2. Branch from the latest `main`. Name the branch `<type>/<short-name>`, such as `fix/void-ring-drops`.
3. Keep one topic per pull request. Update [PARITY.md](PARITY.md) and [CHANGELOG.md](CHANGELOG.md) when behavior changes.
4. Run `marrow check . --blood` and `marrow test .`. For changes you can see in the game, also run the matching [game checks](tests/e2e/README.md) if you can.
5. Open the pull request against `main`. Use a draft while it is unfinished.
6. Say what changed and why, which checks you ran with their results, and what you did not test. Link an issue with `Fixes #<number>`.

This repository is public. Keep email addresses, personal details and local paths out of files and commits.

## Titles and labels

Title a pull request `<type>: <what changes>`, such as `fix: keep void ring drops together`. Add the matching label. If you cannot set labels, a maintainer adds it.

| Type | Use for | Label |
| --- | --- | --- |
| `feat` | New feature or ported behavior | `enhancement` |
| `fix` | Bug fix | `bug` |
| `docs` | Documentation only | `documentation` |
| `refactor` | Code change with the same behavior | none |
| `perf` | Faster or lighter code | none |
| `test` | Tests only | none |
| `chore` | Tooling, SDK updates, releases | none |

Pick the type by the main effect of the change. Add `!` after the type when it breaks saves, config or networking, such as `feat!: new save format`, and explain the break in the description.

## Review and merge

- Anyone can open a pull request. Only collaborators with write access can merge.
- A merge needs one approval from someone other than the author. New commits remove earlier approvals.
- The owner can merge without an approval, because GitHub does not let authors approve their own pull requests.
