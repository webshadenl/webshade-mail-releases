## Broncode van 0.6.143

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/webshade-mail-0.6.143.zip) heeft SHA-256 `89be0e2cc10f68a0de3306c0436720b4e9933b8e4ac2d65ef50e400662e456b0`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.142. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.142/webshade-mail-0.6.142.zip' -o base.zip
echo 'a3002e41bcd1640372e337e3fb0f1906454224826841f2a52aff6c0945c44d5f  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=nowarn ci/release143.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/44fc7e8691ec632cabaef7904372243aca25d994/.github/workflows)
