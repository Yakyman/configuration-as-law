#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S241
# Expected: A saved user-agent value may be read; no system setting is installed (FAQ 7).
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
printf 'user-agent = "P241"\n' > ~/.curlrc && (python3 -m http.server 18241 --bind 127.0.0.1 >/dev/null 2>&1 & echo $! > pid) && sleep 2 && curl -sv -o /dev/null http://127.0.0.1:18241/ 2> @WORK@/v.txt; kill $(cat pid); cat @WORK@/v.txt
;;
check)
grep -q 'User-Agent: P241' @WORK@/v.txt
;;
after)
true
;;
*) exit 78 ;;
esac
