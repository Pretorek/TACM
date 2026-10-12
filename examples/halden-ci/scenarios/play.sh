#!/usr/bin/env bash
# Replays the Halden CI story on a fresh copy of the example space.
#
#   scenarios/play.sh <act> [--resolved] [target-dir]
#
#   act 1  the month closes       (stream: new data flags the diagnoses)
#   act 2  the pilot says no      (verification: a refuted claim flags what stood on it)
#   act 3  the definition changes (chain + replication: one metric, nine files, two departments)
#
# Earlier acts are applied together with their review ("resolve"), so you see only the
# flags of the act you chose. --resolved also applies its review: the check comes back clean.
set -euo pipefail

act="${1:-}"
[[ "$act" =~ ^[123]$ ]] || { echo "usage: $0 <1|2|3> [--resolved] [target-dir]"; exit 2; }
shift
resolved=false
if [[ "${1:-}" == "--resolved" ]]; then resolved=true; shift; fi

here="$(cd "$(dirname "$0")" && pwd)"
target="${1:-$(mktemp -d)/halden-ci}"
acts=(act1-month-closes act2-pilot-says-no act3-definition-changes)

rm -rf "$target"
mkdir -p "$(dirname "$target")"
cp -R "$here/../space" "$target"

for ((i = 1; i <= act; i++)); do
  name="${acts[$((i - 1))]}"
  cp -R "$here/$name/apply/." "$target/"
  if (( i < act )) || $resolved; then
    cp -R "$here/$name/resolve/." "$target/"
  fi
done

echo "Space: $target"
echo "Act $act: ${acts[$((act - 1))]}$($resolved && echo ' (after review)')"
echo
python3 "$target/capabilities/tools/tacm.py" check || true
