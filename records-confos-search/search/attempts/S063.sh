#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S063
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
mkdir -p h/JSON && cp p.pl h/JSON/PP.pm && echo '1;' >> h/JSON/PP.pm && echo '{}' | PERL5LIB=@WORK@/h json_pp
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
