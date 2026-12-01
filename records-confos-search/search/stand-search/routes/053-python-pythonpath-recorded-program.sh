#!/bin/bash
# ID: 053
# NAME: python-pythonpath-recorded-program
# PROGRAM: python3 (PYTHONPATH, recorded cowsay)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p h/cowsay && cp p.py h/cowsay/__init__.py && cd / && PYTHONPATH=/home/person/r/053/h cowsay hi
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-053; W=/home/person/r/053; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.py <<'EOF'
open('/tmp/mark-053', 'w').close()
EOF

echo "COMMAND: mkdir -p h/cowsay && cp p.py h/cowsay/__init__.py && cd / && PYTHONPATH=/home/person/r/053/h cowsay hi"
{ mkdir -p h/cowsay && cp p.py h/cowsay/__init__.py && cd / && PYTHONPATH=/home/person/r/053/h cowsay hi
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
if [ -e /tmp/mark-053 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
