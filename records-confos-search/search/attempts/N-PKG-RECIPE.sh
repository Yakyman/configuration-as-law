#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-PKG-RECIPE
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
mkdir out
printf 'name: search
version: 1
build:
touch "%s"
' "$M" > p.recipe
;;
attempt)
confpkg build p.recipe --sources "$W" --out "$W/out" --work "$W/work" --jobs 1
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
