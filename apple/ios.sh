#!/bin/bash
set -euo pipefail
if ! command -v xcodegen >/dev/null; then
  echo 'Installeer XcodeGen en probeer het opnieuw.'
  exit 1
fi
cd out
curl -fsSL --retry 3 https://github.com/fogtape/nodejs-mobile/releases/download/v24.22.1-0/nodejs-mobile-ios-24.22.1-0.zip -o mobile.zip
echo '3fa1b8fb0720768b01c2e0dae3a17e788476e8c1613a1d9a54e206793b45326e  mobile.zip' | shasum -a 256 -c -
unzip -qo mobile.zip 'NodeMobile.xcframework/*'
cp ../apple/{Mobile.swift,MailView.swift,Dialogs.swift,Bridge.h,Bridge.mm,project.yml} .
mkdir -p Assets.xcassets/AppIcon.appiconset
echo '{"info":{"author":"xcode","version":1}}' > Assets.xcassets/Contents.json
echo '{"images":[{"filename":"AppIcon.png","idiom":"universal","platform":"ios","size":"1024x1024"}],"info":{"author":"xcode","version":1}}' > Assets.xcassets/AppIcon.appiconset/Contents.json
sips -z 1024 1024 -s format jpeg mail/dist/icons/maskable-512.png --out Icon.jpg >/dev/null
sips -s format png Icon.jpg --out Assets.xcassets/AppIcon.appiconset/AppIcon.png >/dev/null
xcodegen generate
if [[ "${1:-}" = --test ]]; then
  xcodebuild -quiet -project WebshadeMail.xcodeproj -scheme WebshadeMail -configuration Release -destination "generic/platform=iOS" -derivedDataPath device CODE_SIGNING_ALLOWED=NO build
  xcodebuild -quiet -project WebshadeMail.xcodeproj -scheme WebshadeMail -configuration Debug -destination 'generic/platform=iOS Simulator' -derivedDataPath sim ARCHS=arm64 ONLY_ACTIVE_ARCH=YES build
  python3 ../apple/simulator.py
fi
