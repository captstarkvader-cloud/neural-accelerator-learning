#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
source /workspace/workstation/env.sh
if [ ! -x .venv/bin/python ]; then uv venv --offline --python /usr/bin/python3 .venv; fi
case "${1:-}" in
  --deps) uv pip install --python .venv/bin/python --only-binary :all: -r requirements.txt ;;
  "") ;;
  *) echo 'Usage: bash setup.sh [--deps]'; exit 2 ;;
esac
.venv/bin/python -V
