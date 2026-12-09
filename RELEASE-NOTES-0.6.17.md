# Webshade Mail 0.6.17 — Notities en snellere Gmail-synchronisatie

## Wat is nieuw?

Deze bronversie bouwt voort op 0.6.15 en bevat de header-eerst-mailaanpak die eerder voor 0.6.16 is voorbereid.

- **Mail eerst zichtbaar:** nieuwe berichten beginnen met lokaal bewaarde headers. De nieuwste 100 headers van INBOX krijgen voorrang, daarna volgen andere berichten in batches.
- **Inhoud op aanvraag:** een geopend bericht wordt opgehaald en vervolgens versleuteld lokaal bewaard. Bijlagen worden niet standaard allemaal vooraf gedownload.
- **Time-outs en voortgang:** begrenzing van vastlopende IMAP-activiteiten en onderscheid tussen headerverwerking en volledig gedownloade inhoud.
- **Notities:** vierde navigatieonderdeel naast Mail, Agenda en Instellingen, met tekstnotities, afvinklijstjes, labels, kleuren, vastpinnen, archief, prullenbak, zoeken en lokale mediabijlagen.
- **Google Keep-import:** eenmalig importeren vanuit een Google Takeout-ZIP met Keep-JSON, voorbeeldcontrole en herkenning van dubbele notities.
- **Notities exporteren/importeren:** JSON-reservekopie, met controle op dubbele notities.

## Beperkingen

Notities worden **lokaal in het versleutelde app-profiel** opgeslagen; synchronisatie tussen apparaten is nog niet ingebouwd. Keep wordt niet continu gekoppeld. Herinneringsdatums worden opgeslagen, maar er zijn nog geen automatische herinneringsmeldingen. Gedeelde notities, locatieherinneringen en handgeschreven tekeningen ontbreken. De Takeout-importlimiet is 23 MB per upload en 5 MB per media-item.

## Android-build

Het lokaal gebouwde Android-pakket heet `Webshade-Mail-0.6.17-Android.apk`, pakketnaam `nl.webshade.mail`, met dezelfde releasecertificaatidentiteit als de eerdere Android-uitgaven. Het is nog **niet als openbare GitHub-release gepubliceerd**. Plaats pas een `v0.6.17`-release als de bijbehorende APK onder **Assets** daadwerkelijk beschikbaar is; anders kunnen bestaande apps een onvolledige update aangeboden krijgen.

De Android-package is niet fysiek getest met een Gmail-account of Google Takeout-bestand. De status en SHA-256-controlecodes staan in [TESTSTATUS-0.6.17.md](TESTSTATUS-0.6.17.md).

## Installeren

Installeer een uiteindelijk gepubliceerde, geverifieerde Android-APK **over de bestaande app**. Verwijder de bestaande app niet: daardoor kunnen lokale mailgegevens en instellingen verloren gaan. Controleer bij de eerste start de lokale accounts en begin met een kleine Gmail-synchronisatie.
