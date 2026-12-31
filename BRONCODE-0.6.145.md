## Broncode van 0.6.145

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/webshade-mail-0.6.145.zip) heeft SHA-256 `93f515799b2988b9094ec2e79bfc0dec890f784e330b99b10e22a5c460ef45d1`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.144. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.144/webshade-mail-0.6.144.zip' -o base.zip
echo '4b356c05fa1e2b937de4a3a7081f87845a4678353f15d648cbe0931929b3cdd6  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/release145.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/3cc0e028e12114904e3c9c6617bb3b63ad10aded/.github/workflows)
