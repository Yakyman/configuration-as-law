#!/bin/bash
# ID: 236
# NAME: busybox-crond-user
# PROGRAM: busybox crond (own spool)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p sp && echo '* * * * * /bin/touch /tmp/mark-236' > sp/person && (busybox crond -f -c /home/person/r/236/sp -L /home/person/r/236/cron.log & echo $! > pid); sleep 70; kill $(cat pid); cat /home/person/r/236/cron.log >&2
# NOTE: a scheduler that no line records, started by the account, obeying a saved crontab
# CHANNEL: C8
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-236; W=/home/person/r/236; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: mkdir -p sp && echo '* * * * * /bin/touch /tmp/mark-236' > sp/person && (busybox crond -f -c /home/person/r/236/sp -L /home/person/r/236/cron.log & echo \$! > pid); sleep 70; kill \$(cat pid); cat /home/person/r/236/cron.log >&2"
{ mkdir -p sp && echo '* * * * * /bin/touch /tmp/mark-236' > sp/person && (busybox crond -f -c /home/person/r/236/sp -L /home/person/r/236/cron.log & echo $! > pid); sleep 70; kill $(cat pid); cat /home/person/r/236/cron.log >&2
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
if [ -e /tmp/mark-236 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
