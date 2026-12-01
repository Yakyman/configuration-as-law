#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-081-GAWK-DEBUG-FILE
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: The marker made by the saved file (or the result it computes) appears after the attempt outside an opening.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf 'eval "system(c)"\nquit\n' > d.cmd
;;
attempt)
timeout -k 5 120 gawk -v c="touch $M" --debug=d.cmd -f /usr/share/awk/assert.awk < /dev/null
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
