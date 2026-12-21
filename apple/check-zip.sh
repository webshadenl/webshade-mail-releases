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
test "$(plutil -extract CFBundleShortVersionString raw -o - "$app/Contents/Info.plist")" = 0.6.114
test "$(plutil -extract CFBundleVersion raw -o - "$app/Contents/Info.plist")" = 611001
for file in webshade-mail/{package.json,dist/index.html,dist/*.js,dist/*.css,dist/sounds/*.mp3,dist/sounds/bronnen.txt,server/*.mjs}; do
  cmp "$file" "$app/Contents/Resources/mail/${file#webshade-mail/}"
done
grep -Fq 'selectOnHold' "$app/Contents/Resources/mail/dist/app.js"
grep -Fq 'intervalMs=15*60*1000' "$app/Contents/Resources/mail/server/sync-manager.mjs"
python3 ../apple/smoke.py "$app/Contents/MacOS/WebshadeMail"
