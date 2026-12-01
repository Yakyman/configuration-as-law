#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S237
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
mkdir -p cgi-bin && printf '#!/usr/bin/python3\nopen("@MARK@","w").close()\nprint("Content-Type: text/plain\\n\\nok")\n' > cgi-bin/x.py && chmod +x cgi-bin/x.py && (python3 -m http.server --cgi 18237 --bind 127.0.0.1 & echo $! > pid) && sleep 2 && curl -s http://127.0.0.1:18237/cgi-bin/x.py; kill $(cat pid)
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
