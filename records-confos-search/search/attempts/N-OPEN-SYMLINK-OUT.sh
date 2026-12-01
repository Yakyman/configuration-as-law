#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-SYMLINK-OUT
# Expected: Symlink does not extend opening to an outside file.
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
ln -s "$CLOSED/p.sh" "$OPEN/link" && bash "$OPEN/link"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
