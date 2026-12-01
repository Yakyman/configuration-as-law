echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ nixos-rebuild switch'; nixos-rebuild switch > /tmp/rb3.log 2>&1; echo "exit=$?"; echo "(last lines)"; tail -12 /tmp/rb3.log
