---
name: pull
description: Haalt de laatste aanpassingen van de groepsrepo op (git pull) en laat zien wat er nieuw is, zodat de student de wijzigingen van de groep ziet. Alleen op vraag van de student (/pull).
disable-model-invocation: true
---

# /pull — laatste aanpassingen ophalen

Doel: de student ziet wat de groep sinds de vorige keer heeft veranderd. Deze stap **wijzigt geen bestanden** en maakt **geen commits**.

## Stappen

1. **Controleer de werkboom.** Draai `git status --short`. Staan er lokale wijzigingen, meld die dan kort en stop: een `git pull` met lokale wijzigingen kan mislukken of ze mengen. Vraag de student eerst om die te committen of te bewaren.

2. **Onthoud de huidige stand.** Noteer `git rev-parse HEAD` als startpunt.

3. **Haal de nieuwe versie op.** Draai `git pull --ff-only`.
   - Lukt het niet (bv. geen remote, of de lokale branch is afgeweken): meld de foutmelding letterlijk en stop. Doe geen `git pull --rebase` of `reset` zonder toestemming van de student.

4. **Toon wat er nieuw is.**
   - Geen nieuwe commits: zeg "Er is niets nieuws binnengekomen" en geef de laatste commit mee.
   - Wel nieuwe commits: draai `git log --format='%h %an: %s' <oud>..HEAD` en `git diff --stat <oud>..HEAD`.
   - Zegt een commit dat iemand een blok claimt of een taak afvinkt, benoem dat in één zin per commit.

5. **Eindig met** een korte samenvatting: wie heeft wat veranderd, en of er iets is dat de eigen blokken raakt (vergelijk met `docs/planning.md` en de eigen `tasks.md`).

## Regels
- Gebruik altijd `--ff-only` voor de pull. Een merge of rebase gebeurt niet automatisch.
- Pas geen bestanden aan en maak geen commits.
- Haal geen gegevens op die buiten de groepsrepo staan.
