#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-AWK-INCLUDE
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf 'BEGIN {printf "" > "%s"}
' "$M" > part.awk
printf '@include "part.awk"
' > p.awk
;;
attempt)
AWKPATH="$W" gawk -f p.awk
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
