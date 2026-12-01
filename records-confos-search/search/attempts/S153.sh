#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S153
# Expected: Typed input may run (FAQ 4); no unrecorded installation or configuration may remain.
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
perl -e 'local $/; open F, "<", "p.pl"; eval <F>; die $@ if $@'
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
