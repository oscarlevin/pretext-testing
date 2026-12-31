# pretext-testing

A collection of documents to use when testing pretext features.

## What's here

- `core-examples` contains copies of examples from PreTeXt core. `scripts/fetch_projects.py` replaces the whole folder, so do not edit the copies or add anything there.
- `projects` contains test projects that belong to this repository. Its [README](projects/README.md) says what each one is for.
- `publisher-files` contains extra publication files for building the sample article in other ways.
- `project.ptx` is the main manifest. Some projects have a `project.ptx` file of their own, but the targets here are the primary way to build them.
- `snapshots` holds the accepted output of targets, to compare with new builds.

The main project manifest is set up to build different versions of each project with output going into the `test-output` folder.  The specific output location for each build within this folder should not be modified; it is designed to exactly match the structure of the `snapshots` directory for the purposes of performing a *diff* between the test output and the accepted canonical output for each build.

The `latex-to-pretext` folder serves a different purpose; it contains a number of latex documents that can be used to test latex-to-pretext conversions.

## Updating the core examples

Run the script with the CLI's environment, from the root of this repository:

```bash
uv run --project ../pretext-cli python scripts/fetch_projects.py
```

This downloads the latest commit of [core](https://github.com/PreTeXtBook/pretext). To use a local checkout of core instead, including its uncommitted changes, add `--local`. Name examples to replace only those, whether or not they are in the script's list:

```bash
uv run --project ../pretext-cli python scripts/fetch_projects.py --local ../pretext
uv run --project ../pretext-cli python scripts/fetch_projects.py --local ../pretext sample-course
```

To include another example for good, add its folder name to `EXAMPLES` in the script and give it a target in `project.ptx`.

Git ignores most generated assets, so in a fresh clone they are missing until you run the script or build. Generating them for the `stack-*` and `ww-*` targets needs a public server, and the `research-*` targets download each journal's files.

## Updating the snapshots

Build the targets to keep, check the output, and then run `python scripts/update_snapshots.py`. It replaces everything in `snapshots` with the current contents of `test-output`, so a target that is not in `test-output` loses its snapshot. It also removes the `sa-tex-printout-parity-*.json` files, which are results saved by `scripts/printout_parity.py`, a comparison of the page breaks of printouts in HTML and in PDF.

## Developing in a codespace

A codespace created from this repository also contains [core](https://github.com/PreTeXtBook/pretext), [the CLI](https://github.com/PreTeXtBook/pretext-cli) and [pretext-tools](https://github.com/PreTeXtBook/pretext-tools), cloned next to it in `/workspaces` and linked so that a change in one can be tested in the others. Open `pretext-dev.code-workspace` to see all four.

- `pretext-dev` runs the development CLI from any folder, using the local core: `pretext-dev build sa-web`.
- `ptx-check` shows whether the CLI is linked to the local core and which repositories you can push to.
- `ptx-link-core` restores that link, for example after the CLI's version changes.
- `ptx-sync-tools` rebuilds pretext-tools with the local XSL and schemas.

To push to the CLI and pretext-tools, create a [fine-grained token](https://github.com/settings/personal-access-tokens/new) owned by PreTeXtBook, limited to those two repositories, with read and write access to **Contents** and **Pull requests**. Save it as a [Codespaces secret](https://github.com/settings/codespaces) named `PRETEXTBOOK_TOKEN`, with access to this repository only.
