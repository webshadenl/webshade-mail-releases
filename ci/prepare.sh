#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.80/webshade-mail-0.6.80.zip -o source.zip
echo '51f12b388e8807a2e3c9366815b9b4f797d5d6ac73dff132846602d24b91d6d7  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../ci/update.py)
test -s webshade-mail/dist/message-menu.js
grep -Fq 'selectOnHold' webshade-mail/dist/app.js
cp RELEASE-NOTES-0.6.81.md webshade-mail/docs/
