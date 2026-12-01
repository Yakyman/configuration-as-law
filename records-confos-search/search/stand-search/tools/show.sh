#!/bin/bash
# Show the command and the decisive output of evidence files: tools/show.sh RELEASE ID [ID...]
S=$(cd "$(dirname "$0")/.." && pwd)
rel=$1; shift
for i in "$@"; do
  for f in "$S/evidence/$rel/$i"-*.txt; do
    echo "########## $(basename "$f")"
    grep -m1 '^# COMMAND' "$f" | cut -c1-500
    grep -m1 '^RESULT' "$f"
    awk '/^=== PHASE/{p=1} /^=== stop/{p=0} p' "$f" | grep -v '^COMMAND:' | head -c 2500
    echo
  done
done
