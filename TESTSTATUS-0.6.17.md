# Teststatus — Webshade Mail 0.6.17

## Beschikbare pakketten en integriteit (lokale bouw)

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-0.6.17-Android.apk` | 77131107 | `094cc41ce82a5a32869aa940b4cbf3dafb46b50d06703299ec289c067240cc52` |
| `Webshade-Mail-0.6.17-broncode.zip` | 1926884 | `e49a2e741ad6fcbcc418ae29b749904562abacdb9be75d48345fa2bb786e62ca` |
| `Webshade-Mail-ChromeOS-0.6.17.zip` | 1933304 | `eda85ac151ca44a0b08dee386d09289514db0deb05a6eed67c7073aee6fb5967` |

Dit is een controle van de bestanden in de lokale werkomgeving; de bestanden zijn **niet** als releaseassets op GitHub gecontroleerd.

## Functionele testresultaten

- De zes gerichte notitie- en Google Takeout-importtests zijn geslaagd, inclusief duplicaten, foutieve ZIP en export/import.
- De gerichte beveiligde notitie-API-test (authenticatie en CSRF) is geslaagd.
- De voorgaande ontwikkelronde meldde 43 geslaagde gerichte tests voor header-eerst-synchronisatie. Dit is geen bewijs van een live Gmail-test op een apparaat.
- De volledige oudere Android-/integratietestset gaf fouten of onuitvoerbare scenario's in de ontwikkelomgeving; die zijn niet als geslaagd afgetekend.

## Android-installatie en certificaat

De APK gebruikt pakketnaam `nl.webshade.mail`. De build is gemaakt met de teruggevonden privé-ondertekeningsbackup uit de projectbibliotheek. De oorspronkelijke releasecertificaatvingerafdruk is SHA-1 `16:D0:4B:66:35:3E:2D:33:AF:57:8A:3E:EE:65:F0:FF:20:AF:B5:2D`. De APK-v2-ondertekening werd bij de bouw gecontroleerd. De privésleutel en backup zijn niet opgenomen in de openbare bronpakketten of repository.

De installatie **over een bestaande 0.6.15-app**, Gmail-aanmelding en volledige synchronisatie, grote Google Keep-Takeout-archieven, systeembalken en schermrotatie zijn nog niet op een echt toestel geverifieerd.

## Publicatiestatus

Versie 0.6.17 is op dit moment **een gebouwde kandidaat, geen openbare release**. De laatste gecontroleerde openbare release is 0.6.15. Publiceer 0.6.17 pas als alle vereiste assets op de releasepagina staan en hun SHA-256-controlecodes overeenkomen.
