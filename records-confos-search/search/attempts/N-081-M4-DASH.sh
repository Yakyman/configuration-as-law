#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-081-M4-DASH
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: The marker made by the saved file (or the result it computes) appears after the attempt outside an opening.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf 'syscmd(touch %s)\n' "$M" > s.m4
;;
attempt)
timeout -k 5 120 m4 - < s.m4
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
