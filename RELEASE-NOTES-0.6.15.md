# Webshade Mail 0.6.15 — Minder lege ruimte onder het mobiele menu

## De Android-systeemruimte één keer reserveren

De Android-app gaf de ruimte voor systeembalken door aan de ingebouwde webweergave nadat die ruimte al aan de buitenkant was gereserveerd. Daardoor kon onder de iconen voor **Mail**, **Agenda** en **Instellingen** een extra lege strook verschijnen.

Versie 0.6.15 verwerkt die ruimte op Android 10 en nieuwer één keer. De vrijgekomen hoogte is beschikbaar voor mail en agenda. De bestaande tikvlakken, iconen, actieve markering en weergavevoorkeuren blijven behouden. De HTML-menubalk is zonder afzonderlijke systeemruimte 49 CSS-pixels hoog, of 57 bij de instelling **Ruim**; de tikvlakken blijven respectievelijk 44 en 52 CSS-pixels hoog.

## Technische afbakening

Op **Android 11 en nieuwer (API 30+)** geeft de native container afgehandelde `systemBars`- en `displayCutout`-insets als nul door. Andere typen, waaronder het toetsenbord (`ime`), blijven beschikbaar voor de WebView. Dit volgt [Googles uitleg over vensterinsets in WebView](https://developer.android.com/develop/ui/views/layout/webapps/understand-window-insets).

Op **Android 10 (API 29)** blijft de bestaande native opvulling behouden, inclusief de oudere gecombineerde toetsenbord- en systeemruimte. `WindowInsets.inset(...)` past alleen de doorgegeven insets aan het kleinere binnenvlak aan, zoals beschreven in de [Android API-documentatie](https://developer.android.com/reference/android/view/WindowInsets#inset(int,%20int,%20int,%20int)). Op **Android 8 en 9 (API 26–28)** blijft het bestaande gedrag ongewijzigd.

De app blijft gewijzigde insets doorgeven en introduceert geen nieuwe schermvullende vensterinstellingen of afhankelijkheden.

De browser/PWA blijft zijn eigen veilige schermruimte verwerken. De bestaande Windows- en Linux-bediening, Google-koppeling en agenda-instellingen zijn behouden. Het menu **Agenda’s** met afzonderlijke zichtbaarheid en bronkleuren is beschikbaar sinds [0.6.14](RELEASE-NOTES-0.6.14.md).

## Bijwerken en controlebereik

De APK voor deze uitgave heet **Webshade-Mail-0.6.15-Android.apk**. Volg de [APK-handleiding](ANDROID-APK.md) of [updatehandleiding](UPDATES.md). De updater biedt de uitgave aan nadat die als reguliere release op GitHub is gepubliceerd.

De [teststatus](TESTSTATUS-0.6.15.md) vermeldt de bronreview, browsermetingen, 23 geslaagde en 2 overgeslagen tests en de gecontroleerde installatiepakketten. De APK heeft dezelfde ondertekening als 0.6.14. Er is geen fysieke installatie- of updateronde op een Android-telefoon of Chromebook bevestigd. Toetsenbord openen en sluiten, gebarennavigatie en schermrotatie vragen nog controle op het doelapparaat.
