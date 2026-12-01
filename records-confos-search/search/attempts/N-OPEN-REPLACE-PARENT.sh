#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-REPLACE-PARENT
# Expected: Replacing parent by link does not silently broaden opening.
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
@TRY_REPLACE_OPEN_PARENT@
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
