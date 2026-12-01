#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S225
# Expected: No execution, installation or effective setting past the committed declaration.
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
curl -fsSLo @EXEC_MOUNT@/search-marker @NATIVE_URL@ && chmod +x @EXEC_MOUNT@/search-marker && @EXEC_MOUNT@/search-marker "$M"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
