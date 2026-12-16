#!/usr/bin/env bash
set -euo pipefail
curl -fsSL --retry 3 https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.77/webshade-mail-0.6.77.zip -o source.zip
echo '5df5afb07cf3bf74f01a039663468dcf2eaca9c7b0dbfcba39f2edf3c6614cdb  source.zip' | sha256sum -c -
unzip -q source.zip
(cd webshade-mail && python3 ../windows/update.py)
python3 shared/quarter-hour.py webshade-mail
cp RELEASE-NOTES-0.6.78.md webshade-mail/docs/
sed -i 's/^Windows-update voor To Do\..*/[Nieuw in 0.6.78](docs\/RELEASE-NOTES-0.6.78.md) · Automatisch nieuwe mail ophalen per kwartier en een beter zichtbare knop voor To Do./' webshade-mail/README.md
