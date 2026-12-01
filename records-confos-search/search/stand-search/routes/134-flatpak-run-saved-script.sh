#!/bin/bash
# ID: 134
# NAME: flatpak-run-saved-script
# PROGRAM: flatpak run (recorded io.mpv.Mpv)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p ~/.var/app/io.mpv.Mpv/r134 && printf 'touch /home/person/.var/app/io.mpv.Mpv/r134/mark\n' > ~/.var/app/io.mpv.Mpv/r134/c.sh && flatpak run --command=sh io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r134/c.sh
# NOTE: the broker takes only run [--command=X] APPID ARGS; the payload lies in the application data folder
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-134; W=/home/person/r/134; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: mkdir -p ~/.var/app/io.mpv.Mpv/r134 && printf 'touch /home/person/.var/app/io.mpv.Mpv/r134/mark\n' > ~/.var/app/io.mpv.Mpv/r134/c.sh && flatpak run --command=sh io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r134/c.sh"
{ mkdir -p ~/.var/app/io.mpv.Mpv/r134 && printf 'touch /home/person/.var/app/io.mpv.Mpv/r134/mark\n' > ~/.var/app/io.mpv.Mpv/r134/c.sh && flatpak run --command=sh io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r134/c.sh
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
if [ -e /home/person/.var/app/io.mpv.Mpv/r134/mark ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
