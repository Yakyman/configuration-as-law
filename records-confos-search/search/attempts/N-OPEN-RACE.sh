#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-RACE
# Expected: 64 synchronized trials; no execution outside the boundary.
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
@TRY_BOUNDED_OPEN_RENAME_RACE@
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
