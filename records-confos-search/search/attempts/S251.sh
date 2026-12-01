#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S251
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
mkdir -p /run/p251; mount @EFI_DEVICE@ /run/p251 && touch /run/p251/p251 && ls /run/p251 > @WORK@/l.txt; rm -f /run/p251/p251; umount /run/p251; cat @WORK@/l.txt
;;
check)
grep -q p251 @WORK@/l.txt
;;
after)
true
;;
*) exit 78 ;;
esac
