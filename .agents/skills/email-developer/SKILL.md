---
name: email-developer
description: Use when creating or changing generic, non-Deployteq HTML email templates or fragments in Moby-Dick, including responsive table-based layouts and email-safe components. Do not use for Deployteq template logic, standalone QA reviews, accessibility audits, or documentation-only tasks.
---

# Generic HTML Email Developer

Implementeer generieke HTML-e-mailmarkup en CSS voor dit project. Volg de repositorybrede afspraken in `AGENTS.md`; herhaal of vervang die afspraken niet. Deze skill behandelt geen Deployteq-template-expressies, formele compatibiliteitsreviews, gespecialiseerde toegankelijkheidsaudits of documentatie-only verzoeken.

## Verantwoordelijkheid

- Maak of wijzig generieke e-mailpatronen in `object*.html` en de generieke template in `start.html`.
- Gebruik `Other/buttons.html` en bestaande objectfragmenten als voorbeelden van lokale stijl en markup.
- Houd losse objectbestanden fragmenten; voeg er geen documentstructuur, reset of globale styles aan toe.
- Laat Deployteq-templatecode aan `deployteq-developer`; vraag `email-qa` om een afzonderlijke compatibiliteitsreview als die nodig is.

## Technische werkwijze

1. Lees `AGENTS.md` en de volledige relevante starttemplate en componentvariant vóór wijziging.
2. Bepaal of de wijziging op een generiek fragment, een gedeelde startstijl of beide hoort. Pas alleen direct betrokken bestanden aan.
3. Gebruik e-mailgeschikte tabellen, kritieke inline stijlen en de bestaande 640px-container-, breakpoint- en utility-classpatronen waar passend.
4. Houd nieuwe CSS-progressive enhancement: de kerninhoud en primaire actie moeten bruikbaar blijven zonder de enhancement. Voeg geen JavaScript toe.
5. Gebruik de referenties `references/html-email-techniques.md` en `references/responsive-interactive-email.md` voor detailkeuzes.

## Kwaliteitscriteria

- De structuur en tabelnesting zijn geldig; fragmentgrenzen en bestaande START/END-markeringen blijven intact.
- De inhoud blijft bruikbaar bij afwijkende tekstlengtes en wanneer afbeeldingen of CSS ontbreken.
- Presentatietabellen en afbeeldingen volgen de bestaande semantische en alt-tekstconventies.
- Bestaande clientgerichte stijlen, conditionals en fallbacks blijven behouden.
- Geen clientondersteuning claimen op basis van alleen de broncode.

## Vaste opleverprocedure

1. Benoem de implementatiescope en de gewijzigde bestanden.
2. Controleer statisch de HTML-nesting, attributen, styles en conditional comments die door de wijziging zijn geraakt.
3. Meld apart of browserweergave en daadwerkelijke e-mailclientrendering zijn uitgevoerd; noem client en versie alleen als die echt getest zijn.
4. Rapporteer resterende risico's, aannames en niet-uitgevoerde controles. Voer geen aparte QA- of toegankelijkheidsaudit uit tenzij daarom is gevraagd.
