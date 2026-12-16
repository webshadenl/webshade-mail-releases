# Webshade Mail 0.6.74 — Testresultaten

## Meldingsgeluiden

De vier melodieën zijn lokaal gegenereerd. Het Android-pakket bevat dezelfde WAV-bestanden voor het luistervoorbeeld en voor meldingen op de achtergrond. De bestanden duren tussen 1,48 en 2,16 seconden. Ze beginnen en eindigen op stilte.

Chromium speelde de vier voorbeelden af. De bediening paste bij schermbreedtes van 320, 360, 384, 412 en 1024 pixels. Ook in een volledig testprofiel uit het uitgepakte Windows-pakket werkten de bediening en het afspelen. Op smalle schermen opent het menu via **Meer opties → Instellingen → Meldingen**. Na opnieuw laden bleven de beide keuzes bewaard. Een wijziging in het agendavenster liet het mailgeluid intact.

De zes nieuwe tests controleerden de geluidsbestanden, één geluid per groep nieuwe berichten, stille agendameldingen, het standaardgeluid, het luistervoorbeeld zonder meldingsrechten, het bewaren van keuzes, het Android-verzoek en geblokkeerd automatisch afspelen.

De [proef in Google Chrome](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49745457796) opende een leeg profiel, activeerde meldingsrechten en controleerde twee meldingen via de service worker. De mailmelding speelde Dauw één keer af. De agendamelding bleef stil. Beide meldingen kwamen in de lijst van Chrome te staan zonder extra systeemgeluid. Dezelfde proef doorliep de bediening op zes schermbreedtes van 320 tot 1440 pixels.

## Gedeelde code en bestanden

De syntaxis van 143 JavaScript-bestanden, het appmanifest en de HTML-verwijzingen zijn gecontroleerd. De lokale testronde telde 655 geslaagde tests. De twee opstarttests die Unix-sockets vereisen zijn apart uitgevoerd op de GitHub-testmachines. De vier pakketten komen voor alle 153 gedeelde bestanden overeen met de bron. De controles gebruikten testgegevens.

## Android

De [Android-build](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49742919931) controleerde de bron van 0.6.73 en de gewijzigde Android-bestanden. De APK heeft versiecode 6077 en dezelfde ondertekenaar als 0.6.73. De ondertekeningssleutel bleef buiten de GitHub-bouwomgeving.

Op [Android 12L en Android 16](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49746659583) is 0.6.73 geïnstalleerd en met de nieuwe APK bijgewerkt. Beide emulators hebben de app gestart, herstart en een lokaal testprofiel aangemaakt. Terug sloot een dialoog en bracht de app vanuit de inbox naar de achtergrond.

De proef opende **Meer opties → Instellingen → Meldingen**, koos **Dauw** en verstuurde een lokale mailtestmelding. Android registreerde de melding op het kanaal `incoming.dauw` met geluidsbron `android.resource://nl.webshade.mail/raw/dauw`. Eerdere testpogingen konden de menukeuze of de melding niet bevestigen. De uiteindelijke proef gebruikte een hoger venster en tikte op het keuzemenu zelf. De APK bleef ongewijzigd.

## Windows

De MSI bevat 3.374 gecontroleerde bestanden. De [test op Windows Server 2022](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49744257465/job/153240004647) controleerde de installatie, de snelkoppelingen, het herstel, het starten en herstarten, het behoud van een versleuteld testprofiel en de verwijdering.

Microsoft Defender met definities 1.467.21.0 vond geen bedreigingen in de geteste MSI en de geïnstalleerde bestanden. Het resultaat geldt voor dit bestand en deze definities. De MSI heeft geen digitale handtekening van Webshade. Windows kan ‘Onbekende uitgever’ melden.

## Reikwijdte

Er is geen test op een fysieke Android-telefoon, Chromebook of Windows-pc uitgevoerd. De tests controleren de geluidsbestanden, het starten van afspelen en de instellingen. De hoorbaarheid via de luidspreker van een specifiek toestel is niet beoordeeld.
