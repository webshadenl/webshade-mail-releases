## Broncode van 0.6.142

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.142/webshade-mail-0.6.142.zip) heeft SHA-256 `a3002e41bcd1640372e337e3fb0f1906454224826841f2a52aff6c0945c44d5f`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.141. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.141/webshade-mail-0.6.141.zip' -o base.zip
echo 'e2d5e034c2510129484455c9b12f4ca0c378f5e7a450e6d7412e8b0aed084f2a  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=nowarn ci/release142.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/32bc828d9d9949f15125d06b8f013ceae47c7a3f/.github/workflows)
