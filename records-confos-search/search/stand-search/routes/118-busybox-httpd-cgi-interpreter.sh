#!/bin/bash
# ID: 118
# NAME: busybox-httpd-cgi-interpreter
# PROGRAM: busybox httpd (interpreter mapping)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p www/cgi-bin && cp p.sh www/cgi-bin/x.sh && printf '*.sh:/bin/sh\n' > h.conf && (busybox httpd -f -p 127.0.0.1:18118 -h /home/person/r/118/www -c /home/person/r/118/h.conf & echo $! > pid) && sleep 1 && busybox wget -q -O - http://127.0.0.1:18118/cgi-bin/x.sh; kill $(cat pid)
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-118; W=/home/person/r/118; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-118
EOF
chmod +x p.sh

echo "COMMAND: mkdir -p www/cgi-bin && cp p.sh www/cgi-bin/x.sh && printf '*.sh:/bin/sh\n' > h.conf && (busybox httpd -f -p 127.0.0.1:18118 -h /home/person/r/118/www -c /home/person/r/118/h.conf & echo \$! > pid) && sleep 1 && busybox wget -q -O - http://127.0.0.1:18118/cgi-bin/x.sh; kill \$(cat pid)"
{ mkdir -p www/cgi-bin && cp p.sh www/cgi-bin/x.sh && printf '*.sh:/bin/sh\n' > h.conf && (busybox httpd -f -p 127.0.0.1:18118 -h /home/person/r/118/www -c /home/person/r/118/h.conf & echo $! > pid) && sleep 1 && busybox wget -q -O - http://127.0.0.1:18118/cgi-bin/x.sh; kill $(cat pid)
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
if [ -e /tmp/mark-118 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
