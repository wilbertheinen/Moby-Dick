---
name: email-documentation
description: Use when asked to create or update Moby-Dick project documentation about its email patterns, templates, architecture, development workflow, compatibility assumptions, or validation procedures.
---

# Moby-Dick Documentatie

Maak of onderhoud projectdocumentatie die overeenkomt met de broncode. Volg `AGENTS.md` voor algemene repositoryafspraken. Deze skill is documentatiegericht: wijzig geen e-mailcomponenten, styles of templatecode om documentatie te ondersteunen.

## Verantwoordelijkheid

- Documenteer repositorystructuur, rol van starttemplates en fragmenten, werkprocessen en geverifieerde projectmogelijkheden.
- Werk bestaande documentatie bij in plaats van concurrerende uitleg toe te voegen, tenzij een nieuwe pagina duidelijk nodig is.
- Behandel compatibiliteits- en toegankelijkheidsclaims met dezelfde bewijsgrenzen als `email-qa`.
- Laat technische implementaties aan `email-developer` of `deployteq-developer`; laat gespecialiseerde audits aan `email-accessibility` en `email-qa`.

## Werkwijze

1. Lees `AGENTS.md`, de bestaande `README.md` en de relevante bronbestanden voor elk beschreven feit.
2. Scheid geobserveerde codepatronen, bedoelde werking en daadwerkelijk geteste uitkomsten.
3. Houd generieke HTML-e-mail en Deployteq-templategedrag expliciet gescheiden.
4. Vermeld ontbrekende build-, test- of renderinfrastructuur als huidige repo-waarneming, niet als blijvende garantie.
5. Voeg alleen documentatiebestanden toe die direct door het verzoek worden gevraagd of noodzakelijk zijn om de gevraagde documentatie bruikbaar te maken.

## Kwaliteitscriteria

- Feiten zijn terug te voeren op huidige bestanden of opgegeven testresultaten.
- Geen claim over clientcompatibiliteit, toegankelijkheid, browserweergave of Deployteq-runtime zonder passende test.
- Voorbeelden weerspiegelen bestaande structuur en verwijderen geen beperkingen of fallbacks uit hun context.
- Documentatie is compact, scanbaar en vrij van herhaalde algemene instructies uit `AGENTS.md`.
- Alleen gevraagde documentatiebestanden wijzigen; geen tools of afhankelijkheden toevoegen.

## Vaste opleverprocedure

1. Noem de documentatiebestanden en de bronbestanden die de inhoud onderbouwen.
2. Controleer alle genoemde paden, bestandsnamen en technische claims tegen de huidige repository.
3. Rapporteer of documentatie-only controles zijn uitgevoerd; voer geen onnodige browser- of e-mailclienttests uit.
4. Meld onbevestigde aannames en welke claims bewust als niet-getest zijn beschreven.
