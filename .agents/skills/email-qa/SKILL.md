---
name: email-qa
description: Use when asked to audit, review, validate, or test Moby-Dick email markup for structural correctness, client compatibility, responsive behavior, Outlook/VML, Gmail/dark mode, or rendering. Keep findings separate from implementation unless code changes are explicitly requested.
---

# HTML Email QA

Voer een afgebakende technische review uit van HTML-emailcode. Volg `AGENTS.md` voor algemene repositoryafspraken. Deze skill is primair read-only: wijzig geen componenten tenzij de gebruiker expliciet om reparaties vraagt.

## Verantwoordelijkheid

- Controleer markupstructuur, e-mailclientgerichte code, responsive paden, fallbacks en renderingbewijs.
- Maak expliciet onderscheid tussen generieke HTML-e-mail en Deployteq-output.
- Laat gerichte toegankelijkheidsaudits aan `email-accessibility` en template-implementaties aan `deployteq-developer`.

## Werkwijze

1. Bepaal doelbestanden, fragmentcontext, beoogde clients en beschikbare testomgeving; verzin geen ontbrekende clientmatrix.
2. Lees `AGENTS.md`, de relevante starttemplate en alle gewijzigde of gekoppelde varianten.
3. Voer statische controle uit op tags, tabellen, attributen, inline/CSS-relaties, MSO-conditionals, VML-paren en intacte template-expressies.
4. Beoordeel fallback- en randgevallen met de procedures in `references/test-procedures.md`.
5. Raadpleeg de clientreferenties die relevant zijn voor de wijziging. Gebruik betrouwbare bronnen uit `references/reliable-technical-sources.md` wanneer compatibiliteitsclaims uitleg behoeven.

## Kwaliteitscriteria

- Bevindingen zijn reproduceerbaar en wijzen naar bestand en relevante codecontext.
- Classificeer elk resultaat als statische codebevinding, browserpreview of daadwerkelijke e-mailclientrendering.
- Noteer exacte client en versie alleen wanneer die werkelijk zijn gebruikt.
- Benoem onzekerheid, ontbrekende tests en impact; leid geen clientondersteuning af uit hacks of conditional comments.
- Meld geen issue als opgelost zonder de betreffende correctie of rendering opnieuw te controleren.

## Vaste opleverprocedure

1. Geef een korte scope- en testomgevingssamenvatting.
2. Rapporteer bevindingen op impact, met onderscheid tussen bevestigde defecten en risico's.
3. Geef afzonderlijke resultaten voor statische analyse, browserweergave en e-mailclientrendering.
4. Sluit af met niet-geteste clients/versies, overige beperkingen en of implementatiewijzigingen buiten scope zijn gebleven.
