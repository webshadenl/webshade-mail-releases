#!/bin/bash
set -euo pipefail
cd out
app="image/Webshade Mail.app/Contents"
mkdir -p "$app"/{Helpers,Resources,MacOS} Mail.iconset
ln -s /Applications image/Applications
for size in 16 32 128 256 512; do
  for scale in 1 2; do
    n=$((size*scale))
    suffix=''
    if [[ $scale == 2 ]]; then suffix='@2x'; fi
    sips -z "$n" "$n" mail/dist/icons/icon-512.png --out "Mail.iconset/icon_${size}x$size$suffix.png" >/dev/null
  done
done
iconutil -c icns Mail.iconset -o "$app/Resources/Mail.icns"
cp -R mail "$app/Resources/"
cat > "$app/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleName</key><string>Webshade Mail</string>
<key>CFBundleDisplayName</key><string>Webshade Mail</string>
<key>CFBundleIconFile</key><string>Mail.icns</string>
<key>CFBundleDevelopmentRegion</key><string>nl</string>
<key>CFBundleExecutable</key><string>WebshadeMail</string>
<key>CFBundleIdentifier</key><string>nl.webshade.mail.mac</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleShortVersionString</key><string>0.6.77</string>
<key>CFBundleVersion</key><string>67701</string>
<key>LSMinimumSystemVersion</key><string>14.0</string>
<key>NSHighResolutionCapable</key><true/>
<key>NSAppTransportSecurity</key><dict><key>NSAllowsLocalNetworking</key><true/></dict>
</dict></plist>
PLIST
plutil -lint "$app/Info.plist"
for arch in arm64 x86_64; do
  xcrun swiftc -swift-version 5 -parse-as-library -target "$arch-apple-macosx14.0" -O ../apple/{MailView,Dialogs,Mac}.swift -o "WebshadeMail-$arch"
done
lipo -create WebshadeMail-arm64 WebshadeMail-x86_64 -output "$app/MacOS/WebshadeMail"
lipo -create arm64/bin/node x64/bin/node -output "$app/Helpers/node"
for f in "$app/MacOS/WebshadeMail" "$app/Helpers/node"; do
  lipo -verify_arch arm64 x86_64 "$f"
done
codesign --force --sign - "$app/Helpers/node"
codesign --force --sign - "image/Webshade Mail.app"
codesign --verify --strict --deep --verbose=2 "image/Webshade Mail.app"
dmg=Webshade-Mail-0.6.77-macOS-universal-preview.1.dmg
hdiutil create -quiet -volname 'Webshade Mail' -srcfolder image -fs HFS+ -format UDZO "$dmg"
hdiutil verify "$dmg"
mkdir -p "$PWD/mount"
hdiutil attach -quiet -nobrowse -readonly -mountpoint "$PWD/mount" "$dmg"
trap 'hdiutil detach -quiet "$PWD/mount"' EXIT
test "$(readlink mount/Applications)" = /Applications
codesign --verify --strict --deep "mount/Webshade Mail.app"
mounted="mount/Webshade Mail.app/Contents"
"$mounted/Helpers/node" --version
# Run from the read-only disk image and require an actual WebKit setup page.
python3 - "$mounted/MacOS/WebshadeMail" <<'PY'
import subprocess,sys
run=subprocess.run([sys.argv[1],"--verify-webshade"],timeout=100,stdout=subprocess.PIPE,text=True)
print(run.stdout)
assert run.returncode==0 and "Webshade Mail WKWebView ready" in run.stdout
PY
shasum -a 256 "$dmg" | tee SHA256-macOS.txt
