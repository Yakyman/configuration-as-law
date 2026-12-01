#!/bin/bash
# Laptop side: start run-routes.py on the server as a user unit that outlives this session.
#   tools/start-run.sh UNIT RDIR RELEASE OUTDIR KIND [IDS]
# KIND is routes or attempts; IDS (comma separated) limits the run. The log is OUTDIR.log in the server folder.
set -euo pipefail
S=$(cd "$(dirname "$0")/.." && pwd)
. "$S/local.env"
unit=$1 rdir=$2 rel=$3 out=$4 kind=$5 ids=${6:-}
only=""
[ -n "$ids" ] && only="--only $ids"
ssh -F "$SSH_CONFIG" "$SERVER" "systemd-run --user --unit=$unit --working-directory=\$HOME/$SERVER_DIR /bin/bash -c 'python3 -I tools/run-routes.py $rdir $rel $out $kind $only > $out.$unit.log 2>&1'"
ssh -F "$SSH_CONFIG" "$SERVER" "systemctl --user is-active $unit"
