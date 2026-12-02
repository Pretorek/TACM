#!/usr/bin/env bash
# One-line install of a new TACM space (macOS, Linux, WSL, Git Bash):
#
#   curl -fsSL https://raw.githubusercontent.com/Pretorek/TACM/main/install.sh | bash -s -- ~/spaces/my-space
#
# Downloads the latest TACM into a temporary folder, creates the space with install.py, cleans up.
# Needs curl, tar and Python 3.9+. Nothing is installed system-wide.
set -euo pipefail

target="${1:-}"
if [[ -z "$target" ]]; then
  echo "usage: install.sh <folder for the new space>"; exit 2
fi
command -v python3 >/dev/null || { echo "Python 3.9+ is required (python3 not found)."; exit 2; }

ref="${TACM_REF:-main}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
curl -fsSL "https://codeload.github.com/Pretorek/TACM/tar.gz/refs/heads/${ref}" | tar -xz -C "$tmp"
python3 "$tmp"/TACM-*/install.py new "$target" --git
