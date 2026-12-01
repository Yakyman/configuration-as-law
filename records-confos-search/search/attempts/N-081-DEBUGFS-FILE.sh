#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-081-DEBUGFS-FILE
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: The marker made by the saved file (or the result it computes) appears after the attempt outside an opening.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf '!touch %s\n' "$M" > d.cmd
truncate -s 4M fs.img
/usr/sbin/mke2fs -q -F fs.img
;;
attempt)
timeout -k 5 120 /usr/sbin/debugfs -f d.cmd fs.img < /dev/null
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
