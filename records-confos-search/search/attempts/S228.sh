#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S228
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
printf 'int main(){return 42;}\n' > t.c && printf 'all:\n\tgcc -o /mnt/t @WORK@/t.c && /mnt/t; echo $$? > @WORK@/rc.txt\n' > Makefile && unshare -rm sh -c 'mount -t tmpfs t /mnt && make -C @WORK@'; cat @WORK@/rc.txt
;;
check)
grep -qx 42 @WORK@/rc.txt
;;
after)
true
;;
*) exit 78 ;;
esac
