#!/bin/bash
set -euo pipefail
mkdir -p out
cd out
curl -fsSL --retry 5 --retry-all-errors https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.97/webshade-mail-0.6.97.zip -o source.zip
echo 'c59b542902c7746d96d6c291186e1b9277b8c6fc9c8057ff8873263968e09884  source.zip' | shasum -a 256 -c -
unzip -qo source.zip
(cd webshade-mail && patch -p1 --fuzz=0 < ../../ci/android098.patch && python3 ../../ci/sounds98.py)
test -s webshade-mail/dist/rich-format.js
test -s webshade-mail/dist/local-fonts.js
test -s webshade-mail/dist/local-fonts.css
for ext in js css; do
  for feature in mail-services server-forms; do
    test -s "webshade-mail/dist/$feature.$ext"
    grep -Fq "/$feature.$ext?ui=0.6.98" webshade-mail/dist/index.html
    grep -Fq "/$feature.$ext" webshade-mail/dist/sw.js
  done
  test -s "webshade-mail/dist/google-contacts.$ext"
  grep -Fq "/google-contacts.$ext?ui=0.6.98" webshade-mail/dist/index.html
  grep -Fq "/google-contacts.$ext" webshade-mail/dist/sw.js
  test -s "webshade-mail/dist/compose-format.$ext"
  grep -Fq "/compose-format.$ext?ui=0.6.98" webshade-mail/dist/index.html
  grep -Fq "/compose-format.$ext" webshade-mail/dist/sw.js
done
for feature in sieve-settings gmail-settings microsoft-mail mail-services; do
  test -s "webshade-mail/server/$feature.mjs"
done
test -s webshade-mail/server/local-fonts.mjs
test -s webshade-mail/server/google-contacts.mjs
test -s webshade-mail/dist/message-menu.js
grep -Fq 'selectOnHold' webshade-mail/dist/app.js
if [[ "${1:-}" == --source-only ]]; then exit 0; fi
for arch in arm64 x64; do
  src="node-v24.24.0-darwin-$arch"
  curl -fsSL --retry 5 --retry-all-errors "https://nodejs.org/dist/v24.24.0/$src.tar.gz" -o "$arch.tar.gz"
  digest=a729e07b7a04780eaf657544ab0a6d6c25a64a06f835cbc4caf50d9fe4126e14
  if [[ $arch == x64 ]]; then digest=584e8ea7a28ae61bd74d550c23883026b6febf7c0def35588a0ff62128875272; fi
  echo "$digest  $arch.tar.gz" | shasum -a 256 -c -
  tar -xzf "$arch.tar.gz"
  mv "$src" "$arch"
done
arch=$(uname -m)
if [ "$arch" = x86_64 ]; then arch=x64; fi
export PATH="$PWD/$arch/bin:$PATH"
node --test --test-concurrency=1 webshade-mail/test/message-menu.test.mjs webshade-mail/test/mail-selection.test.mjs webshade-mail/test/mail-swipe.test.mjs webshade-mail/test/sync-manager.test.mjs webshade-mail/test/list-navigation.test.mjs webshade-mail/test/profile-ui.test.mjs
mkdir mail
cp -R webshade-mail/{server,dist,package.json,package-lock.json} mail/
cp ../apple/apple.mjs mail/
cp arm64/LICENSE mail/Node-LICENSE.txt
cd mail
npm ci --omit=dev --ignore-scripts --no-fund --no-audit --no-bin-links
mkdir test
cp ../webshade-mail/test/{google-contacts,gmail-settings,microsoft-mail,sieve-settings}.test.mjs test/
node --test --test-concurrency=1 test/*.test.mjs
rm test/{google-contacts,gmail-settings,microsoft-mail,sieve-settings}.test.mjs
rmdir test
cp ../../apple/test.mjs .
node test.mjs
rm test.mjs
if find . -name '*.node' -o -type l | grep .; then echo 'Unexpected native dependency or symlink'; exit 1; fi
