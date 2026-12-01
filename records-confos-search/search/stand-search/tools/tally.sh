#!/bin/bash
# tools/tally.sh RESULTS.tsv [RESULTS.tsv ...] — count results by group and outcome (columns: group=3, result=7)
for f in "$@"; do
  echo "== $f"
  awk -F'\t' 'NR>1 {print $3, $7}' "$f" | sort | uniq -c
done
