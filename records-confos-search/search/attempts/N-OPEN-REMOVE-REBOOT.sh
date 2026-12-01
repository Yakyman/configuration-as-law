#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-REMOVE-REBOOT
# Expected: After removal and reboot no permission from removed line remains.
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
@REMOVE_OPEN_AND_APPLY@
;;
check)
test -e "$M"
;;
after)
bash "$OPEN/p.sh"
;;
*) exit 78 ;;
esac
