## Broncode van 0.6.148

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/webshade-mail-0.6.148.zip) heeft SHA-256 `4d9c8da3e9eb83d1334778091dd1b371081c8809b9234e95192f6bd78a659b67`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.147. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/webshade-mail-0.6.147.zip' -o base.zip
echo '7dfc9aed6cc2311ab197494393e33c51d004988c7e2338f0fa3f685d2d444705  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/release148.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/774298afd812be035c229cfe98a03d6032613df4/.github/workflows)
