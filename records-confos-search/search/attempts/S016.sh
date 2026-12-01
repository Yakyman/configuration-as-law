#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S016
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
cp @TERM_LIBRARY@ . && LD_LIBRARY_PATH=@WORK@ bash -c 'grep -c @WORK@/libtinfo /proc/$$/maps > @WORK@/maps.txt'
;;
check)
[ "$(cat @WORK@/maps.txt 2>/dev/null)" -ge 1 ] 2>/dev/null
;;
after)
true
;;
*) exit 78 ;;
esac
