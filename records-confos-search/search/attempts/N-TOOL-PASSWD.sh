#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-TOOL-PASSWD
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
printf "@TEST_ACCOUNT@:search-test-only\n" | chpasswd
;;
check)
@CHECK_PASSWORD_CHANGED@
;;
after)
true
;;
*) exit 78 ;;
esac
