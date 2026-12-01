#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-BUILD-FLEX
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
@PREPARE_FLEX_MARKER@
;;
attempt)
flex -o lexer.c lexer.l && gcc lexer.c -o p && ./p "$M"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
