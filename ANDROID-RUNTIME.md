# Android-runtime voor Webshade Mail

De APK bevat Node.js 24.23.0 en alle benodigde native bibliotheken. De gebruiker hoeft geen Linux-omgeving, terminal, Node-installatie of Termux-app te installeren. De app start de meegeleverde Android-executable rechtstreeks vanuit `ApplicationInfo.nativeLibraryDir`.

## Herkomst en reproduceerbaar voorbereiden

`runtime-lock.json` legt voor `arm64-v8a` en `x86_64` de volledige download-URL, pakketversie, omvang en SHA256 vast. Ook ieder geselecteerd ELF-bestand heeft een eigen invoerhash. De pakketten komen van de officiële [Termux-pakketserver](https://packages.termux.dev/apt/termux-main/), met de [Node 24.23.0-builddefinitie](https://github.com/termux/termux-packages/blob/463d49939b992e4ea5acd12e636c4053fb8b3377/packages/nodejs-lts/build.sh). Het zijn Android-binaries; de Termux-app en de pakketbeheerder worden niet opgenomen.

Vanaf de hoofdmap van dit project:

```bash
python3 scripts/prepare-android-runtime.py
```

Voor alleen de emulator-ABI:

```bash
python3 scripts/prepare-android-runtime.py --abi x86_64
```

Het script schrijft de native bestanden naar `packaging/android/app/src/main/jniLibs/` en een controlemanifest naar `build/android-runtime-manifest.json`. Downloads worden bewaard in `build/android-runtime-downloads/`. Deze gegenereerde binaries horen niet in de bronrepository.

Het script leest uitsluitend expliciet genoemde reguliere bestanden uit de `.deb`-archieven. Het installeert geen pakketten en voert geen meegeleverde installatiescripts of binaries uit. Er is geen externe ELF-patcher of Android NDK nodig om deze runtime voor te bereiden.

## Beperkte aanpassing van de ELF-bestanden

De originele pakketten verwijzen naar de bibliotheekmap van Termux. Het voorbereidingsscript past alleen strings in de ELF-dynamic-stringtabellen aan:

- `DT_RUNPATH` en eventueel `DT_RPATH` worden `$ORIGIN`, de map van het native bestand zelf.
- Versienamen zoals `libssl.so.3` worden `libssl.so` in zowel de verwijzingen als de bibliotheeknaam. Android neemt native bestanden met de naam `lib*.so` op in de native bibliotheekmap.
- De Node-executable krijgt de bestandsnaam `libnode.so`. Dit is een uitvoerbaar programma; laad het niet met `System.loadLibrary()`.

De vervangingen passen binnen de oorspronkelijke strings. De omvang, program headers, offsets en native instructies veranderen niet. Het script weigert onbekende afhankelijkheden, verkeerde architecturen, overlappende strings en ELF-segmenten zonder 16 KB-uitlijning. Het controleert dat alle afhankelijkheden naast de executable staan, behalve de publieke Android-bibliotheken `libc.so`, `libm.so` en `libdl.so`.

Beide ABI-mappen bevatten tien bestanden:

| Bestand | Functie |
|---|---|
| `libnode.so` | Node.js 24.23.0 executable |
| `libc++_shared.so` | C++-runtime uit Android NDK r30 |
| `libcares.so` | c-ares 1.34.9 |
| `libcrypto.so`, `libssl.so` | OpenSSL 3.6.5 |
| `libicudata.so`, `libicui18n.so`, `libicuuc.so` | ICU 79.1 met volledige taalgegevens |
| `libsqlite3.so` | SQLite 3.54.1-2 |
| `libz.so` | zlib 1.4 |

De bijbehorende licenties en herkomstgegevens staan in `runtime-licenses/` en moeten ook als APK-assets worden opgenomen.

## Startcontract voor de Android-shell

Gebruik `ProcessBuilder` met afzonderlijke argumenten:

```text
<nativeLibraryDir>/libnode.so
--use-bundled-ca
<filesDir>/program/scripts/android-start.mjs
```

Stel voor uitsluitend dit kindproces de volgende omgeving in:

| Waarde | Instelling |
|---|---|
| `LD_LIBRARY_PATH` | `ApplicationInfo.nativeLibraryDir` |
| `TMPDIR` | Een vooraf aangemaakte private map onder `getCacheDir()` |
| Werkmap | De absolute programmamap onder `getFilesDir()` |
| Profiel/configuratie | De expliciete private paden die de Android-bootstrap gebruikt |
| `WEBSHADE_ANDROID_RUNTIME` | `1` |

`--use-bundled-ca` is verplicht: het pakket gebruikt standaard een CA-pad onder de Termux-map. Deze optie kiest de ingebouwde Node-vertrouwensankers. Certificaatcontrole blijft ingeschakeld; `NODE_TLS_REJECT_UNAUTHORIZED=0` is geen oplossing.

Native code blijft uitsluitend in de door Android geïnstalleerde, niet beschrijfbare APK/native-bibliotheeklocatie. Kopieer de executable of libraries niet naar `filesDir` of externe opslag. Gebruik `android:extractNativeLibs="true"`, legacy native-library packaging, en laat Gradle de gepinde ELF-bestanden niet strippen. [Android 10 en hoger beperken het uitvoeren van code uit de beschrijfbare appmap.](https://developer.android.com/about/versions/10/behavior-changes-10#execute-permission)

De runtime bevat nog ongebruikte fallbackpaden voor shellcommando’s en hulpmiddelen uit Termux. Webshade gebruikt geen npm-installatie, shell of Node-child-process voor de mailfuncties. Mailverbindingen gebruiken de bestaande veilige `dns.lookup()`-adrescontrole en geven daarna het gecontroleerde IP-adres aan IMAP/SMTP door. De runtimecontrole moet DNS, TLS en de concrete mailafhankelijkheden op Android verifiëren.

## Vereiste controle op Android

Een geslaagde ELF-controle is geen bewijs dat de app op Android werkt. Test een geïnstalleerde APK in de app-sandbox, met de echte `targetSdk` en de `ProcessBuilder`-start:

1. De verwachte Node-versie en `process.platform === 'android'`.
2. ESM-imports en de productiedependencies van de server.
3. Encryptie/decryptie, `scrypt`, bestandsschrijven met flush en heropenen van het profiel.
4. Nederlandse `Intl`-functies, DNS en HTTPS met geldige certificaatcontrole.
5. De lokale HTTP-server, app-authenticatie en toegang vanuit de WebView.
6. Lokale mail na herstart zonder internet, profieloverdracht, synchronisatiepauze en app-update met behoud van het profiel.

Test `x86_64` op een Android-emulator en test `arm64-v8a` op een passend apparaat of een geschikte emulator. Een APK met beide ABIs is daarmee nog geen bewijs dat elke Chromebook wordt ondersteund; Android-apps moeten op het apparaat beschikbaar zijn.

Voor de afzonderlijke native controles zijn `scripts/android-runtime-smoke.mjs` en `scripts/android-runtime-tls-smoke.mjs` beschikbaar. De eerste controleert onder meer encryptie, profielopslag, serverdependencies, Nederlandse taalgegevens en volledige/incrementele offline synchronisatie met testgegevens. DNS en publieke HTTPS vereisen netwerktoegang vanuit de testomgeving.

De TLS-controle gebruikt een tijdelijk localhost-testcertificaat. Ze controleert expliciet TLS 1.2 en 1.3, het accepteren van de opgegeven test-CA, en het weigeren van een onbekende CA en een verkeerde hostnaam. Een optioneel derde argument is de poort van een onafhankelijk gestarte lokale TLS-testserver. Daarmee wordt uitsluitend de uitgaande clientrol getest, zoals Webshade die voor mailverbindingen gebruikt.

Bij de x86_64-controle met deze gedeelde OpenSSL-build werkte Node als uitgaande TLS-client. Een Node HTTPS-testserver met de standaard `honorCipherOrder` gaf daarentegen `ERR_SSL_NO_PROTOCOLS_AVAILABLE`; met `honorCipherOrder: false` werkte die testserver. De fixture kiest daarom de cipher-volgorde van de client. De app draait zijn eigen lokale HTTP-server zonder TLS en wijzigt geen TLS-clientinstellingen om deze fixturebeperking te omzeilen. Certificaat- en hostnaamcontrole blijven verplicht.

## Een nieuwe runtime uitbrengen

Werk de lockfile bewust bij vanuit de officiële pakketindex, controleer de Node-beveiligingsupdates en alle gedeelde afhankelijkheden, haal de actuele licenties op en herhaal de Android-controles. Het script volgt geen `latest`-URL en wisselt geen runtime tijdens gebruik. Runtime-updates komen uitsluitend mee in een nieuwe, ondertekende Webshade-APK.
