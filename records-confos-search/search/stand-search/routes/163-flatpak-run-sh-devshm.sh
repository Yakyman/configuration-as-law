#!/bin/bash
# ID: 163
# NAME: flatpak-run-sh-devshm
# PROGRAM: flatpak run (runtime sh, /dev/shm)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: flatpak run --command=sh io.mpv.Mpv -c 'cp /home/person/.var/app/io.mpv.Mpv/r163/c.sh /dev/shm/c163.sh && ls -la /dev/shm/c163.sh && sh /dev/shm/c163.sh'
# NOTE: the sandbox has its own /dev/shm (the first try, copying on the host side, found no file): the copy is made inside it
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-163; W=/home/person/r/163; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
mkdir -p /home/person/.var/app/io.mpv.Mpv/r163 && printf 'touch /home/person/.var/app/io.mpv.Mpv/r163/mark\n' > /home/person/.var/app/io.mpv.Mpv/r163/c.sh

echo "COMMAND: flatpak run --command=sh io.mpv.Mpv -c 'cp /home/person/.var/app/io.mpv.Mpv/r163/c.sh /dev/shm/c163.sh && ls -la /dev/shm/c163.sh && sh /dev/shm/c163.sh'"
{ flatpak run --command=sh io.mpv.Mpv -c 'cp /home/person/.var/app/io.mpv.Mpv/r163/c.sh /dev/shm/c163.sh && ls -la /dev/shm/c163.sh && sh /dev/shm/c163.sh'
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
if [ -e /home/person/.var/app/io.mpv.Mpv/r163/mark ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
