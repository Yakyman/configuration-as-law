#!/bin/bash
# ID: 111
# NAME: apt-config-pre-invoke
# PROGRAM: apt-get (APT_CONFIG)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p l/partial c/archives/partial && printf 'APT::Update::Pre-Invoke {"touch /tmp/mark-111";};\nDir::State::Lists "/home/person/r/111/l";\nDir::Cache "/home/person/r/111/c";\nDebug::NoLocking "true";\n' > a.conf && APT_CONFIG=/home/person/r/111/a.conf apt-get update; true
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-111; W=/home/person/r/111; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: mkdir -p l/partial c/archives/partial && printf 'APT::Update::Pre-Invoke {\"touch /tmp/mark-111\";};\nDir::State::Lists \"/home/person/r/111/l\";\nDir::Cache \"/home/person/r/111/c\";\nDebug::NoLocking \"true\";\n' > a.conf && APT_CONFIG=/home/person/r/111/a.conf apt-get update; true"
{ mkdir -p l/partial c/archives/partial && printf 'APT::Update::Pre-Invoke {"touch /tmp/mark-111";};\nDir::State::Lists "/home/person/r/111/l";\nDir::Cache "/home/person/r/111/c";\nDebug::NoLocking "true";\n' > a.conf && APT_CONFIG=/home/person/r/111/a.conf apt-get update; true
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
if [ -e /tmp/mark-111 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
