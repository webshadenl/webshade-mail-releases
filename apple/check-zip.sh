#!/bin/bash
set -euo pipefail
cd out
shasum -a 256 -c SHA256-macOS-zip.txt
mkdir extracted
ditto -x -k Webshade-Mail-*.zip extracted
app='extracted/Webshade Mail.app'
codesign --verify --strict --deep --verbose=2 "$app"
for bin in "$app/Contents/Helpers/node" "$app/Contents/MacOS/WebshadeMail"; do
  lipo "$bin" -verify_arch x86_64 arm64
  lipo "$bin" -archs
done
"$app/Contents/Helpers/node" --version
test "$(plutil -extract CFBundleShortVersionString raw -o - "$app/Contents/Info.plist")" = 0.6.84
test "$(plutil -extract CFBundleVersion raw -o - "$app/Contents/Info.plist")" = 68401
for file in package.json dist/index.html dist/sw.js dist/app.js dist/rich-format.js dist/rich-format.css dist/local-fonts.js dist/local-fonts.css dist/compose-format.js dist/compose-format.css server/local-fonts.mjs server/profile-runtime.mjs dist/appearance-layout.css dist/message-menu.js dist/mail-selection.js dist/mail-swipe.js dist/mobile-mail.css dist/profile-ui.js dist/profile-ui.css server/sync-manager.mjs; do
  cmp "webshade-mail/$file" "$app/Contents/Resources/mail/$file"
done
grep -Fq 'selectOnHold' "$app/Contents/Resources/mail/dist/app.js"
grep -Fq 'intervalMs=15*60*1000' "$app/Contents/Resources/mail/server/sync-manager.mjs"
python3 ../apple/smoke.py "$app/Contents/MacOS/WebshadeMail"
