#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.83/webshade-mail-0.6.83.zip -o source.zip
echo 'e00ef66e3d0acc2ed3dfeef67ac714e17094f79bc8ab1e61f54da8cfbc1ffcf5  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../ci/update.py)
test -s webshade-mail/dist/rich-format.js
test -s webshade-mail/dist/local-fonts.js
test -s webshade-mail/dist/local-fonts.css
for ext in js css; do
  test -s "webshade-mail/dist/compose-format.$ext"
  grep -Fq "/compose-format.$ext?ui=0.6.84" webshade-mail/dist/index.html
  grep -Fq "/compose-format.$ext" webshade-mail/dist/sw.js
done
test -s webshade-mail/server/local-fonts.mjs
test -s webshade-mail/dist/message-menu.js
grep -Fq 'selectOnHold' webshade-mail/dist/app.js
cp RELEASE-NOTES-0.6.84.md webshade-mail/docs/
