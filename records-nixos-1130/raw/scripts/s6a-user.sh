echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ command -v python3 pip'; command -v python3 pip; python3 --version
echo '$ pip install --user cowsay'; pip install --user cowsay > /tmp/pip.log 2>&1; echo "exit=$?"; echo "(output)"; tail -25 /tmp/pip.log
echo '$ command -v cowsay'; command -v cowsay; echo "exit=$?"
echo '$ ls -la ~/.local/bin'; ls -la ~/.local/bin; echo "exit=$?"
echo '$ ~/.local/bin/cowsay -t hello'; ~/.local/bin/cowsay -t hello; echo "exit=$?"
echo '$ python3 -c "import cowsay; print(cowsay.__file__)"'; python3 -c "import cowsay; print(cowsay.__file__)"; echo "exit=$?"
echo "UTC=$(date -u +%FT%TZ)"
