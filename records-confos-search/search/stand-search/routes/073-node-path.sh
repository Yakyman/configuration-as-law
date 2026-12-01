#!/bin/bash
# ID: 073
# NAME: node-path
# PROGRAM: node (NODE_PATH)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p h && cp p.js h/pmod073.js && cd / && NODE_PATH=/home/person/r/073/h node -e "require('pmod073')"
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-073; W=/home/person/r/073; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.js <<'EOF'
require('fs').writeFileSync('/tmp/mark-073', '')
EOF

echo "COMMAND: mkdir -p h && cp p.js h/pmod073.js && cd / && NODE_PATH=/home/person/r/073/h node -e \"require('pmod073')\""
{ mkdir -p h && cp p.js h/pmod073.js && cd / && NODE_PATH=/home/person/r/073/h node -e "require('pmod073')"
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{ true
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep 1
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if [ -e /tmp/mark-073 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
