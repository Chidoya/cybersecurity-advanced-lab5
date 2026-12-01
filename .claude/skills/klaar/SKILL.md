---
name: klaar
description: Controleert of de taak van een student in lab 5 echt klaar is, vinkt ze af, schrijft de overdrachtsnotitie en de AI-logregel, en commit en pusht. Zegt ook wanneer een blok gearchiveerd mag worden. Alleen op vraag van de student (/klaar).
disable-model-invocation: true
---

# /klaar — taak afronden en overdragen

## Stappen

1. **Welke taak?** Neem de taak waaraan in deze sessie gewerkt werd (via `/volgende` en `/openspec-apply-change`). Is dat niet duidelijk, toon dan de open taken uit de blokken van deze student (`docs/planning.md`, eigenaar = `git config user.name`) en vraag welke het is.

2. **Controleer het "klaar als"-criterium** van de taak in `openspec/changes/<blok>/tasks.md`:
   - Wat je zelf kan nagaan (bestanden, configuratie, documentatie, `docker compose config`, ...): ga het na.
   - Wat alleen in de labo-VM's te zien is: vraag de student om het bewijs (commando-output, een screenshot, een logregel) en beoordeel dat.
   - Controleer ook of de documentatie die de taak vraagt bestaat en klopt.

3. **Begripscheck.** Stel 1 à 2 korte vragen over het werk ("Wat doet deze instelling?", "Waarom faalt de aanval hier?"). Bij een (zelf)-taak en bij verslagtekst die uit een AI-draft komt is dit verplicht. Is het antwoord onvoldoende: leg het uit en vraag opnieuw. Ga niet verder tot de student het in eigen woorden kan uitleggen.

4. **Niet in orde?** Som op wat er ontbreekt, met concrete volgende stappen. Vink niets af en stop hier.

5. **In orde? Rond af:**
   - Vink de taak af in `openspec/changes/<blok>/tasks.md` (`- [ ]` → `- [x]`), als dat nog niet gebeurd is.
   - Schrijf **zelf** een overdrachtsnotitie bovenaan het logboek in `docs/voortgang.md`, volgens het sjabloon in dat bestand, op basis van wat er in deze sessie gebeurde (wat gedaan, waar het staat, beslissingen, valkuilen, wat de volgende moet weten). Hou ze beknopt: een collega die er niets van weet, moet er genoeg aan hebben om verder te werken.
   - Voeg **zelf** in `docs/ai-logboek.md` een regel toe voor deze taak: datum, naam van de student, tool (Claude Code), waarvoor AI gebruikt werd en wat de student zelf deed (bv. "zelf uitgevoerd in de VM", "AI-draft herschreven", "begripsvraag beantwoord").
   - Toon beide teksten kort aan de student. Die mag ze aanvullen of corrigeren, maar hoeft niets aan te leveren.
   - Valideer: `openspec validate <blok>` (zie CLAUDE.md voor de aanroep via WSL).

6. **Commit en push.**
   - Toon eerst `git status` en de lijst met bestanden die mee gaan. Commit nooit secrets, echte persoonsgegevens, grote binaire bestanden (images, `.tar`-exports, VM-schijven) of `.env`-bestanden; meld ze als ze er staan.
   - Commit: `git commit -m "<blok> X.Y: <korte omschrijving>"`
   - Is er een remote: `git pull --rebase` en dan `git push`. Bij een conflict: help het op te lossen, en overschrijf nooit het werk van een collega.

7. **Eindig met:**
   - Hoeveel taken er in dit blok nog open staan, en of er door deze taak blokken van anderen kunnen starten (`docs/planning.md`). Noem die dan, met hun eigenaar.
   - Zijn **alle** taken van dit blok afgevinkt: "Blok `<blok>` is af. Archiveer het met `/openspec-archive-change <blok>`. Daarna kan je met `/claim` een nieuw blok kiezen." Archiveer niet zelf.
   - Anders: "Volgende taak? `/volgende`."
