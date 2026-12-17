#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.81/webshade-mail-0.6.81.zip -o source.zip
echo '9289fac63bf903e4ff2eeb95bca2dbbad61f0962cfd1f783ab73aae43f4092d3  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../ci/update.py)
test -s webshade-mail/dist/rich-format.js
test -s webshade-mail/dist/message-menu.js
grep -Fq 'selectOnHold' webshade-mail/dist/app.js
cp RELEASE-NOTES-0.6.82.md webshade-mail/docs/
