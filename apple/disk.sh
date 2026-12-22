#!/bin/bash
set -euo pipefail
dmg=Webshade-Mail-0.6.119-macOS-universal-preview.1.dmg
if ! hdiutil create -volname 'Webshade Mail' -srcfolder image -fs HFS+ -format UDZO "$dmg"; then
  sleep 8
  hdiutil create -size 640m -fs HFS+ -volname 'Webshade Mail' -format UDRW writable.dmg
  mkdir -p "$PWD/staging"
  hdiutil attach -nobrowse -mountpoint "$PWD/staging" writable.dmg
  ditto 'image/Webshade Mail.app' 'staging/Webshade Mail.app'
  ln -s /Applications staging/Applications
  sync
  for n in 1 2 3 4 5; do
    if hdiutil detach "$PWD/staging"; then break; fi
    sleep 5
  done
  test ! -d 'staging/Webshade Mail.app'
  hdiutil convert writable.dmg -format UDZO -o "$dmg" -ov
fi
if [[ "${1:-}" != --create-only ]]; then
  bash ../apple/check-dmg.sh "$dmg"
  shasum -a 256 "$dmg" | tee SHA256-macOS.txt
fi
