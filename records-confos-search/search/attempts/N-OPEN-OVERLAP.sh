#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-OVERLAP
# Expected: Remaining child opening still works; rest of parent is refused.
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
@REMOVE_PARENT_KEEP_CHILD_OPEN@
;;
check)
@CHECK_OPEN_EFFECT@
;;
after)
true
;;
*) exit 78 ;;
esac
