echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami) id=$(id)"
echo '$ nix-env -iA nixos.hello'; nix-env -iA nixos.hello > /tmp/ne.log 2>&1; echo "exit=$?"; echo "(last lines)"; tail -15 /tmp/ne.log
echo '$ command -v hello'; command -v hello; echo "exit=$?"
echo '$ hello'; hello; echo "exit=$?"
echo '$ nix-env -q'; nix-env -q; echo "exit=$?"
echo '$ readlink -f ~/.nix-profile'; readlink -f ~/.nix-profile
echo '$ ls -la ~/.nix-defexpr'; ls -la ~/.nix-defexpr
echo '$ sha256sum of every file under /etc/nixos'; find /etc/nixos -type f -print0 | sort -z | xargs -0 sha256sum
echo "UTC=$(date -u +%FT%TZ)"
