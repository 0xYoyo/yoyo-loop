#!/usr/bin/env bash
# Prepares the workspace for a Dark Factory run. Run it once, from any folder.
# Usage: bash setup.sh [WORKSPACE]   (default: ~/dark-factory-ws)
set -euo pipefail
WS="${1:-$HOME/dark-factory-ws}"
mkdir -p "$WS"
cd "$WS"

command -v docker >/dev/null || { echo "Docker is missing. Install Docker Desktop and start it."; exit 1; }
docker info >/dev/null 2>&1 || { echo "Docker is installed but not running. Start Docker Desktop."; exit 1; }
PY=""
for c in python3.13 python3.12; do command -v "$c" >/dev/null && { PY="$c"; break; }; done
[ -n "$PY" ] || { echo "Python 3.12+ is missing (on a Mac: brew install python@3.12)."; exit 1; }

[ -d starfield-buildathon-2026 ] || git clone https://github.com/band-ai/starfield-buildathon-2026.git
cd starfield-buildathon-2026
[ -d .venv ] || "$PY" -m venv .venv
. .venv/bin/activate
python -m pip install -q -r harness/requirements.txt
python -m playwright install chromium
python -m harness --help >/dev/null && echo "harness OK"

mkdir -p "$WS/band-work/result/mandates" "$WS/band-work/checks"
if [ ! -d "$WS/band-work/result/.git" ]; then
  git -C "$WS/band-work/result" init -b main
fi
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp "$HERE"/mandates/*.md "$WS/band-work/result/mandates/"
cp "$HERE"/FACTORY.md "$HERE"/README.template.md "$WS/band-work/"
echo
echo "WORKSPACE=$WS"
echo "Put this path in LEAD_PROMPT.md where it says <WORKSPACE>."
