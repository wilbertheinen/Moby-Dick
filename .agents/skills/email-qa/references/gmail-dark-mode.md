# Gmail en dark mode

## Bestaande aanknopingspunten

`start.html` bevat onder andere `color-scheme`, `prefers-color-scheme`, dark-modekleuren en de Gmail-gerichte `u+.body`-selector. Er zijn ook Outlook.com `[data-ogsb]`-regels. De Deployteq-starttemplate vertaalt kleurwaarden via templatecode; zie `../../deployteq-developer/references/deployteq-template-code.md`.

## Controlepunten

- Controleer of aanpassingen bestaande `u+.body`-regels en aanpalende link-/detectiecorrecties behouden.
- Inspecteer expliciete dark-mode styles, contrast, CTA's, afbeeldingen en eventuele verborgen lichte/donkere assets.
- Bekijk zowel clients die expliciete dark-mode CSS gebruiken als automatische kleurtransformaties waar relevant; veronderstel geen identiek gedrag tussen clients.
- Controleer componentkleuren samen met de gedeelde templatekleuren.
- Test niet alleen CSS in een browser: noteer exacte Gmail-app/webomgeving, platform en mode voor werkelijke renders.

Aanwezigheid van dark-mode metadata of selectors garandeert geen ondersteuning of ongewijzigde kleurweergave in Gmail.
