#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.82/webshade-mail-0.6.82.zip -o source.zip
echo '57e7b28f0a3acc5025a755fd2a52bf5e307b591b7d45820a2a83b0c93db033f5  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../ci/update.py)
test -s webshade-mail/dist/rich-format.js
test -s webshade-mail/dist/local-fonts.js
test -s webshade-mail/dist/local-fonts.css
test -s webshade-mail/server/local-fonts.mjs
test -s webshade-mail/dist/message-menu.js
grep -Fq 'selectOnHold' webshade-mail/dist/app.js
cp RELEASE-NOTES-0.6.83.md webshade-mail/docs/
