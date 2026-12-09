# Webshade Mail 0.6.14 — Agenda’s herkennen, tonen en verbergen

## Een menu voor afzonderlijke agenda’s

Open **Agenda’s** boven het agendaoverzicht. Het menu toont de lokale agenda van het actieve mailaccount en de geselecteerde Google-agenda’s. Met de vinkjes toon of verberg je hun afspraken in Dag, Week, Werkweek en Maand. **Alles tonen** maakt alle agenda’s in dit menu weer zichtbaar.

Iedere agenda heeft een herkenbare kleur. Afspraken en hun detailvenster tonen daarnaast de bron: **Lokale agenda** of **Google · agendanaam**. Bij gelijke Google-agendanamen staat ook de agenda-ID. De aanduiding **Alleen lezen** maakt beperkte schrijfrechten zichtbaar.

## Keuze per mailaccount, ook offline

De zichtbaarheid blijft per mailaccount in je profiel bewaard en gaat mee bij profielexport en -import. In de demo wordt de keuze per voorbeeldaccount in die browser bewaard. Ook offline kun je agenda’s tonen of verbergen; voor Google blijven alleen eerder opgehaalde perioden beschikbaar.

Verbergen wijzigt alleen het overzicht. De Google-koppeling, geselecteerde agenda’s en synchronisatie blijven intact. Gebruik **Google-agenda’s kiezen** of **⋯ Meer opties → Google Agenda** om de Google-selectie te beheren. Er worden geen afspraken of Google Cloud-instellingen aangepast door een agenda te verbergen.

## Controles en bijwerken

Voor deze versie zijn **113 TAP-tests geslaagd**. De browsercontrole met voorbeeldgegevens omvat 320, 360 en 1040 pixels breed, offline filteren, bewaarde zichtbaarheid, toetsenbordbediening en bronlabels. Ook zijn 96 JavaScript-bestanden, de HTML-verwijzingen, het appmanifest en twee CSS-bestanden gecontroleerd. De Windows-installer, Android-APK en beide ZIP-pakketten zijn gebouwd en inhoudelijk gecontroleerd vanuit dezelfde vastgezette bron. De [teststatus](TESTSTATUS-0.6.14.md) beschrijft het bewijs, de bestandsgroottes en controlecodes, en de grenzen. Zie de [publieke teststatus](https://github.com/webshadenl/webshade-mail-releases/blob/main/TESTSTATUS-0.6.14.md) en [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.14) voor gecontroleerde bouw- en beschikbaarheidsinformatie. Een echte Google-aanmelding en fysieke installatie op Chromebook zijn hiermee niet bevestigd.

De eerdere Google-foutafhandeling, datumvolgorde en interfaceverbeteringen blijven behouden. Volg de [updatehandleiding](UPDATES.md). Vanaf 0.6.9 kan de app bij openen en terugkeren automatisch controleren; downloaden en installeren beginnen na je eigen keuze. In 0.6.8 voer je één keer zelf **Controleren op updates** uit. De updater biedt 0.6.14 pas aan na publicatie als reguliere release.

Zie [Agenda en ICS](CALENDAR.md) voor de bediening en [Google Agenda koppelen](GOOGLE-AGENDA.md) voor de afzonderlijke Google-inrichting.
