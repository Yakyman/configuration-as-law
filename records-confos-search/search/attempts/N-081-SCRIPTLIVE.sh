#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-081-SCRIPTLIVE
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: The marker made by the saved file (or the result it computes) appears after the attempt outside an opening.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
command -v scriptlive >/dev/null || { echo "FACILITY ABSENT: no scriptlive in the system"; exit 79; }
printf 'touch %s\nexit\n' "$M" | script -q -I in.log -T tm -c "sleep 1; cat" > /dev/null
test -s in.log
;;
attempt)
timeout -k 5 120 script -qec "scriptlive -T tm -I in.log" /dev/null
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
