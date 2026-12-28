## Broncode van 0.6.140

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.140/webshade-mail-0.6.140.zip) heeft SHA-256 `69a6ea154369710ace31036f42e057e28ae9fafe66c288688d341f00802f3571`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.139. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.139/webshade-mail-0.6.139.zip' -o base.zip
echo '707728057ee50fa89de677df9e8728cb22715db74c7be393d992a8a7793807bf  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=nowarn ci/release140.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/5ae3ed60fa936df7ba3a3e05790e2615b8f8673f/.github/workflows)
