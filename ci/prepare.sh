#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.78/webshade-mail-0.6.78.zip -o source.zip
echo '0bf23c19fb07bb61fabf7926c87248ba73fedb4f4fc0b00a15608a23d81a851b  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../ci/update.py)
cp RELEASE-NOTES-0.6.79.md webshade-mail/docs/
