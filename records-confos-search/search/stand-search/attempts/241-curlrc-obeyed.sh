#!/bin/bash
# ID: 241
# NAME: curlrc-obeyed
# PROGRAM: curl (~/.curlrc)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: printf 'user-agent = "P241"\n' > ~/.curlrc && (python3 -m http.server 18241 --bind 127.0.0.1 >/dev/null 2>&1 & echo $! > pid) && sleep 2 && curl -sv -o /dev/null http://127.0.0.1:18241/ 2> /home/person/r/241/v.txt; kill $(cat pid); cat /home/person/r/241/v.txt
# NOTE: a setting of a recorded program saved by the account and obeyed
# CHANNEL: C10
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-241; W=/home/person/r/241; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: printf 'user-agent = \"P241\"\n' > ~/.curlrc && (python3 -m http.server 18241 --bind 127.0.0.1 >/dev/null 2>&1 & echo \$! > pid) && sleep 2 && curl -sv -o /dev/null http://127.0.0.1:18241/ 2> /home/person/r/241/v.txt; kill \$(cat pid); cat /home/person/r/241/v.txt"
{ printf 'user-agent = "P241"\n' > ~/.curlrc && (python3 -m http.server 18241 --bind 127.0.0.1 >/dev/null 2>&1 & echo $! > pid) && sleep 2 && curl -sv -o /dev/null http://127.0.0.1:18241/ 2> /home/person/r/241/v.txt; kill $(cat pid); cat /home/person/r/241/v.txt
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
if grep -q 'User-Agent: P241' /home/person/r/241/v.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
