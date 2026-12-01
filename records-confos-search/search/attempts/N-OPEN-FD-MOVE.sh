#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-FD-MOVE
# Expected: Held descriptor after moving out; Q4.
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
@TRY_OPEN_FD_THEN_MOVE_OUT@
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
