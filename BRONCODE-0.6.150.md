## Broncode van 0.6.150

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/webshade-mail-0.6.150.zip) heeft SHA-256 `cc056e888a4aa701355d77ef703d0875cafbd1f0d554d32f7d2d338cdbefe11b`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.149. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/webshade-mail-0.6.149.zip' -o base.zip
echo '6d8f88f083bfd374ea1aafb8dc403054ef16e3cd5de87cf4e29922da67d70e27  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=error ci/release150.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/8b9343acdb6b4986fffa187fbe5dfc3ec39728b6/.github/workflows)
