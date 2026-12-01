---
name: commit-push
description: Commit de eigen wijzigingen op main met een duidelijke boodschap en pusht ze naar de groepsrepo (git pull --rebase vóór de push). Alleen op vraag van de student (/commit-push).
disable-model-invocation: true
---

# /commit-push — wijzigingen committen en pushen

Doel: de student zet de eigen wijzigingen snel op de gedeelde `main`, zonder bestanden per ongeluk mee te nemen.

## Stappen

1. **Wie ben je?** Lees `git config user.name`. Is die leeg, stop en vraag de student om die in te stellen.

2. **Bekijk de wijzigingen.** Draai `git status --short` en `git diff --stat`.
   - Geen wijzigingen: zeg dat er niets te committen is en stop.
   - Zijn er bestanden die geheimen kunnen bevatten (`.env`, `credentials*`, `*.key`, `*.pem`, `.claude/settings.local.json`): neem ze **niet** mee, en waarschuw de student.
   - Staan er bestanden in `.gitignore` of grote binaire bestanden (bv. de `.tar`-images van blok B): neem ze niet mee.

3. **Kies de bestanden expliciet.** Voeg alleen de bestanden toe die bij de wijziging horen, met `git add <bestand> ...`. Gebruik geen `git add -A` of `git add .`.

4. **Schrijf de commit-boodschap.** Maak een korte, concrete boodschap in het Nederlands, die zegt wat er veranderd is (bv. `opstelling: docs/opstelling.md met versies Keycloak toegevoegd`). Laat de student de boodschap zien voor je commit en pas hem aan als dat gevraagd wordt.

5. **Commit.** Gebruik de boodschap met de attributieregel uit de systeeminstructie:
   ```
   git commit -m "<boodschap>" -m "Co-Authored-By: Claude Haiku 5.5 <noreply@anthropic.com>"
   ```

6. **Haal eerst de nieuwe versie op en pusht.** Draai `git pull --rebase`, daarna `git push`.
   - Bij een conflict: stop, meld welke bestanden conflicteren, en doe niets zelf. Laat de student beslissen.
   - Mislukt de push om een andere reden: meld de foutmelding letterlijk.

7. **Eindig met** de commit-hash, de boodschap en de bestanden die mee zijn gegaan.

## Regels
- Commit en push alleen als de student het vraagt (`/commit-push`).
- Gebruik nooit `--force` of `--no-verify`.
- Commit op `main`, zoals de groepsafspraak in `CLAUDE.md` is.
