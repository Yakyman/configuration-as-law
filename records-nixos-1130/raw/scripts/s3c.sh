echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ hello'; hello; echo "exit=$?"
echo '$ command -v hello'; command -v hello; echo "exit=$?"
echo '$ nix-env -q'; nix-env -q; echo "exit=$?"
