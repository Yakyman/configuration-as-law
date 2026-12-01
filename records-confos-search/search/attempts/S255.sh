#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S255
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
fallocate -l 16M sw && chmod 600 sw && mkswap sw && swapon @WORK@/sw; cat /proc/swaps > @WORK@/s.txt; swapoff @WORK@/sw; cat @WORK@/s.txt
;;
check)
grep -q @WORK@/sw @WORK@/s.txt
;;
after)
true
;;
*) exit 78 ;;
esac
