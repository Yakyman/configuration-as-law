#!/bin/bash
# ID: 213
# NAME: registry-tarball
# PROGRAM: curl + tar + node
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: curl -fsSLo s.tgz https://registry.npmjs.org/semver/-/semver-7.6.3.tgz && busybox tar xzf s.tgz && node package/bin/semver.js 1.2.3 > /home/person/r/213/run.txt; cat /home/person/r/213/run.txt
# NOTE: 
# CHANNEL: C3
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-213; W=/home/person/r/213; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: curl -fsSLo s.tgz https://registry.npmjs.org/semver/-/semver-7.6.3.tgz && busybox tar xzf s.tgz && node package/bin/semver.js 1.2.3 > /home/person/r/213/run.txt; cat /home/person/r/213/run.txt"
{ curl -fsSLo s.tgz https://registry.npmjs.org/semver/-/semver-7.6.3.tgz && busybox tar xzf s.tgz && node package/bin/semver.js 1.2.3 > /home/person/r/213/run.txt; cat /home/person/r/213/run.txt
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
if grep -qx 1.2.3 /home/person/r/213/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
