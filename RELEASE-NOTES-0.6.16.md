# Webshade Mail 0.6.16 — Gmail-headers eerst, berichtinhoud op aanvraag

## Wat is verbeterd?

- **Sneller zichtbare berichten:** de nieuwste 100 headers uit INBOX worden eerst opgehaald en direct lokaal opgeslagen. De volgende headers en mappen worden in batches verwerkt.
- **Berichtinhoud op aanvraag:** bij openen van een bericht wordt de volledige inhoud opgehaald en versleuteld lokaal bewaard. Eerder opgehaalde inhoud wordt uit de cache gebruikt.
- **Bijlagen op aanvraag:** bijlagen hoeven niet meer tijdens de eerste synchronisatie allemaal te worden gedownload.
- **Time-outs:** vastlopende IMAP-activiteiten worden begrensd (35 seconden voor IMAP-inactiviteit, 40 seconden bij de synchronisatiegateway).
- **Voortgang:** onderscheid tussen beschikbare headers en volledige offline-inhoud. De eerder lokaal opgeslagen berichten blijven behouden.

**Er zit geen notitiemodule in 0.6.16.** Die is pas in de afzonderlijke 0.6.17-bronversie toegevoegd.

## Android-opstartherstel

De eerste nieuw samengestelde Android-APK's startten niet goed doordat de oorspronkelijke native Android-opstartcode nog het versienummer `0.6.15` verwachtte, terwijl de ingebouwde Node-app `0.6.16` of `0.6.17` aangaf. Een opnieuw verpakte APK had daarnaast APK-uitlijningsproblemen.

De herstelde 0.6.16-APK heeft **overeenkomende native/serverversie 0.6.16**, de bestaande pakketnaam `nl.webshade.mail`, de oorspronkelijke Android-certificaatidentiteit en **Android-buildcode 6019**. Die hogere buildcode is bewust gebruikt om installatie over een eerder geïnstalleerde 0.6.17 met lagere buildcode mogelijk te maken.

## Praktijktest op Android

Op 9 december 2026 bevestigde de gebruiker na installatie van de **herstelde 0.6.16**:

- De app start normaal.
- Gmail toont meteen e-mails.
- Bij openen wordt de berichtinhoud correct weergegeven.

Dit is een gebruikerstest, geen volledige onafhankelijke regressietest. Grote mailboxen, achtergrondverwerking, langdurige sessies en alle accounttypen zijn nog niet getest.

## Beschikbaarheid

De herstelde APK is lokaal gebouwd en gecontroleerd: `Webshade-Mail-0.6.16-Android-opstartherstel.apk`. Zie [TESTSTATUS-0.6.16.md](TESTSTATUS-0.6.16.md) voor de hash en controles.

**Let op:** de GitHub-release van 0.6.16 mag pas als reguliere nieuwste release worden gepubliceerd wanneer de exacte herstelde APK als releaseasset aanwezig en geverifieerd is. Anders zou de updater gebruikers een niet-downloadbare versie aanbieden.

Vervang een bestaande Android-installatie via een update; verwijder de app niet om lokale mail en instellingen te bewaren.
