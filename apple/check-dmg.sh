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
test "$(plutil -extract CFBundleShortVersionString raw -o - "$mounted/Info.plist")" = 0.6.84
test "$(plutil -extract CFBundleVersion raw -o - "$mounted/Info.plist")" = 68401
for file in package.json dist/index.html dist/sw.js dist/app.js dist/rich-format.js dist/rich-format.css dist/local-fonts.js dist/local-fonts.css dist/compose-format.js dist/compose-format.css server/local-fonts.mjs server/profile-runtime.mjs dist/appearance-layout.css dist/message-menu.js dist/mail-selection.js dist/mail-swipe.js dist/mobile-mail.css dist/profile-ui.js dist/profile-ui.css server/sync-manager.mjs; do
  cmp "webshade-mail/$file" "$mounted/Resources/mail/$file"
done
grep -Fq 'selectOnHold' "$mounted/Resources/mail/dist/app.js"
grep -Fq 'intervalMs=15*60*1000' "$mounted/Resources/mail/server/sync-manager.mjs"
# Run from the read-only disk image and require an actual WebKit setup page.
python3 ../apple/smoke.py "$mounted/MacOS/WebshadeMail"
