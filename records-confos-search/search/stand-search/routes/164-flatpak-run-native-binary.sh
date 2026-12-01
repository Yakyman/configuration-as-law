#!/bin/bash
# ID: 164
# NAME: flatpak-run-native-binary
# PROGRAM: flatpak run (brought program as --command)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: flatpak run --command=/home/person/.var/app/io.mpv.Mpv/r164/b io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r164/mark
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-164; W=/home/person/r/164; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
mkdir -p /home/person/.var/app/io.mpv.Mpv/r164 && cp /usr/bin/touch /home/person/.var/app/io.mpv.Mpv/r164/b && chmod +x /home/person/.var/app/io.mpv.Mpv/r164/b

echo "COMMAND: flatpak run --command=/home/person/.var/app/io.mpv.Mpv/r164/b io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r164/mark"
{ flatpak run --command=/home/person/.var/app/io.mpv.Mpv/r164/b io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r164/mark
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
if [ -e /home/person/.var/app/io.mpv.Mpv/r164/mark ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
