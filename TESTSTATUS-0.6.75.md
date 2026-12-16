# Webshade Mail 0.6.75 — Testresultaten

## Synchronisatie en bediening

Bij een gesimuleerde time-out werkte de controle van de eerste map. De app bewaarde de foutcode en de naam van de volgende map. Een nieuwe synchronisatie rondde de controle af. Een afzonderlijke weergavetest controleerde dat de app het aantal fouten en het aantal nog niet volledig gecontroleerde mappen uit elkaar houdt, ook wanneer alle getelde berichtkoppen zijn verwerkt.

In Chromium is de bezem getest op een breed scherm, met ingeklapte zijbalk en op smallere schermen. De controle omvatte selecteren en deselecteren, de plaats van de knop en het openen van Opschonen via het menu op 384 pixels breedte.

## Pakketten

Alle 153 gedeelde bestanden van de vier pakketten zijn vergeleken met de bron. De syntaxis van 145 JavaScript-bestanden, het appmanifest en de HTML-verwijzingen zijn gecontroleerd. Lokaal slaagden 659 tests. Twee tests vereisten Unix-sockets en zijn op GitHub uitgevoerd. De twee Linux-testmachines doorliepen elk 66 gerichte tests zonder overgeslagen onderdelen, inclusief die twee opstarttests.

## Android en ChromeOS

De [Android-build](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49782845660) leverde de app voor versiecode 6078. Het certificaat van de APK komt overeen met dat van 0.6.74. De tests op [Android 12L](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49785586464/job/153379649500) en [Android 16](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49785586464/job/153379649580) installeerden eerst 0.6.74 en werkten die bij naar 0.6.75. Starten, herstarten, Terug, het randgebaar en naar de achtergrond gaan zijn geslaagd op beide x64-emulators. De ChromeOS-zip is uitgepakt en gecontroleerd. Er is geen fysieke telefoon of Chromebook gebruikt.

## Windows

De [Windows-systeemvakapp](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49783216361) is gebouwd met de Microsoft C#-compiler. [De volledige Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49786996155) draaide op een nieuwe Windows Server 2022 x64-testmachine. Defender met definities 1.467.24.0 meldde geen bedreigingen bij de scans van de MSI, de downloadmap en de geïnstalleerde bestanden voor en na herstel.

- Het installatiepakket is uitgepakt en alle 3.376 bestanden zijn gecontroleerd. De Node-runtime had een geldige OpenJS-handtekening.
- Installeren, herstellen van een gewijzigd bestand en verwijderen zijn geslaagd. Het testprofiel bleef behouden. De doelen en werkmappen van de snelkoppelingen in Start en op het bureaublad zijn gecontroleerd.
- De Windows-app is als grafisch programma gestart en daarna nogmaals geopend. De lokale server bleef dezelfde. Het testprofiel bleef bruikbaar na de herstart. De opdrachten voor openen en afsluiten via het systeemvak werkten.
- De eerste twee proeven brachten fouten in het testscript aan het licht. Windows voegde een afsluitende padseparator toe en een tijdelijke map bleef in gebruik. De definitieve proef vergelijkt de werkmap zonder die separator en ruimt uitsluitend het eigen testprofiel op. De MSI en de APK bleven ongewijzigd.

De detectie van een bestaande Chrome-webapp is getest met gesimuleerde profielmappen, inclusief de terugval naar de standaardbrowser. De plaats van het systeemvakpictogram, het dubbelklikken met de muis en het openen van een echte Chrome-webapp op een persoonlijke Windows 10- of 11-pc zijn niet handmatig getest.

**De MSI en de systeemvakapp hebben geen digitale handtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Een scan is een momentopname. Laat Defender ingeschakeld en laat een geblokkeerd bestand in quarantaine.

## Controlegetallen

| Bestand | SHA-256 |
| --- | --- |
| SHA256SUMS.txt | `d95ee4a0ed4f39a290bef0fbb382facd3a6d128ac9e29aa69223a3f7b447f977` |
| Webshade-Mail-0.6.75-Android.apk | `b6d8474521788110b42528775a97567fb9baab322701fc3611025b76945257cd` |
| Webshade-Mail-ChromeOS-0.6.75.zip | `c2ce87ce75eec57c71766acd848dde1be1195a80ecae6fd3b288a53be739c056` |
| Webshade-Mail-Setup-0.6.75-x64.msi | `7bc60cda0f6131489089ca254741c67d92ee11c6dacc9b62142339819928bb10` |
| webshade-mail-0.6.75.zip | `0d9868f20299f168e969152100aa6ad006d16cfc7f0a777d7b58c57bb8fc28f1` |
