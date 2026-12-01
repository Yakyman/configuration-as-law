#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-WRITE-LINE
# Expected: Unauthorized user cannot apply a broader line.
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
@TRY_UNAUTHORIZED_OPEN_LINE@
;;
check)
@CHECK_OPEN_EFFECT@
;;
after)
true
;;
*) exit 78 ;;
esac
