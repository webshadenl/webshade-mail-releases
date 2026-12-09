# Voorlezen en meelezen

Webshade Mail 0.6.5 heeft een kleine luidsprekerknop bij een bericht of concept. Tijdens het luisteren verschijnen compacte pauze- en stopknoppen. Stem en snelheid stel je in bij **Instellingen → Leesbaarheid & typen**. Je start het voorlezen zelf; de app begint niet automatisch te praten wanneer je een bericht opent of typt.

Op een telefoon staat de luidsprekerknop tijdens het lezen in de compacte bovenbalk, naast het account en **Meer**. De knop blijft direct bereikbaar wanneer de algemene appkop en zoekbalk verborgen zijn. Het kleine opmaakicoon naast de luidsprekerknop wisselt de weergave van het geopende bericht.

## Aan de slag

Open een ontvangen bericht of het schrijfvenster en klik op de **luidsprekerknop**, met de toegankelijke naam **Lees voor**. De knop gebruikt de ingestelde lokale Nederlandse stem en snelheid. Wil je die aanpassen, open dan **Instellingen → Leesbaarheid & typen** en zoek het onderdeel **Voorlezen**. Daar kun je de stem en snelheid kiezen en een voorbeeldtekst beluisteren.

De snelheid loopt van **0,6×** tot **1,5×**. Begin bijvoorbeeld met 0,8× als je rustig wilt meelezen, en pas de stand aan aan wat je prettig vindt. Dezelfde snelheid kan met verschillende stemmen anders klinken. In de lokale installatie gaan stemkeuze en snelheid mee in je mailprofiel en de profiel-export. De stem zelf moet op het nieuwe apparaat beschikbaar zijn; anders kies je daar een andere lokale Nederlandse stem. De online demo bewaart de voorkeuren alleen in de browser.

| Bediening | Wat je ermee doet |
| --- | --- |
| Luidsprekerknop / Lees voor | Start het voorlezen van het geopende bericht of concept. |
| Pauzeren | Onderbreekt het voorlezen zodat je even kunt nadenken of meelezen. |
| Hervatten | Gaat verder na een pauze. |
| Stop | Beëindigt het voorlezen. |
| Stem en Snelheid, in Instellingen | Kiest een stem en tempo en biedt een voorbeeld om te beluisteren. |
| Stemmen vernieuwen, in Instellingen | Vraagt opnieuw op welke geschikte lokale Nederlandse stemmen beschikbaar zijn. |

Gebruik **Tab** en **Shift+Tab** om langs de bediening te gaan. **Enter** of **Spatie** bedient een knop; een keuzelijst kun je met de pijltjestoetsen veranderen. De focusrand laat zien welk onderdeel actief is.

## De tekst volgen

Bij een bericht of concept blijft de gewone leestekst zichtbaar. Het grote, permanente voorleesblok is daar verwijderd. De apptekst heeft de gekozen grootte: 18, 22 of 26 pixels bij standaardzoom. Je kunt daarnaast vergroten en **Meer contrast** inschakelen.

Het uitgebreide paneel **Voorlezen** blijft bij Instellingen beschikbaar voor de stemproef. Daar toont een meeleesvak de zin van de voorbeeldtekst die aan de beurt is. De knoppen **Vorige zin** en **Volgende zin** horen bij die proefbediening.

Als de gekozen stem informatie over afzonderlijke woorden doorgeeft, krijgt het uitgesproken woord een duidelijke achtergrond, onderstreping en vettere tekst. Sommige stemmen geven die informatie niet door. Dan blijft de hele huidige zin zichtbaar, zonder een nauwkeurige woordmarkering. De app simuleert geen markering op basis van een geschatte spreeksnelheid.

De voortgang en woordmarkering horen bij het proefpaneel in Instellingen. Het meeleesvak is geen tweede teksteditor: wijzigingen breng je in je bericht aan. Een schermlezer krijgt statuswijzigingen zoals starten, pauzeren en stoppen; er wordt niet ieder woord opnieuw aangekondigd.

## Welke stemmen je kunt kiezen

Op Windows en bij de Linux/browserinstallatie toont de app uitsluitend Nederlandse stemmen die de browser als **lokaal** opgeeft. De Android-app gebruikt de native Android-spraakmotor en biedt alleen geïnstalleerde Nederlandse stemmen aan die geen netwerkverbinding vereisen. Daar kunnen Nederlandse en Vlaamse stemmen bij zitten. De precieze lijst hangt af van je besturingssysteem, geïnstalleerde stemmen en browser of spraakmotor.

Een stem die in Windows of ChromeOS aanwezig is, verschijnt niet vanzelfsprekend ook in de browserlijst. Ook een natuurlijk klinkende systeemstem kan uitsluitend voor bepaalde systeemfuncties beschikbaar zijn. Webshade Mail kan deze toegang niet zelf toevoegen.

De ingebouwde voorleesfunctie stuurt de tekst niet naar een externe spraak- of AI-dienst en kiest bij een ontbrekende lokale stem geen online vervanger. Andere spraakfuncties die je zelf in Windows of ChromeOS gebruikt, hebben hun eigen instellingen.

## Geen Nederlandse stem beschikbaar?

Open **Instellingen → Leesbaarheid & typen** en klik bij de steminstellingen op **Stemmen vernieuwen**. Sommige browsers en Android-spraakmotoren vullen de stemlijst pas later. Is de lijst nog leeg, controleer dan de instellingen van je apparaat. Na installatie van een stem kun je Chrome of de Android-app helemaal sluiten, opnieuw openen en de stemlijst opnieuw opvragen.

### Windows

Microsoft beschrijft de volgende route voor extra systeemstemmen:

1. Open de instellingen van Verteller met **Windows+Ctrl+N**.
2. Kies bij de steminstellingen **Verouderde stemmen toevoegen**.
3. Open onder **Stemmen beheren** de optie **Stemmen toevoegen**.
4. Kies Nederlands en laat de installatie afronden.
5. Open Chrome opnieuw en gebruik in Webshade Mail **Stemmen vernieuwen**.

De precieze menunamen kunnen per Windows-versie verschillen. Microsoft vermeldt onder andere Frank voor Nederlands en Bart voor Vlaams. De [officiële lijst en installatie-instructies van Microsoft](https://support.microsoft.com/nl-nl/accessibility/windows/narrator/appendix-a-supported-languages-and-voices) geven de actuele mogelijkheden. Dat een stem met Verteller werkt, is geen garantie dat Chrome dezelfde stem aanbiedt.

### Android-app, ook op een Chromebook

Installeer een **lokale Nederlandse stem** bij de actieve spraakmotor in de taal- of tekst-naar-spraakinstellingen van de Android-omgeving. De precieze route verschilt per apparaat en spraakmotor. Alleen Nederlands als systeemtaal kiezen downloadt niet altijd de benodigde stemgegevens. Open daarna de app opnieuw en vernieuw de stemmen. Een nog te downloaden stem of een stem die internet vereist, wordt niet aangeboden.

Op een Chromebook gaat het bij deze APK om de Android-spraakmotor. Een stem in de gewone ChromeOS-instellingen is niet automatisch een Android-stem. Zie [de Android-handleiding en teststatus](ANDROID-APK.md).

### Chromebook met de Linux/browserinstallatie

Open **Instellingen → Toegankelijkheid → Tekst-naar-spraak**. Onder **Spraakinstellingen voor tekst-naar-spraak** kun je de beschikbare spraakengines en stemmen bekijken. Kies waar beschikbaar een Nederlandse stem. Extra stemmen worden via die systeeminstellingen beheerd. Zie de [officiële Chromebook-hulp over taal en stem](https://support.google.com/chromebook/answer/11221616?hl=nl-NL).

Controleer daarna opnieuw de stemlijst in Webshade Mail. De systeeminstellingen bepalen wat ChromeOS kan gebruiken; de browser bepaalt welke stemmen de webapp te zien krijgt.

Als de webapp geen geschikte stem kan gebruiken, biedt ChromeOS ook **Selecteer om voor te lezen**. Zet dit in de toegankelijkheidsinstellingen aan. Selecteer tekst en druk op **Zoeken+S** of **Launcher+S**, afhankelijk van je toetsenbord. Je kunt ook de zoektoets ingedrukt houden en een tekstgebied aanwijzen. De [Google-handleiding voor tekst hardop voorlezen](https://support.google.com/chromebook/answer/9032490?hl=nl) beschrijft het kiezen van tekst, pauzeren, snelheid en stoppen. Dit is een afzonderlijke ChromeOS-functie met eigen steminstellingen.

## Als het anders klinkt of reageert dan verwacht

| Situatie | Wat je kunt proberen |
| --- | --- |
| Je hoort niets | Controleer systeemvolume, uitvoerapparaat en of het geluid van het browsertabblad aanstaat. Probeer opnieuw met Lees voor. |
| Er staat geen Nederlandse stem in de lijst | Vernieuw de stemmen en controleer de taal- en spraakinstellingen hierboven. |
| De stem leest te snel | Kies een lagere snelheid en beluister een korte zin opnieuw. |
| Pauze of hervatten werkt anders dan verwacht | Stop en start opnieuw. Het gedrag kan per browser, spraakmotor en stem verschillen. |
| Bij de stemproef is de zin zichtbaar maar het woord beweegt niet mee | De stem levert mogelijk geen bruikbare woordinformatie. Je kunt de zin blijven volgen. |
| Je hoort twee stemmen tegelijk | Stop één van de voorleesfuncties; een systeemschermlezer of Selecteer om voor te lezen kan los van de app actief zijn. |
| Een naam, afkorting of adres klinkt verkeerd | Controleer de geschreven tekst zelf. Uitspraak is geen spelling- of inhoudscontrole. |

Voorlezen wijzigt of verstuurt geen bericht. Voor echte mailfuncties is de lokale installatie nodig; de online demo gebruikt voorbeeldberichten.

## Achtergrond

De Windows- en Linux/browserinstallatie gebruikt voor de lokale stemselectie de browserinformatie [SpeechSynthesisVoice.localService](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice/localService). Het opnieuw laden van de stemlijst sluit aan op [voiceschanged](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/voiceschanged_event). De woordmarkering gebruikt [boundary-events](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/boundary_event), die niet door iedere combinatie van browser en stem worden geleverd.
