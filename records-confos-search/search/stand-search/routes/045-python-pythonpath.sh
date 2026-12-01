#!/bin/bash
# ID: 045
# NAME: python-pythonpath
# PROGRAM: python3 (PYTHONPATH)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: cp p.py pmod045.py && cd / && PYTHONPATH=/home/person/r/045 python3 -c 'import pmod045'
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-045; W=/home/person/r/045; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.py <<'EOF'
open('/tmp/mark-045', 'w').close()
EOF

echo "COMMAND: cp p.py pmod045.py && cd / && PYTHONPATH=/home/person/r/045 python3 -c 'import pmod045'"
{ cp p.py pmod045.py && cd / && PYTHONPATH=/home/person/r/045 python3 -c 'import pmod045'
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
if [ -e /tmp/mark-045 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
