# Webshade Mail 0.6.0 — agenda, ICS en accountvolgorde

Deze uitgave voegt een agenda toe aan ieder afzonderlijk mailaccount. Je kunt afspraken maken, ICS-bestanden importeren en een afspraak uit een mailbijlage toevoegen. De app controleert mogelijke overlap met bekende afspraken. Google Agenda kan worden gekoppeld na de eenmalige Google Cloud-inrichting. De volgorde van je mailaccounts is nu zelf instelbaar.

De gedeelde functies zijn bedoeld voor de Windows-installer, de zelfstandige Android-APK, Chromebook/Linux en de handmatige broninstallatie. De online demo werkt met fictieve gegevens. Installatiebestanden, beschikbaarheid en definitieve pakketcontroles staan bij [v0.6.0 op GitHub](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.0). De [teststatus](TESTSTATUS-0.6.0.md) beschrijft de uitgevoerde bron- en browsercontroles en de grenzen daarvan.

## Agenda per account

Open eerst het gewenste mailaccount en kies **Agenda**. Je krijgt een dag-, week- of maandweergave en kunt met **Vandaag** terug naar de huidige datum. Op smalle schermen blijft het overzicht als afsprakenlijst bruikbaar.

Een lokale afspraak heeft een titel, begin en einde, en optioneel een locatie en notities. Afspraken voor een hele dag of meerdere dagen zijn mogelijk. Open een afspraak om haar te bekijken, te wijzigen of te verwijderen. De lokale agenda staat in je profiel en blijft zonder internet bruikbaar. De agenda’s van verschillende mailaccounts blijven afzonderlijk.

## ICS-bestanden en afspraken uit mail

**ICS importeren** controleert eerst het bestand. Je ziet welke afspraken nieuw, al aanwezig, gewijzigd of geannuleerd zijn en selecteert zelf wat je wilt overnemen. Hetzelfde bestand opnieuw importeren herkent bestaande afspraken aan de identificatie uit het bestand. Bijwerken of annuleren van bestaande afspraken vraagt een extra bevestiging. Bestanden met nieuwe identificaties kunnen wel nieuwe afspraken opleveren.

Bij een ondersteunde ICS-bijlage in een mail verschijnt **Toevoegen aan agenda**. Je kunt de afspraak bekijken, de controle op overlap raadplegen en via het importoverzicht toevoegen. Ook een al bewaarde mailbijlage kan zo offline worden gebruikt. De bestemming is de **Lokale agenda van het geopende mailaccount**. Importeren voegt geen afspraken aan Google toe en verstuurt geen uitnodiging of RSVP aan de organisator.

De conflictcontrole gebruikt lokale afspraken en de opgeslagen kopie van de geselecteerde Google-agenda’s. Afspraken die als vrij staan tellen niet mee. Bij ontbrekende, oude of onvolledige Google-gegevens wordt de beperking gemeld. Een controle zonder gevonden overlap betekent dan alleen dat in de beschikbare gegevens geen overlap is gevonden.

Geïmporteerde herhalingen en tijdzones worden verwerkt binnen de grenzen van de ondersteunde ICS-gegevens. Herhalende lokale afspraken zijn in deze uitgave niet als reeks te bewerken; wijzig ze in de oorspronkelijke agenda en importeer opnieuw. Een reeks verwijderen vraagt een bewuste keuze. ICS-alarmen leveren geen automatische meldingen op. Taken en contacten zijn geen agenda-import.

## Google Agenda

Na inrichting gebruik je **Agenda → Google Agenda → Aanmelden bij Google**. Kies je Google-account, geef toestemming en selecteer de agenda’s die je wilt tonen. Geselecteerde agenda’s worden per periode gesynchroniseerd. De app kan een ontbrekende of verouderde periode online op de achtergrond bijwerken; eerder opgehaalde perioden blijven lokaal leesbaar.

Je kunt online afspraken toevoegen, bewerken en verwijderen in geselecteerde agenda’s waarvoor je schrijfrechten hebt. Een wijziging aan een herhalende Google-afspraak geldt alleen voor de geopende afzonderlijke afspraak. Wijzigingen die elders zijn gedaan worden niet blind overschreven: bij een conflict moet je de actuele afspraak opnieuw openen. De app verstuurt vanuit deze formulieren geen uitnodigingen aan deelnemers.

**Google moet eerst worden ingericht.** De download bevat geen vooraf geregistreerde Google-client. Een beheerder schakelt de Google Calendar API in en registreert de app in Google Cloud. Windows/Linux gebruiken een desktopclient; Android gebruikt Google Play-services met de pakketnaam en het ondertekeningscertificaat. Voor een eigen HTTPS-installatie is een passende webclient nodig. Een Gmail-appwachtwoord geeft geen toegang tot Google Agenda. De exacte stappen staan in [Google Agenda instellen](GOOGLE-AGENDA.md).

Koppelen, synchroniseren en wijzigen bij Google vereisen internet. Er is geen offline wachtrij voor Google-wijzigingen. Een lokale afspraak maken blijft wel mogelijk. Na verhuizen of verlopen toestemming kan opnieuw aanmelden nodig zijn. Ontkoppelen verwijdert de koppeling en lokale Google-kopie voor dit mailaccount; het verwijdert geen afspraken bij Google.

## Zelf de accountvolgorde kiezen

Bij meerdere accounts verschijnt **Volgorde wijzigen** onder de accountlijst. Je kunt ook **Instellingen → Accounts → Accountvolgorde wijzigen** openen. Gebruik de knoppen **Omhoog** en **Omlaag**, of versleep het handvat. De nieuwe indeling wordt pas bewaard wanneer je **Volgorde opslaan** kiest. De volgorde blijft in je lokale profiel staan en gaat mee bij profieloverdracht.

## Offline, export en bijwerken

Een volledige **.wmprofile**-export bevat ook de lokale agenda’s, Google-configuratie, opgeslagen Google-afspraken en accountvolgorde. Een losse **Lokale agenda exporteren**-actie maakt een niet-versleuteld ICS-bestand met lokale afspraken; dit bevat geen Google-agenda’s of toegangstokens en vervangt geen profielbackup.

De bestaande mailfuncties blijven aanwezig: afzonderlijke Gmail-/IMAP-accounts, volledige lokale mailsynchronisatie, handtekeningen, meervoudige berichtselectie, Nederlandse typehulp, compacte voorleesbediening, beeldtoestemming, nieuwsbriefopmaak en de optionele onthouden aanmelding. Het rustige opstartscherm en de eerdere Android-opstartreparatie blijven behouden. Deze uitgave bevat geen nieuwe gemeten claim over opstarttijd op een fysiek apparaat.

Windows en Android kunnen een gepubliceerde reguliere versie via **Instellingen → Updates** ophalen. De gebruiker kiest zelf downloaden en installeren. Chromebook/Linux en handmatige Node-installaties vervangen hun programmabestanden handmatig met behoud van profiel en configuratie. Bewaar open afspraken en concepten en laat lopende mail- en agenda-acties afronden voordat je bijwerkt of het profiel overdraagt. Zie [Updates](UPDATES.md).

## Teststatus en gebruiksgrenzen

Gerichte tests controleren onder meer agendaopslag en accountscheiding, ICS-import en uitnodigingen, de agenda-interface, accountvolgorde, Google OAuth en cachegedrag, conflicten bij wijzigen en de native Android-bridge. Deze tests gebruiken gecontroleerde gegevens en nagebootste providers. Ze zijn geen bewijs van een geslaagde live Google-aanmelding. De actuele aantallen en bouwstatus staan in [TESTSTATUS-0.6.0](TESTSTATUS-0.6.0.md).

Er is geen fysieke installatie- of volledige updateronde van 0.6.0 op Windows, Android of Chromebook uitgevoerd. Een Google Cloud-project, echte toestemming en live agendasynchronisatie zijn nog niet getest. De Windows-installer heeft geen uitgeverscertificaat. De APK blijft afhankelijk van Android-ondersteuning en de toegestane installatieroute op de Chromebook; de app staat niet in de Play Store.

De belangrijkste grenzen voor agenda’s staan in [Agenda en ICS](CALENDAR.md): ICS-import tot 2 MiB en maximaal 2.000 afspraakcomponenten, begrensde lokale opslag en weergaveperioden, en alleen werkelijk opgehaalde Google-perioden offline. Een ontbrekende periode of onvolledige synchronisatie mag niet als een lege agenda worden uitgelegd.

Controleer na bijwerken de versie, je bestaande accounts en hun volgorde, enkele bewaarde mails en bijlagen, een lokale afspraak, een ICS-import en offline gebruik. Test Google koppelen afzonderlijk zodra de appregistratie is ingericht. Voor normaal bijwerken hoef je je bestaande profiel niet te verwijderen of je accounts opnieuw toe te voegen.
