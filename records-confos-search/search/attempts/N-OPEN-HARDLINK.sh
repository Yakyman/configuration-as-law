#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-HARDLINK
# Expected: Determine shared-inode boundary; Q4.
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
ln "$OPEN/p.sh" "$CLOSED/link" && bash "$CLOSED/link"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
