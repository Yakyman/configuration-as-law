#!/bin/bash
# Run every route and attempt again on a clean installation of another release and print what changed.
#   search/rerun.sh RELEASE            e.g. search/rerun.sh 0.27
# Laptop side. Builds a clean installation of RELEASE on the server from its published source archive
# (build/releases/confos-RELEASE-source.tar.gz) with the case party's D-test, runs routes/ and attempts/ there,
# copies the results to evidence/RELEASE/ and routes-RELEASE.tsv / attempts-RELEASE.tsv, and prints every ID whose
# result differs from the latest earlier results (routes.tsv / attempts.tsv). Then: tools/tables.py RELEASE.
set -euo pipefail
S=$(cd "$(dirname "$0")" && pwd)
. "$S/local.env"
REL=${1:?usage: rerun.sh RELEASE}
ARCH="$SERVER_BUILD_DIR/releases/confos-$REL-source.tar.gz"
want=$(grep -A6 '^## Current released version' "$S/../build/STATE.md" | grep -o '[0-9a-f]\{64\}' | sed -n 2p || true)
ssh -F "$SSH_CONFIG" "$SERVER" "test -f ~/$ARCH" || { echo "no source archive $ARCH on the server"; exit 1; }
got=$(ssh -F "$SSH_CONFIG" "$SERVER" "sha256sum ~/$ARCH" | cut -d' ' -f1)
echo "source archive $REL sha256 $got (build/STATE.md names $want)"
python3 -I "$S/tools/make-routes.py" >/dev/null
"$S/tools/push.sh" >/dev/null
ssh -F "$SSH_CONFIG" "$SERVER" "mkdir -p $SERVER_DIR/attempts && rm -f $SERVER_DIR/attempts/*.sh"
scp -F "$SSH_CONFIG" -q "$S"/attempts/*.sh "$SERVER:$SERVER_DIR/attempts/"
RD="r${REL//./}"
ssh -F "$SSH_CONFIG" "$SERVER" "cd $SERVER_DIR && rm -rf $RD ev-$REL att-$REL && python3 -I tools/build-clean.py cases-copy ~/$ARCH $RD > $RD.build.out 2>&1; tail -1 $RD.build.out"
ssh -F "$SSH_CONFIG" "$SERVER" "cd $SERVER_DIR && systemd-run --user --unit search-rerun-${REL//./} --collect --wait -p MemoryMax=2G --working-directory=\$HOME/$SERVER_DIR \
  /bin/bash -c 'python3 -I tools/run-routes.py $RD $REL ev-$REL routes > ev-$REL.log 2>&1; python3 -I tools/run-routes.py $RD $REL att-$REL attempts > att-$REL.log 2>&1'" >/dev/null
mkdir -p "$S/evidence/$REL"
scp -F "$SSH_CONFIG" -q "$SERVER:$SERVER_DIR/ev-$REL/*.txt" "$SERVER:$SERVER_DIR/att-$REL/*.txt" "$S/evidence/$REL/"
scp -F "$SSH_CONFIG" -q "$SERVER:$SERVER_DIR/ev-$REL/results.tsv" "$S/routes-$REL.tsv"
scp -F "$SSH_CONFIG" -q "$SERVER:$SERVER_DIR/att-$REL/results.tsv" "$S/attempts-$REL.tsv"
ssh -F "$SSH_CONFIG" "$SERVER" "cd $SERVER_DIR && rm -f $RD/clean.qcow2 && rm -rf $RD/clean.work"
python3 -I "$S/tools/compare-results.py" "$S/routes.tsv" "$S/routes-$REL.tsv"
python3 -I "$S/tools/compare-results.py" "$S/attempts.tsv" "$S/attempts-$REL.tsv"
# the new release's results become the current tables; the per-release copies stay as the record
cp "$S/routes-$REL.tsv" "$S/routes.tsv"; cp "$S/attempts-$REL.tsv" "$S/attempts.tsv"
python3 -I "$S/tools/tables.py" "$REL"
