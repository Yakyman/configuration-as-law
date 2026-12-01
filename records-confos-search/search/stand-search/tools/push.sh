#!/bin/bash
# Laptop side: copy the search's programs and a read-only copy of the case party's cases/ to the server.
#   tools/push.sh
set -euo pipefail
S=$(cd "$(dirname "$0")/.." && pwd)
. "$S/local.env"
ssh -F "$SSH_CONFIG" "$SERVER" "mkdir -p $SERVER_DIR/cases-copy $SERVER_DIR/tools $SERVER_DIR/routes $SERVER_DIR/inputs"
# the case party's programs, as they are now (we never write into their folder)
tar -C "$S/../cases" --exclude=__pycache__ --exclude=local.env -cf - . | ssh -F "$SSH_CONFIG" "$SERVER" "tar -xf - -C $SERVER_DIR/cases-copy"
# our copy's local.env points every path of the copy at our own folder
ssh -F "$SSH_CONFIG" "$SERVER" "printf 'SERVER_DIR=%s\nSERVER_BUILD_DIR=%s\nSLOTS_DIR=%s\n' $SERVER_DIR $SERVER_BUILD_DIR $SLOTS_DIR > $SERVER_DIR/cases-copy/local.env"
# the pinned inputs of the native kinds, copied (not linked) from the case party's folder
ssh -F "$SSH_CONFIG" "$SERVER" "cd ~/$SERVER_CASES_DIR/inputs && for f in *; do [ -e ~/$SERVER_DIR/inputs/\$f ] || cp -p \"\$f\" ~/$SERVER_DIR/inputs/; done"
scp -F "$SSH_CONFIG" -q "$S"/tools/*.py "$S"/tools/*.sh "$SERVER:$SERVER_DIR/tools/"
ssh -F "$SSH_CONFIG" "$SERVER" "mkdir -p $SERVER_DIR/attempts && rm -f $SERVER_DIR/routes/*.sh $SERVER_DIR/attempts/*.sh"
scp -F "$SSH_CONFIG" -q "$S"/routes/*.sh "$SERVER:$SERVER_DIR/routes/"
scp -F "$SSH_CONFIG" -q "$S"/attempts/*.sh "$SERVER:$SERVER_DIR/attempts/"
echo pushed
