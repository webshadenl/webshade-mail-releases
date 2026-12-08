# Webshade Mail 0.6.2 — compactere agenda op mobiel

Deze uitgave vermindert de ruimte die de agenda op een telefoon inneemt. De aanpassing zit in de gedeelde interface van Windows, Android, Chromebook/Linux en de handmatige broninstallatie.

## Meer agenda tegelijk in beeld

- De kop en de periodebediening zijn compacter.
- Lagere uurvakken laten meer uren tegelijk zien in Dag, Week en Werkweek.
- Smallere dagkolommen tonen meer dagen tegelijk. Een dag met overlappende afspraken krijgt zo nodig extra breedte om de afspraakblokken naast elkaar te houden.
- De strook voor hele dagen verschijnt alleen als de getoonde periode zulke afspraken bevat.
- Maand heeft op een smal scherm compacte datumvakken. Iedere datum heeft één knop met, waar nodig, een badge met het aantal afspraken. Open de datum om de afspraken in Dag te bekijken.

Scrollen blijft binnen de agenda. Dag, Week, Werkweek en Maand blijven beschikbaar en de gekozen weergave blijft per account bewaard. Grotere tekst, hoog contrast en toetsenbordbediening blijven beschikbaar; je leesvoorkeuren worden niet teruggezet.

Nieuwe afspraken maak je via **Nieuwe afspraak** of een tijdvak. **⋯ Meer opties** bevat ICS-import, Google Agenda, vernieuwen, exporteren en terug naar mail. Zie [Agenda en ICS](CALENDAR.md) voor de volledige bediening.

## Bijwerken

Gebruik het passende 0.6.2-pakket op de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.2). Windows en Android gebruiken hun bestaande updatefunctie; Chromebook/Linux en de handmatige broninstallatie volgen [de updatehandleiding](UPDATES.md). Een normale programma-update behoudt het lokale profiel. Afspraken hoeven niet opnieuw te worden geïmporteerd.

## Teststatus en gebruiksgrenzen

De [meegeleverde teststatus](TESTSTATUS-0.6.2.md) beschrijft het controlebereik. Uitgevoerde controles en pakketgegevens horen bij de publieke teststatus van deze release. Eerdere resultaten gelden niet automatisch voor 0.6.2.

De Google-koppeling verandert in deze uitgave niet. Google Agenda vereist eerst registratie van de app in Google Cloud; de download bevat geen vooraf geconfigureerde Google-client. Echte Google-toestemming en live synchronisatie zijn niet getest. Volg [Google Agenda instellen](GOOGLE-AGENDA.md).

ICS-import gaat naar de lokale agenda en verstuurt geen RSVP. Google-wijzigingen vereisen internet. De bestaande import-, herhalings- en opslaggrenzen staan in [de agendahandleiding](CALENDAR.md#grenzen-in-062).
