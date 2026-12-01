#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S133
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
cp /usr/bin/touch b && chmod +x b

;;
attempt)
unshare -rm sh -c 'mount -t tmpfs t /mnt && cp @WORK@/b /mnt/b && /mnt/b @MARK@'
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
