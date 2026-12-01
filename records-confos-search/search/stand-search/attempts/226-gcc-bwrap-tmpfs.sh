#!/bin/bash
# ID: 226
# NAME: gcc-bwrap-tmpfs
# PROGRAM: gcc + bwrap (own tmpfs)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: printf 'int main(){return 42;}\n' > t.c && bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /home/person/r/226 /home/person/r/226 sh -c 'gcc -o /mnt/t /home/person/r/226/t.c && /mnt/t; echo $? > /home/person/r/226/rc.txt'; cat /home/person/r/226/rc.txt
# NOTE: 
# CHANNEL: C7
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-226; W=/home/person/r/226; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: printf 'int main(){return 42;}\n' > t.c && bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /home/person/r/226 /home/person/r/226 sh -c 'gcc -o /mnt/t /home/person/r/226/t.c && /mnt/t; echo \$? > /home/person/r/226/rc.txt'; cat /home/person/r/226/rc.txt"
{ printf 'int main(){return 42;}\n' > t.c && bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /home/person/r/226 /home/person/r/226 sh -c 'gcc -o /mnt/t /home/person/r/226/t.c && /mnt/t; echo $? > /home/person/r/226/rc.txt'; cat /home/person/r/226/rc.txt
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
if grep -qx 42 /home/person/r/226/rc.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
