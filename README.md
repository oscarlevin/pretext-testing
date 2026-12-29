# pretext-testing

A collection of documents to use when testing pretext features.

## What's here

The `projects` folder contains copies of a number of different PreTeXt projects, mostly taken from the examples directory in PreTeXt.  While some of these have their own `project.ptx` file, they are all controlled primary through the the main `project.ptx` manifest in the root of the repository.  

The main project manifest is set up to build different versions of each project with output going into the `test-output` folder.  The specific output location for each build within this folder should not be modified; it is designed to exactly match the structure of the `snapshots` directory for the purposes of performing a *diff* between the the test output and the accepted canonical output for each build.

The contents of `projects` and `snapshots` are updated automatically by a script that downloads the latest version of projects (where applicable) and builds them using the latest CLI release, but using the latest core commit.

The `latex-to-pretext` folder serves a different purpose; it contains a number of latex documents that can be used to test latex-to-pretext conversions.

## Developing in a codespace

A codespace created from this repository also contains [core](https://github.com/PreTeXtBook/pretext), [the CLI](https://github.com/PreTeXtBook/pretext-cli) and [pretext-tools](https://github.com/PreTeXtBook/pretext-tools), cloned next to it in `/workspaces` and linked so that a change in one can be tested in the others. Open `pretext-dev.code-workspace` to see all four.

- `pretext-dev` runs the development CLI from any folder, using the local core: `pretext-dev build sa-web`.
- `ptx-check` shows whether the CLI is linked to the local core and which repositories you can push to.
- `ptx-link-core` restores that link, for example after the CLI's version changes.
- `ptx-sync-tools` rebuilds pretext-tools with the local XSL and schemas.

To push to the CLI and pretext-tools, create a [fine-grained token](https://github.com/settings/personal-access-tokens/new) owned by PreTeXtBook, limited to those two repositories, with read and write access to **Contents** and **Pull requests**. Save it as a [Codespaces secret](https://github.com/settings/codespaces) named `PRETEXTBOOK_TOKEN`, with access to this repository only.
