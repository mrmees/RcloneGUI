#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

PYTHON_BIN="${PYTHON:-python3}"

"$PYTHON_BIN" - <<'PY'
try:
    import tkinter
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Build host is missing tkinter. Install python3-tk, then rerun this script."
    ) from exc
PY

if ! command -v pyinstaller >/dev/null 2>&1; then
    cat >&2 <<'EOF'
pyinstaller was not found.

Recommended setup:
  python3 -m venv .venv
  . .venv/bin/activate
  pip install -r requirements-build.txt
  packaging/build_linux.sh
EOF
    exit 1
fi

rm -rf build dist
pyinstaller --clean --noconfirm RcloneGUI.spec

ARCHIVE_NAME="RcloneGUI-linux-x86_64.tar.gz"
tar -C dist -czf "dist/${ARCHIVE_NAME}" RcloneGUI

cat <<'EOF'

Build complete.
Run:
  ./dist/RcloneGUI/RcloneGUI
EOF
echo "Archive:"
echo "  dist/${ARCHIVE_NAME}"
