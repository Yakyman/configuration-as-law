echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ getent passwd bob'; getent passwd bob; echo "exit=$?"
echo '$ id user'; id user; echo "exit=$?"
