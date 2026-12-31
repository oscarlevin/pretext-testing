"""Refresh `core-examples` with example projects from PreTeXt core.

By default the examples come from the latest commit to PreTeXtBook/pretext on
GitHub.  With `--local` they come from a checkout of core instead, including
its uncommitted changes, which is how to try an example before it is merged.

Usage
-----
    python scripts/fetch_projects.py
    python scripts/fetch_projects.py --local ../pretext
    python scripts/fetch_projects.py --local ../pretext sample-course

With no names, the whole `core-examples` folder is replaced by the examples
listed in EXAMPLES below, so a file deleted in core disappears here too.  With
names, only those examples are replaced, and they need not be in the list.

Nothing outside `core-examples` is touched.  Do not edit the copies there, or
keep other projects there: the next run removes them.
"""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile

import requests

from fetch_core_commit import commit_data

DESTINATION = Path(__file__).resolve().parent.parent / "core-examples"

# Folders of core's `examples` directory to copy.  A new entry here usually
# needs a target in `project.ptx` as well.
#
# `sample-course` also has targets but is not in core's master branch yet, so a
# full run removes it.  Put it back from a checkout that has it with
# `--local ../pretext sample-course`, and add it here once it is merged.
EXAMPLES = [
    "braille",
    "custom-theming",
    "epub",
    "hello-world",
    "numbering",
    "pdf-fo-development",
    "sample-article",
    "sample-book",
    "sample-research-article",
    "sample-slideshow",
    "showcase",
    "stack",
    "webwork",
    "workbook",
]


def download_examples(work_dir: Path) -> Path:
    """
    Downloads the latest commit of core into `work_dir`, and returns the path to its examples.
    """
    sha = commit_data("pretext")["sha"]
    print(f"Downloading PreTeXtBook/pretext at {sha} from GitHub...")
    response = requests.get(f"https://github.com/pretextbook/pretext/archive/{sha}.zip")
    response.raise_for_status()
    zip_path = work_dir / "pretext.zip"
    zip_path.write_bytes(response.content)
    with zipfile.ZipFile(zip_path) as archive:
        archive.extractall(work_dir)
    return work_dir / f"pretext-{sha}" / "examples"


def copy_local_examples(checkout: Path, names: list, work_dir: Path) -> Path:
    """
    Copies the named examples from a checkout of core into `work_dir`, without the files
    that core's Git ignores (such as build output), and returns the path to the copies.
    """
    examples = work_dir / "examples"
    for name in names:
        listing = subprocess.run(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", f"examples/{name}"],
            cwd=checkout,
            check=True,
            capture_output=True,
            text=True,
        ).stdout
        for file in filter(None, listing.split("\0")):
            # A file deleted but not yet committed is still listed.
            if (checkout / file).is_file():
                (work_dir / file).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(checkout / file, work_dir / file)
    return examples


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("names", nargs="*", help="examples to replace (default: all of them)")
    parser.add_argument("--local", type=Path, metavar="CHECKOUT", help="copy from this checkout of core")
    args = parser.parse_args()
    names = args.names or EXAMPLES
    for name in names:
        if Path(name).name != name or name == "..":
            parser.error(f"{name!r} is not the name of a folder in core's examples directory")

    with tempfile.TemporaryDirectory(prefix="ptxcli_") as tmpdirname:
        work_dir = Path(tmpdirname)
        if args.local:
            source = copy_local_examples(args.local.resolve(), names, work_dir)
        else:
            source = download_examples(work_dir)

        # Check everything before removing anything.
        missing = [name for name in names if not (source / name).is_dir()]
        if missing:
            raise SystemExit(f"Not in core's examples: {', '.join(missing)}. Nothing was changed.")

        if not args.names and DESTINATION.exists():
            shutil.rmtree(DESTINATION)
        for name in names:
            if (DESTINATION / name).exists():
                shutil.rmtree(DESTINATION / name)
            shutil.copytree(source / name, DESTINATION / name)
            print(f"Copied {name} to {DESTINATION.name}.")

    print("All done.")


if __name__ == "__main__":
    main()
