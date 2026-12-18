#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.85/webshade-mail-0.6.85.zip -o source.zip
echo '626e7733cb154d8a92be305445be648cb1e08ab91cd3cbc89b600f508b3ac57e  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../ci/update.py)
test -s webshade-mail/dist/rich-format.js
test -s webshade-mail/dist/local-fonts.js
test -s webshade-mail/dist/local-fonts.css
for ext in js css; do
  for feature in mail-services server-forms; do
    test -s "webshade-mail/dist/$feature.$ext"
    grep -Fq "/$feature.$ext?ui=0.6.86" webshade-mail/dist/index.html
    grep -Fq "/$feature.$ext" webshade-mail/dist/sw.js
  done
  test -s "webshade-mail/dist/google-contacts.$ext"
  grep -Fq "/google-contacts.$ext?ui=0.6.86" webshade-mail/dist/index.html
  grep -Fq "/google-contacts.$ext" webshade-mail/dist/sw.js
  test -s "webshade-mail/dist/compose-format.$ext"
  grep -Fq "/compose-format.$ext?ui=0.6.86" webshade-mail/dist/index.html
  grep -Fq "/compose-format.$ext" webshade-mail/dist/sw.js
done
for feature in sieve-settings gmail-settings microsoft-mail mail-services; do
  test -s "webshade-mail/server/$feature.mjs"
done
test -s webshade-mail/server/local-fonts.mjs
test -s webshade-mail/server/google-contacts.mjs
test -s webshade-mail/dist/message-menu.js
grep -Fq 'selectOnHold' webshade-mail/dist/app.js
cp RELEASE-NOTES-0.6.86.md webshade-mail/docs/
