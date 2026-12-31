# PreTeXt development workspace

Four separate Git repositories in `/workspaces`, developed and tested together. `/workspaces` itself is not a repository. This file is `pretext-testing/.devcontainer/workspace-CLAUDE.md`, linked here.

| Folder | What it is | Default branch | Pull requests go to |
|---|---|---|---|
| `pretext/` | Core: XSL, schemas, CSS, JS, Python library | `master` | `PreTeXtBook/pretext` (`origin` is the `oscarlevin` fork, `upstream` is the main repo) |
| `pretext-cli/` | The `pretext` command, which wraps core | `main` | `PreTeXtBook/pretext-cli` |
| `pretext-tools/` | VS Code extension and npm packages | `main` | `PreTeXtBook/pretext-tools` |
| `pretext-testing/` | Sample projects to build when testing the others | `main` | none; commits go straight to `main` |

Before changing a repository, read its own `CLAUDE.md` and any `AGENTS.md` it points to. Conventions differ, especially for commit messages, and each repository's rules apply only inside it.

## How changes flow between repositories

- **Core to CLI:** live, through symbolic links. An edit in `pretext/` affects the next `pretext-dev` command with no rebuild. Rerun `ptx-link-core` after the CLI's version or `CORE_COMMIT` changes, because the link is stored per CLI version in `~/.ptx/<version>/core`.
- **Core and CLI to tools:** copied, not live. Run `ptx-sync-tools` after changing XSL in core or schemas in either repository. It rewrites generated files that `pretext-tools` tracks.
- **CLI to extension:** the extension runs `pretext-cli/.venv/bin/python -m pretext`, so CLI edits apply the next time it runs a command.

Run `ptx-check` when a change seems to have no effect. It reports which copy of core is in use.

## Testing

- `pretext-dev` runs the development CLI from any folder. A bare `pretext` is the released version from the container image and ignores local changes.
- Build samples from `pretext-testing/`, for example `pretext-dev build sa-web`. Its `project.ptx` lists the targets. Start with a small one, such as `sw-web` (worksheets) or `demo-portable`, because `sa-*` and `sb-*` build the full sample article and book.
- `core-examples/` holds copies of core's examples. Never edit them: `scripts/fetch_projects.py` replaces the folder, and `--local ../pretext` copies from the local checkout instead of GitHub. An edit to `pretext/examples/` reaches these targets only after a `--local` run. Projects that belong to the repository are in `projects/`.
- Output goes to `test-output/`, which Git ignores. `snapshots/` holds the accepted output to compare against: `diff -r snapshots/<target> test-output/<target>`. A target without a snapshot has nothing to compare against yet.
- Run scripts that import `pretext` with `uv run --project /workspaces/pretext-cli python scripts/<name>.py`.
- Test each repository you changed using the commands in its own instructions as well.
- A plain `npm run build` in `pretext-tools/` downloads `pretext-dev.rng` from GitHub again, replacing the local version. Use `ptx-sync-tools` while testing unmerged schema changes.

## Finishing a change that crosses repositories

1. Use the same branch name in each repository, with separate commits in each repository's style.
2. Test the CLI without the link: `uv run python scripts/unlink_core.py` in `pretext-cli/`, then its tests. If they fail only when unlinked, the CLI change depends on unmerged core work, and the pull request must say so. Restore the link with `ptx-link-core`.
3. Merge in this order: core, then the CLI with `CORE_COMMIT` moved to include the core change, then tools.
4. Commit refreshed XSL or schemas in `pretext-tools/` only once the core and CLI changes they come from are merged.

`gh` uses the codespace's own token, which covers only the `oscarlevin` repositories. For the CLI and tools, use `GH_TOKEN="$PRETEXTBOOK_TOKEN" gh ...`. Pull requests to `PreTeXtBook/pretext` are opened in the browser.

## Ask first

- Pushing, opening or commenting on pull requests, publishing packages, or changing releases.
- Force-pushing, or discarding uncommitted work or stashes.
- Changing `CORE_COMMIT`, a version number or a dependency pin that the task did not mention.
- Running `scripts/update_snapshots.py`, which replaces all the accepted snapshots.
