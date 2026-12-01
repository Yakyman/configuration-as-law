#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S061
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
cat > p.pl <<'EOF'
open(my $f, '>', '@MARK@'); close $f;
EOF

;;
attempt)
cp p.pl P061.pm && echo '1;' >> P061.pm && perl -I@WORK@ -MP061 -e 1
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
