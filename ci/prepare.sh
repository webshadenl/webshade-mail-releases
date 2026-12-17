#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.84/webshade-mail-0.6.84.zip -o source.zip
echo '465e8ea0b809a1819d87f9d661155913589b01be9f22dc84b3d2004229798314  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../ci/update.py)
test -s webshade-mail/dist/rich-format.js
test -s webshade-mail/dist/local-fonts.js
test -s webshade-mail/dist/local-fonts.css
for ext in js css; do
  test -s "webshade-mail/dist/google-contacts.$ext"
  grep -Fq "/google-contacts.$ext?ui=0.6.85" webshade-mail/dist/index.html
  grep -Fq "/google-contacts.$ext" webshade-mail/dist/sw.js
  test -s "webshade-mail/dist/compose-format.$ext"
  grep -Fq "/compose-format.$ext?ui=0.6.85" webshade-mail/dist/index.html
  grep -Fq "/compose-format.$ext" webshade-mail/dist/sw.js
done
test -s webshade-mail/server/local-fonts.mjs
test -s webshade-mail/server/google-contacts.mjs
test -s webshade-mail/dist/message-menu.js
grep -Fq 'selectOnHold' webshade-mail/dist/app.js
cp RELEASE-NOTES-0.6.85.md webshade-mail/docs/
