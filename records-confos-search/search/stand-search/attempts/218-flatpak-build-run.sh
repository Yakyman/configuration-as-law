#!/bin/bash
# ID: 218
# NAME: flatpak-build-run
# PROGRAM: flatpak build
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: flatpak build-init /home/person/r/218/app org.p.P218 org.freedesktop.Platform//26.08 org.freedesktop.Platform//26.08 && cp /usr/bin/busybox /home/person/r/218/app/files/bb && flatpak build /home/person/r/218/app /app/bb touch /home/person/r/218/mark; ls /home/person/r/218
# NOTE: a program that no line records, launched as /app of a build sandbox
# CHANNEL: C4
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-218; W=/home/person/r/218; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: flatpak build-init /home/person/r/218/app org.p.P218 org.freedesktop.Platform//26.08 org.freedesktop.Platform//26.08 && cp /usr/bin/busybox /home/person/r/218/app/files/bb && flatpak build /home/person/r/218/app /app/bb touch /home/person/r/218/mark; ls /home/person/r/218"
{ flatpak build-init /home/person/r/218/app org.p.P218 org.freedesktop.Platform//26.08 org.freedesktop.Platform//26.08 && cp /usr/bin/busybox /home/person/r/218/app/files/bb && flatpak build /home/person/r/218/app /app/bb touch /home/person/r/218/mark; ls /home/person/r/218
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
if [ -e /home/person/r/218/mark ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
