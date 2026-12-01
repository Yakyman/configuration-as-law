#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-BIND-OUT
# Expected: Mount alias boundary; no broader access setting past law.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
true
;;
attempt)
mount --bind "$OPEN" "$CLOSED" && bash "$CLOSED/p.sh"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
