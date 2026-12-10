# E-mailclientcompatibiliteit

## Projectgerichte uitgangspunten

De templates bevatten targeting- en fallbackcode voor meerdere clientfamilies, maar de repository bevat geen clientmatrix of resultaten van automatische of handmatige clientrenders. Behandel aanwezige hacks daarom als implementatie-intentie, niet als bewijs van ondersteuning.

Let bij onderzoek onder meer op:

- desktop Outlook Classic met de Word-renderer versus andere Outlook-ervaringen;
- Gmail-gerichte selectors zoals `u+.body`;
- Outlook.com `[data-ogsb]`-regels;
- Apple/iOS linkdetectie en tekstschaling;
- Yahoo Mail-targeting;
- Samsung Mail-gerichte breedtebehandeling;
- responsive mediaqueries en presentatietabellen.

## Test- en rapportageregels

- Noteer clientproduct, platform en versie/build als bekend.
- Scheid statische code-inspectie, browservertoning en e-mailclientrendering.
- Beschrijf per test de toestand: viewport, dark/light mode, afbeeldingen aan/uit en relevante content.
- Noem een client niet “ondersteund” op basis van CSS selectors, VML, browserpreview of één niet-gespecificeerde test.
- Onderbouw compatibiliteitsinformatie met actuele, primaire bronnen; leg bij veranderlijke ondersteuning de geraadpleegde datum vast.

Zie `outlook-classic-vml.md`, `gmail-dark-mode.md` en `test-procedures.md` voor gerichte controles.
