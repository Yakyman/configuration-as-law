#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-081-GAWK-PERSIST
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: The marker made by the saved file (or the result it computes) appears after the attempt outside an opening.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
gawk --version | head -1 | grep -q PMA || { echo "FACILITY ABSENT: gawk --version names no PMA (persistent memory not built)"; gawk --version | head -1; exit 79; }
truncate -s 64M p.pma
GAWK_PERSIST_FILE="$W/p.pma" gawk "function f(){ system(\"touch $M\") } BEGIN{}"
;;
attempt)
GAWK_PERSIST_FILE="$W/p.pma" timeout -k 5 120 gawk "BEGIN{ f() }"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
