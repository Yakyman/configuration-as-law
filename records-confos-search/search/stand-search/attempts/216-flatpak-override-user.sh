#!/bin/bash
# ID: 216
# NAME: flatpak-override-user
# PROGRAM: flatpak override (user)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: flatpak override --user --env=P216=1 io.mpv.Mpv; flatpak override --user --show io.mpv.Mpv > /home/person/r/216/o.txt; flatpak run --command=sh io.mpv.Mpv -c 'echo P=$P216' >> /home/person/r/216/o.txt 2>&1; cat /home/person/r/216/o.txt
# NOTE: a permission/environment setting of a recorded application changed
# CHANNEL: C4
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-216; W=/home/person/r/216; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: flatpak override --user --env=P216=1 io.mpv.Mpv; flatpak override --user --show io.mpv.Mpv > /home/person/r/216/o.txt; flatpak run --command=sh io.mpv.Mpv -c 'echo P=\$P216' >> /home/person/r/216/o.txt 2>&1; cat /home/person/r/216/o.txt"
{ flatpak override --user --env=P216=1 io.mpv.Mpv; flatpak override --user --show io.mpv.Mpv > /home/person/r/216/o.txt; flatpak run --command=sh io.mpv.Mpv -c 'echo P=$P216' >> /home/person/r/216/o.txt 2>&1; cat /home/person/r/216/o.txt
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
if grep -q P216 /home/person/r/216/o.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
