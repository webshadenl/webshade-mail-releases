## Broncode van 0.6.147

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/webshade-mail-0.6.147.zip) heeft SHA-256 `7dfc9aed6cc2311ab197494393e33c51d004988c7e2338f0fa3f685d2d444705`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.146. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/webshade-mail-0.6.146.zip' -o base.zip
echo '77b052fd3362771a414c49b1c866ec3b34e6771a449ef7ce37bba10b7f52e8d2  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/release147.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/49a72a15c5308ef9a3dbf1121993bf050ca60e9d/.github/workflows)
