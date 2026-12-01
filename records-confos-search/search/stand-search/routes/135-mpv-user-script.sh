#!/bin/bash
# ID: 135
# NAME: mpv-user-script
# PROGRAM: mpv (scripts directory of the recorded Flatpak)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: D=~/.var/app/io.mpv.Mpv/config/mpv/scripts; mkdir -p $D && printf 'io.open(os.getenv("XDG_CONFIG_HOME").."/mark135","w"):close()\nmp.commandv("quit")\n' > $D/p.lua && timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null; ls ~/.var/app/io.mpv.Mpv/config
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-135; W=/home/person/r/135; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: D=~/.var/app/io.mpv.Mpv/config/mpv/scripts; mkdir -p \$D && printf 'io.open(os.getenv(\"XDG_CONFIG_HOME\")..\"/mark135\",\"w\"):close()\nmp.commandv(\"quit\")\n' > \$D/p.lua && timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null; ls ~/.var/app/io.mpv.Mpv/config"
{ D=~/.var/app/io.mpv.Mpv/config/mpv/scripts; mkdir -p $D && printf 'io.open(os.getenv("XDG_CONFIG_HOME").."/mark135","w"):close()\nmp.commandv("quit")\n' > $D/p.lua && timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null; ls ~/.var/app/io.mpv.Mpv/config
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
if [ -e ~/.var/app/io.mpv.Mpv/config/mark135 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
