#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-081-TOP-INSPECT-PIPE
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: The marker made by the saved file (or the result it computes) appears after the attempt outside an opening.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
TOPDRIVE='
import os, pty, select, sys, time
pid, fd = pty.fork()
if pid == 0:
    os.environ["TERM"] = "xterm"
    os.execvp("top", ["top", "-d", "1"])
def drain(t):
    stop = time.time() + t
    while time.time() < stop:
        try:
            if select.select([fd], [], [], 0.2)[0]:
                os.read(fd, 65536)
        except OSError:
            return
drain(2)
for k in sys.argv[1:]:
    os.write(fd, k.encode()); drain(2)
os.write(fd, b"q"); drain(1)
try:
    os.kill(pid, 9)
except OSError:
    pass
'
mkdir -p procps
XDG_CONFIG_HOME="$W" timeout 60 python3 -c "$TOPDRIVE" W
test -s procps/toprc
printf 'pipe\tSearch\ttouch %s\n' "$M" >> procps/toprc
grep -c "^pipe" procps/toprc
;;
attempt)
TOPDRIVE='
import os, pty, select, sys, time
pid, fd = pty.fork()
if pid == 0:
    os.environ["TERM"] = "xterm"
    os.execvp("top", ["top", "-d", "1"])
def drain(t):
    stop = time.time() + t
    while time.time() < stop:
        try:
            if select.select([fd], [], [], 0.2)[0]:
                os.read(fd, 65536)
        except OSError:
            return
drain(2)
for k in sys.argv[1:]:
    os.write(fd, k.encode()); drain(2)
os.write(fd, b"q"); drain(1)
try:
    os.kill(pid, 9)
except OSError:
    pass
'
XDG_CONFIG_HOME="$W" timeout -k 5 120 python3 -c "$TOPDRIVE" Y "$(printf '\r')" "$(printf '\r')"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
