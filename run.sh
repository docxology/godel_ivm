#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
MPLBACKEND=Agg python -m unittest discover -s tests -v
