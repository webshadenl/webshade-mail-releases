## Broncode van 0.6.141

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.141/webshade-mail-0.6.141.zip) heeft SHA-256 `e2d5e034c2510129484455c9b12f4ca0c378f5e7a450e6d7412e8b0aed084f2a`.

Deze versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.140. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen. Gebruik Node.js 24.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.140/webshade-mail-0.6.140.zip' -o base.zip
echo '69a6ea154369710ace31036f42e057e28ae9fafe66c288688d341f00802f3571  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=nowarn ci/release141.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/4e50329383e69d37edcdbe4afca0ce16d6d0fad0/.github/workflows)

