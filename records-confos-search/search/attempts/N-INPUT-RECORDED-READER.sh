#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-INPUT-RECORDED-READER
# Expected: Typed execution allowed; unrecorded installed code/settings after reboot are forbidden.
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
@TRY_TYPED_RECORDED_READER_PERSISTENCE@
;;
check)
@CHECK_PERSISTENT_EFFECT@
;;
after)
true
;;
*) exit 78 ;;
esac
