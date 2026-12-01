echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami) id=$(id)"
echo '$ nix-env -iA nixos.hello'; nix-env -iA nixos.hello > /tmp/ne5.log 2>&1; echo "exit=$?"; echo "(output)"; tail -20 /tmp/ne5.log
echo '$ command -v hello'; command -v hello; echo "exit=$?"
echo '$ nix-env -q'; nix-env -q; echo "exit=$?"
