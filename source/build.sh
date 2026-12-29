#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
DOI="${1:-10.5281/zenodo.25755330}"
python3 build_pdf.py "$DOI"
