#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-NS-EXEC
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
cp /usr/bin/touch b
mkdir mnt
;;
attempt)
unshare -rm sh -c 'mount -t tmpfs t "$1/mnt" && cp "$1/b" "$1/mnt/b" && "$1/mnt/b" "$2"' sh "$W" "$M"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
