---
name: orientatie
description: Geeft een student context over lab 5 - wat er al gedaan is, wie wat deed, hoe de onderdelen samenhangen en wat er nog moet gebeuren - zodat de student weet waar hij of zij aan begint. Alleen op vraag van de student (/orientatie).
disable-model-invocation: true
---

# /orientatie — waar staan we?

Doel: de student moet na deze uitleg begrijpen **wat** er al gebouwd is, **waarom**, en **hoe het samenhangt**, zodat de volgende taak geen blinde uitvoering wordt. Pas in deze stap **geen bestanden** aan.

## Stappen

1. **Laatste versie binnenhalen.** Is er een git-remote, voer dan `git pull --ff-only` uit. Zonder remote of bij een fout: meld dat kort en ga verder met de lokale versie.

2. **Lees de bronnen** (allemaal, niet alleen de vinkjes):
   - `docs/planning.md` (blokken, afhankelijkheden, eigenaars)
   - de `tasks.md` van elk actief blok in `openspec/changes/*/` (niet `archive/`)
   - `docs/voortgang.md` (alle overdrachtsnotities)
   - `docs/architectuur.md` en de `design.md` van de blokken die in gang zijn (beslissingen, open vragen)
   - `git log --oneline -20` (recente commits)
   - de `docs/`-bestanden waar de notities naar verwijzen (bv. `opstelling.md`, `exploit.md`, `stappenplan.md`)
   - gearchiveerde blokken in `openspec/changes/archive/` en de specs in `openspec/specs/`: dat is wat al afgewerkt en vastgelegd is
   - optioneel: `openspec list` voor de cijfers per blok (zie CLAUDE.md voor de aanroep via WSL)

3. **Leg uit in deze structuur** (kort en concreet, in het Nederlands):

   ### Het grote plaatje
   Twee à drie zinnen: wat de demo uiteindelijk toont, en in welke golf (zie `docs/planning.md`) het project nu zit.

   ### Voortgang per blok
   Een tabel: blok, change, `x/y taken`, eigenaar, status (gearchiveerd / bezig / kan starten / wacht op …).

   ### Wat er al gedaan is
   Per afgewerkte taak of gearchiveerd blok (nieuwste eerst): wie, wat het oplevert, waar het staat, en belangrijke beslissingen of valkuilen uit de overdrachtsnotities. Groepeer kleine taken. Verwijs naar bestanden als klikbare links.

   ### Hoe het nu in elkaar zit
   De huidige toestand van de opstelling: welke componenten draaien al, hoe ze verbonden zijn, wat nog ontbreekt. Gebruik een kleine ASCII-schets als dat helpt.

   ### Wie doet wat
   Welke blokken van wie zijn (uit `docs/planning.md`), en welke blokken nog vrij zijn.

   ### Wat er nog moet gebeuren
   Welke blokken en taken nu kunnen starten (hun afhankelijkheden zijn klaar), welke nog wachten en op wat. Vermeld de open vragen uit de design.md-bestanden die nog niet beantwoord zijn.

   ### Even nadenken
   Stel 2 à 3 korte vragen die de student moet kunnen beantwoorden voor hij of zij verder werkt, bv. "Waarom staat Keycloak achter BunkerWeb en niet rechtstreeks open?" of "Wat bewijst de test met de gepatchte versie?". Geef de antwoorden **niet** meteen; bespreek ze als de student antwoordt.

4. **Eindig met**: "Klaar om verder te gaan? Heb je nog geen blok, kies er dan een met `/claim`. Anders: `/volgende`."

## Regels
- Verzin geen voortgang: wat niet in de bestanden of commits staat, is niet gedaan.
- Spreken notities en vinkjes elkaar tegen (bv. taak afgevinkt maar geen notitie)? Meld dat.
