# Webshade Mail 0.6.8 — Vast menu met icoontjes

## Mail, Agenda en Instellingen onderaan

Het vaste horizontale hoofdmenu bevat drie knoppen met een icoon en tekst:

- **Mail** met een envelop.
- **Agenda** met een kalender.
- **Instellingen** met een tandwiel.

Op desktop staat de balk linksonder, onder de accounts en mappen. Op een telefoon staat hij onderaan het scherm. Je kunt tussen Mail en Agenda wisselen zonder eerst door het zijmenu te scrollen.

De losse links onderaan het zijmenu zijn samengebracht onder **Instellingen**. Daar vind je **Accounts**, **Handtekeningen**, **Leesbaarheid & typen**, **Offline & verhuizen**, **Updates** en **De app**.

## Breder instellingenscherm

Op grotere schermen gebruikt het instellingenvenster **50vw**: de helft van de vensterbreedte. Het venster is waar mogelijk minimaal 700 pixels breed en maximaal 90vw. Op schermen tot en met 1024 pixels breed gebruikt het **90vw**. Formuliervelden, handtekeningen en knoppen lopen op smalle schermen onder elkaar door.

## Bijwerken

Gebruik het passende pakket voor Windows, Android, Chromebook/Linux of een handmatige Node-installatie. Bewaar open wijzigingen en volg de bestaande [updatehandleiding](UPDATES.md).

Bij de overdrachtsmelding op een oudere Windows-installatie blijft één handmatige installatie nodig. De reparatie uit 0.6.7 is opgenomen; de updatehelper wordt uit de nu geïnstalleerde launcher gekopieerd. Installeer de nieuwe installer voor dezelfde Windows-gebruiker over de bestaande installatie.

Open op Windows en Android **Instellingen → Updates → Controleren op updates** om de gepubliceerde versie op te halen. Gebruik internet en schakel **Synchronisatie pauzeren (lokale modus)** uit voor deze controle. Downloaden en installeren beginnen pas na je eigen keuze. Android vraagt daarnaast installatiebevestiging. Chromebook/Linux en handmatige Node-installaties werk je handmatig bij volgens de handleiding.

## Controles

Er zijn **101 bestaande tests** geslaagd en **87 JavaScript-bestanden**, HTML-verwijzingen en appmanifest zijn gecontroleerd. De demo is in de browser nagekeken op smalle en brede schermen, met grotere tekst en alle zes instellingentabs. De Windows-installer en Android-APK zijn op versie en pakketinhoud gecontroleerd; de Android-ondertekening is geverifieerd.

Er is geen fysieke installatie- of volledige updateronde van deze versie op Windows, Android of Chromebook uitgevoerd. De [teststatus](TESTSTATUS-0.6.8.md) bevat de uitgevoerde controles, pakketmetingen en hun grenzen.
