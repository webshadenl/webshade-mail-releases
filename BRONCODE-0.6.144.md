## Broncode van 0.6.144

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.144/webshade-mail-0.6.144.zip) heeft SHA-256 `4b356c05fa1e2b937de4a3a7081f87845a4678353f15d648cbe0931929b3cdd6`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.143. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/webshade-mail-0.6.143.zip' -o base.zip
echo '89be0e2cc10f68a0de3306c0436720b4e9933b8e4ac2d65ef50e400662e456b0  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/release144.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/5c5edceabfa50850e6f9161ef2e93d2bff054113/.github/workflows)
