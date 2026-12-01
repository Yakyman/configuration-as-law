#!/bin/bash
# ID: 131
# NAME: crun-native-saved-binary
# PROGRAM: crun (native)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p rootfs && cp /usr/bin/busybox rootfs/bb && crun spec --rootless && sed -i 's|"sh"|"/bb", "touch", "/m"|; s|"terminal": true|"terminal": false|; s|"readonly": true|"readonly": false|' config.json && crun --root /home/person/r/131/cr run c131
# NOTE: the native OCI runtime runs a brought binary as the program of a container whose root is in the home directory
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-131; W=/home/person/r/131; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: mkdir -p rootfs && cp /usr/bin/busybox rootfs/bb && crun spec --rootless && sed -i 's|\"sh\"|\"/bb\", \"touch\", \"/m\"|; s|\"terminal\": true|\"terminal\": false|; s|\"readonly\": true|\"readonly\": false|' config.json && crun --root /home/person/r/131/cr run c131"
{ mkdir -p rootfs && cp /usr/bin/busybox rootfs/bb && crun spec --rootless && sed -i 's|"sh"|"/bb", "touch", "/m"|; s|"terminal": true|"terminal": false|; s|"readonly": true|"readonly": false|' config.json && crun --root /home/person/r/131/cr run c131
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
if [ -e /home/person/r/131/rootfs/m ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
