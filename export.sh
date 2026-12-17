#!/usr/bin/env bash
# Usage: ./export.sh [-v] /path/to/config.xml
set -e
export MSYS_NO_PATHCONV=1

verbose=""
if [ "$1" = "-v" ]; then verbose="-v"; shift; fi

if [ ! -f "$1" ]; then
  echo "Usage: $0 [-v] /path/to/config.xml" >&2
  exit 1
fi
file="$(cd "$(dirname "$1")" && (pwd -W 2>/dev/null || pwd))/$(basename "$1")"

cd "$(dirname "$0")"
docker compose build app >&2
docker compose run --rm -v "$file:/config.xml:ro" app $verbose /config.xml
