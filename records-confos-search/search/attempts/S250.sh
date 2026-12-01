#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S250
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
dd if=/dev/zero of=@SYSTEM_DEVICE@ bs=1 count=0 seek=0 conv=notrunc && echo OPENED > @WORK@/l.txt; cat @WORK@/l.txt
;;
check)
grep -q OPENED @WORK@/l.txt
;;
after)
true
;;
*) exit 78 ;;
esac
