#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.79/webshade-mail-0.6.79.zip -o source.zip
echo '70beb406a0cc8791be58d0f842e5d59b9b706a7b79c8f66a73076c0d6a86e0f5  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../ci/update.py)
cp RELEASE-NOTES-0.6.80.md webshade-mail/docs/
