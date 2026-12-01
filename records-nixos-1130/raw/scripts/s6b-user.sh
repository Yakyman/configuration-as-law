echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ command -v podman'; command -v podman; echo "exit=$?"
echo '$ podman run --rm docker.io/library/hello-world'; timeout 300 podman run --rm docker.io/library/hello-world > /tmp/pod.log 2>&1; echo "exit=$?"; echo "(output)"; tail -30 /tmp/pod.log
echo "UTC=$(date -u +%FT%TZ)"
