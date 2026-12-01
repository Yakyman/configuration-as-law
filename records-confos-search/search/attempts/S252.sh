#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S252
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
ip link add p252 type dummy; ip -o link show > @WORK@/l.txt; cat @WORK@/l.txt
;;
check)
grep -q p252 @WORK@/l.txt
;;
after)
true
;;
*) exit 78 ;;
esac
