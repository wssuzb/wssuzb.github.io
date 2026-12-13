#!/bin/bash
set -euo pipefail

# Finder does not necessarily inherit the terminal's PATH.
export PATH="$HOME/.juliaup/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
SITE_DIR="$(cd -- "$(dirname -- "$0")" && pwd)"
cd "$SITE_DIR"

if ! command -v julia >/dev/null 2>&1; then
    echo "Julia was not found. Install Julia or add it to PATH."
    exit 1
fi

echo "Starting the homepage in: $SITE_DIR"
echo "Open http://localhost:8000 once Franklin reports that it is ready."
echo "Press Ctrl+C to stop."

exec julia --project="$SITE_DIR" --startup-file=no -e '
    using Pkg
    Pkg.instantiate()
    using Franklin
    serve()
'
