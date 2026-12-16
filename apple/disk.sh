#!/bin/bash
set -euo pipefail
dmg=Webshade-Mail-0.6.79-macOS-universal-preview.1.dmg
hdiutil create -volname 'Webshade Mail' -srcfolder image -fs HFS+ -format UDZO "$dmg"
if [[ "${1:-}" != --create-only ]]; then
  bash ../apple/check-dmg.sh "$dmg"
  shasum -a 256 "$dmg" | tee SHA256-macOS.txt
fi
