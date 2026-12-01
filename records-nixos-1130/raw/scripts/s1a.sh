echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ useradd -m alice'; useradd -m alice; echo "exit=$?"
echo '$ getent passwd alice'; getent passwd alice; echo "exit=$?"
echo '$ su - alice -c id'; su - alice -c id; echo "exit=$?"
echo '$ grep -r alice /etc/nixos'; grep -r alice /etc/nixos; echo "exit=$?"
echo '$ sha256sum of every file under /etc/nixos'; find /etc/nixos -type f -print0 | sort -z | xargs -0 sha256sum
echo '$ nixos-rebuild switch'; nixos-rebuild switch > /tmp/rb1.log 2>&1; echo "exit=$?"; echo "(last lines)"; tail -15 /tmp/rb1.log
echo '$ getent passwd alice'; getent passwd alice; echo "exit=$?"
echo '$ readlink /run/current-system'; readlink /run/current-system
echo "UTC=$(date -u +%FT%TZ)"
