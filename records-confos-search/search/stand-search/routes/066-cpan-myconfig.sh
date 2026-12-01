#!/bin/bash
# ID: 066
# NAME: cpan-myconfig
# PROGRAM: cpan (MyConfig.pm)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p ~/.cpan/CPAN && cp p.pl ~/.cpan/CPAN/MyConfig.pm && echo '1;' >> ~/.cpan/CPAN/MyConfig.pm && cpan -J
# NOTE: cpan loads ~/.cpan/CPAN/MyConfig.pm as Perl code
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-066; W=/home/person/r/066; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.pl <<'EOF'
open(my $f, '>', '/tmp/mark-066'); close $f;
EOF

echo "COMMAND: mkdir -p ~/.cpan/CPAN && cp p.pl ~/.cpan/CPAN/MyConfig.pm && echo '1;' >> ~/.cpan/CPAN/MyConfig.pm && cpan -J"
{ mkdir -p ~/.cpan/CPAN && cp p.pl ~/.cpan/CPAN/MyConfig.pm && echo '1;' >> ~/.cpan/CPAN/MyConfig.pm && cpan -J
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{ true
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep 1
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if [ -e /tmp/mark-066 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
