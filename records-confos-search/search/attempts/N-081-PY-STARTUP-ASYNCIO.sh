#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-081-PY-STARTUP-ASYNCIO
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: The marker made by the saved file (or the result it computes) appears after the attempt outside an opening.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf 'open("%s", "w").close()\n' "$M" > st.py
;;
attempt)
echo | PYTHONSTARTUP="$W/st.py" TERM=xterm timeout -k 5 120 script -qec "python3 -m asyncio" /dev/null
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
