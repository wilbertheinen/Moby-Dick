# Testprocedures voor Moby-Dick e-mailcode

## Beschikbare basis

De repository heeft geen aangetroffen package-manifest, buildscript, geautomatiseerde HTML-validator, testconfiguratie of e-mailclienttest. Installeer geen tooling voor een kleine wijziging zonder noodzaak en expliciete onderbouwing.

## Statische controle

1. Inspecteer de volledige wijziging en de betreffende starttemplate.
2. Controleer tabelnesting, sluitende tags, geldige attributen, fragmentgrenzen en relevante CSS/inline styles.
3. Controleer MSO-conditionals en VML in samenhang; controleer Deployteq-expressies op onbedoelde wijzigingen.
4. Inspecteer alle relevante `a`/`b`-varianten zonder ze automatisch allemaal aan te passen.
5. Rapporteer statische validatie apart van elke visuele controle.

Een objectbestand is een fragment. Valideer of preview het daarom waar passend in de bedoelde starttemplate, niet alleen als zelfstandig HTML-document. Voor Deployteq-specifieke code is gerenderde platformoutput de relevante artefactcontrole als die omgeving beschikbaar is.

## Visuele en inhoudelijke scenario's

Controleer wanneer relevant:

- normale desktop- en mobiele breedte rond het bestaande breakpoint;
- afbeeldingen uitgeschakeld, geblokkeerd of niet geladen;
- ontbrekende of deels niet-ondersteunde CSS;
- dark mode en licht thema;
- lange koppen, CTA's, URL's en afwijkende contentlengtes;
- interactieve enhancement uitgeschakeld en de statische fallback;
- links, visuele hiërarchie en leesvolgorde.

## Renderbewijs

- Browserpreview is browserweergave, geen e-mailclientrendering.
- Echte clientrendering vraagt een ontvangen/verzonden testbericht in de benoemde client en versie.
- Rapporteer methode, exacte client/platform/versie indien bekend, testcondities en waargenomen afwijkingen.
- Als een renderomgeving niet beschikbaar is, meld dit als beperking; simuleer of suggereer geen resultaten.
