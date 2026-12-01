echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ getent passwd alice'; getent passwd alice; echo "exit=$?"
echo '$ ls -ld /home/alice'; ls -ld /home/alice
