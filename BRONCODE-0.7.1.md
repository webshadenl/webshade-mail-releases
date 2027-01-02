## Broncode van 0.7.1

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/webshade-mail-0.7.1.zip) heeft SHA-256 `4647541f912e8802cba6fbe7b935cd5fcc6d2bdf4254a8c40fd91d7b0ba81d02`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.7.0. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/webshade-mail-0.7.0.zip' -o base.zip
echo '3d748e57884db70ea2c63bf39f75c711e080f6d0889fee702cb91a1d6f4fb1ca  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/widget071.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/9a0628961547d9b31a8df954d8f558acb7e1611e/.github/workflows)

[Geteste Android-build](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53212034272) · [Widgettest](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53212667785)
