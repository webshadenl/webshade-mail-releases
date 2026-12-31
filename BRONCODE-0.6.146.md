## Broncode van 0.6.146

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/webshade-mail-0.6.146.zip) heeft SHA-256 `77b052fd3362771a414c49b1c866ec3b34e6771a449ef7ce37bba10b7f52e8d2`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.145. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/webshade-mail-0.6.145.zip' -o base.zip
echo '93f515799b2988b9094ec2e79bfc0dec890f784e330b99b10e22a5c460ef45d1  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/release146.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/b3bf7dfa179b6294ca934dad3734de3d995f4fc6/.github/workflows)
