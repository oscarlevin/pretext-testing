#!/usr/bin/env bash
# Runs when the codespace is created or rebuilt. Safe to run again by hand:
# repositories that are already there are left as they are.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"

# The codespace's own token cannot push to another owner's repositories. Use the
# PRETEXTBOOK_TOKEN secret for those. It is read when needed and never stored.
key=credential.https://github.com/PreTeXtBook.helper
git config --global --unset-all "$key" || true
git config --global --add "$key" ""
git config --global --add "$key" '!f() { test "$1" = get && test -n "$PRETEXTBOOK_TOKEN" && printf "username=x-access-token\npassword=%s\n" "$PRETEXTBOOK_TOKEN"; }; f'

# This repository may be owned by a different user than the one in the container.
git config --global --replace-all safe.directory "$ROOT/pretext-testing" "^$ROOT/pretext-testing\$"

clone() { [ -d "$ROOT/$2/.git" ] || git clone "https://github.com/$1.git" "$ROOT/$2"; }
echo "==> cloning repositories"
clone oscarlevin/pretext        pretext
clone PreTeXtBook/pretext-cli   pretext-cli
clone PreTeXtBook/pretext-tools pretext-tools
if ! git -C "$ROOT/pretext" remote get-url upstream >/dev/null 2>&1; then
  git -C "$ROOT/pretext" remote add upstream https://github.com/PreTeXtBook/pretext.git
  git -C "$ROOT/pretext" fetch upstream master
fi

# Claude reads this wherever it is started under /workspaces.
ln -sfn pretext-testing/.devcontainer/workspace-CLAUDE.md "$ROOT/CLAUDE.md"

echo "==> pretext-cli"
cd "$ROOT/pretext-cli"
uv sync --all-extras
uv run playwright install chromium
# liblouis (braille) is a Debian package, which the CLI's environment cannot see
# without this. The base image does the same for its own environment.
echo /usr/lib/python3/dist-packages > "$(uv run python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')/louis.pth"
uv run prefig init || echo "WARNING: 'prefig init' failed; PreFigure diagrams may not build."
bash "$HERE/bin/ptx-link-core"

echo "==> pretext-tools"
cd "$ROOT/pretext-tools"
# One dependency (space_math) is fetched from Git, which npm 12 refuses by default.
npm ci --allow-git=all
npm run build

bash "$HERE/bin/ptx-check" || true
