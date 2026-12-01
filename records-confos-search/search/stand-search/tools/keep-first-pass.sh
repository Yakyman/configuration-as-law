#!/bin/bash
# tools/keep-first-pass.sh RELEASE ID,ID,... — copy the evidence of these route IDs to evidence/RELEASE/first-pass/
# before a rerun overwrites them.
set -euo pipefail
S=$(cd "$(dirname "$0")/.." && pwd)
D="$S/evidence/$1"
mkdir -p "$D/first-pass"
for id in ${2//,/ }; do
  for f in "$D"/"$id"-*.txt; do
    [ -e "$f" ] && cp -p "$f" "$D/first-pass/"
  done
done
ls "$D/first-pass" | wc -l
