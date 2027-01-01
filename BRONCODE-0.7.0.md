## Broncode van 0.7.0

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/webshade-mail-0.7.0.zip) heeft SHA-256 `3d748e57884db70ea2c63bf39f75c711e080f6d0889fee702cb91a1d6f4fb1ca`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.150. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/webshade-mail-0.6.150.zip' -o base.zip
echo 'cc056e888a4aa701355d77ef703d0875cafbd1f0d554d32f7d2d338cdbefe11b  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/release0700.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/aa3c80164b88cd8f970bf6b8dc94cce6e69cfc88/.github/workflows)
