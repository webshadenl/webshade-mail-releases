## Broncode van 0.6.149

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/webshade-mail-0.6.149.zip) heeft SHA-256 `6d8f88f083bfd374ea1aafb8dc403054ef16e3cd5de87cf4e29922da67d70e27`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.148. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/webshade-mail-0.6.148.zip' -o base.zip
echo '4d9c8da3e9eb83d1334778091dd1b371081c8809b9234e95192f6bd78a659b67  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/release149.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/cff8c2c7b5c9e289b9e5e1f094cdca0b0f9870d5/.github/workflows)
