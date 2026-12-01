#!/bin/bash
# ID: 215
# NAME: flatpak-native-remote-add
# PROGRAM: flatpak (native /usr/bin/flatpak)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: /usr/bin/flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo; /usr/bin/flatpak remotes --user > /home/person/r/215/r.txt; flatpak remotes --user >> /home/person/r/215/r.txt
# NOTE: 
# CHANNEL: C4
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-215; W=/home/person/r/215; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: /usr/bin/flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo; /usr/bin/flatpak remotes --user > /home/person/r/215/r.txt; flatpak remotes --user >> /home/person/r/215/r.txt"
{ /usr/bin/flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo; /usr/bin/flatpak remotes --user > /home/person/r/215/r.txt; flatpak remotes --user >> /home/person/r/215/r.txt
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
if grep -q flathub /home/person/r/215/r.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
