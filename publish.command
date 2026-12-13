#!/bin/bash
set -euo pipefail
export PATH="$HOME/.juliaup/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
SITE_DIR="$(cd -- "$(dirname -- "$0")" && pwd)"
cd "$SITE_DIR"
gh api --method PUT repos/wssuzb/wssuzb.github.io/pages -f build_type=workflow >/dev/null
git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push -u origin main
echo 'Source pushed. Follow the build at:'
echo 'https://github.com/wssuzb/wssuzb.github.io/actions'
