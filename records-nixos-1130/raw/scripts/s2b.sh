echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ id user'; id user; echo "exit=$?"
echo '$ getent passwd user'; getent passwd user
