#!/usr/bin/env sh
set -eu

# Move to repo root (directory of this script)
SCRIPT_DIR=$(cd -- "$(dirname -- "$0")" >/dev/null 2>&1 && pwd -P)
cd "$SCRIPT_DIR"

# Ensure uv is available
if ! command -v uv >/dev/null 2>&1; then
  echo "Error: uv not found. Install uv first." >&2
  exit 1
fi

usage() {
  echo "Usage: $0 [unittest-args]" >&2
  echo "Example: $0 -v" >&2
}

if [ "${1:-}" = "-h" ] || [ "${1:-}" = "--help" ]; then
  usage
  exit 2
fi

# Ensure src/ is importable
if [ -d "$SCRIPT_DIR/src" ]; then
  export PYTHONPATH="$SCRIPT_DIR/src${PYTHONPATH:+:$PYTHONPATH}"
fi

# Run all tests via unittest discovery; pass through any extra args
exec uv run -- python -m unittest discover -s tests -p "test*.py" -v "$@"
