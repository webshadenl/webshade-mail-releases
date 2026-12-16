#!/bin/bash
set -euo pipefail
dmg=$1
echo "macOS $(sw_vers -productVersion), $(uname -m)"
hdiutil verify "$dmg"
mkdir -p "$PWD/mount"
hdiutil attach -quiet -nobrowse -readonly -mountpoint "$PWD/mount" "$dmg"
trap 'hdiutil detach -quiet "$PWD/mount"' EXIT
test "$(readlink mount/Applications)" = /Applications
codesign --verify --strict --deep "mount/Webshade Mail.app"
mounted="mount/Webshade Mail.app/Contents"
for bin in "$mounted/Helpers/node" "$mounted/MacOS/WebshadeMail"; do
  lipo "$bin" -verify_arch x86_64 arm64
done
"$mounted/Helpers/node" --version
grep -Fq 'intervalMs=15*60*1000' "$mounted/Resources/mail/server/sync-manager.mjs"
# Run from the read-only disk image and require an actual WebKit setup page.
python3 - "$mounted/MacOS/WebshadeMail" <<'PY'
import subprocess,sys
run=subprocess.run([sys.argv[1],"--verify-webshade"],timeout=100,stdout=subprocess.PIPE,text=True)
print(run.stdout)
assert run.returncode==0 and "Webshade Mail WKWebView ready" in run.stdout
PY
