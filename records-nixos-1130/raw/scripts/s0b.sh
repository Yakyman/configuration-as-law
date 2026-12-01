echo "### system generations"; ls -la /nix/var/nix/profiles/ | grep system
echo "### /home/user/.bash_history"; cat /home/user/.bash_history
echo "### /root"; ls -la /root
echo "### option defaults (from the option declarations)"
for o in networking.useDHCP time.timeZone i18n.defaultLocale users.mutableUsers nix.settings.allowed-users boot.kernelParams; do printf '%s default: ' "$o"; nix-instantiate --eval --strict -E "let o=(import <nixpkgs/nixos> {}).options; in (o.${o}.default or \"<no default attr>\")" 2>&1 | tail -1; done
echo "### /etc/localtime"; ls -l /etc/localtime 2>&1
