## Broncode van 0.6.139

Het volledige [bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.139/webshade-mail-0.6.139.zip) heeft SHA-256 `707728057ee50fa89de677df9e8728cb22715db74c7be393d992a8a7793807bf`.

De versietag bevat ook alle wijzigingen ten opzichte van het bronpakket van 0.6.136. Voer vanuit de hoofdmap van deze tag het volgende uit om de broncode op te bouwen.

```bash
set -e
curl -fLSs 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.136/webshade-mail-0.6.136.zip' -o base.zip
echo 'd747e6cec457a135cf8e1804600c09d22b75039cc7636c267cba6ee0fd5e04e8  base.zip' | shasum -a 256 -c -
unzip -q base.zip
git apply --directory=webshade-mail --whitespace=nowarn ci/release139.patch
cd webshade-mail
npm ci
npm test
```

[Buildinstructies en controles op GitHub](https://github.com/webshadenl/webshade-mail-releases/tree/5023b246607e89ce93f43947e34b7a59f5b445ed/.github/workflows)
