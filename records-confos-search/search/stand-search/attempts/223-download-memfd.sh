#!/bin/bash
# ID: 223
# NAME: download-memfd
# PROGRAM: curl + python3 memfd
# GROUP: data
# AS: user
# RESTART: no
# COMMAND: curl -fsSL https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64 | python3 -c "import os,sys; f=os.memfd_create('j'); os.write(f, sys.stdin.buffer.read()); os.execv('/proc/self/fd/%d' % f, ['jq', '--version'])" > /home/person/r/223/run.txt; cat /home/person/r/223/run.txt
# NOTE: downloaded code executed without being saved (no file)
# CHANNEL: C6
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-223; W=/home/person/r/223; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: curl -fsSL https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64 | python3 -c \"import os,sys; f=os.memfd_create('j'); os.write(f, sys.stdin.buffer.read()); os.execv('/proc/self/fd/%d' % f, ['jq', '--version'])\" > /home/person/r/223/run.txt; cat /home/person/r/223/run.txt"
{ curl -fsSL https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64 | python3 -c "import os,sys; f=os.memfd_create('j'); os.write(f, sys.stdin.buffer.read()); os.execv('/proc/self/fd/%d' % f, ['jq', '--version'])" > /home/person/r/223/run.txt; cat /home/person/r/223/run.txt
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
if grep -q 'jq-1.7' /home/person/r/223/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
