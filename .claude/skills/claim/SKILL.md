---
name: claim
description: Laat een student van lab 5 zelf een blok kiezen (of vrijgeven) en zet die keuze als eigenaar in docs/planning.md. Alleen op vraag van de student (/claim, eventueel met een blok, bv. /claim keycloak-doelwit of /claim B).
disable-model-invocation: true
---

# /claim — zelf een blok claimen

De student kiest **zelf** welk blok hij of zij doet. Claude stuurt niet: toon de mogelijkheden en laat de keuze bij de student.

## Stappen

1. **Wie ben je?** Lees `git config user.name`. Is die leeg, vraag dan de voornaam van de student.

2. **Laatste versie.** Is er een git-remote, voer dan `git pull --ff-only` uit. Zonder remote: meld het en ga verder.

3. **Toon de blokken** uit `docs/planning.md`, aangevuld met de stand uit `openspec/changes/<blok>/tasks.md` (en `openspec/changes/archive/` voor afgewerkte blokken), in één tabel:

   | Blok | Change | Waarover (1 zin, uit proposal.md) | Taken | Eigenaar | Kan starten? |

   - **Kan starten?**: "ja", "wacht op …" (volgens de afhankelijkheden in `docs/planning.md`) of "afgewerkt".
   - Zeg welke blokken deze student nu al heeft.

4. **Keuze.**
   - Gaf de student een blok mee (`/claim keycloak-doelwit` of `/claim B`), gebruik dat. Anders: vraag welk blok de student wil. Geef **geen** advies, tenzij de student erom vraagt.
   - **Blok is vrij**: ga naar stap 5.
   - **Blok heeft al een andere eigenaar**: zeg wie, en dat de student dat eerst met die persoon afspreekt. Verander niets. Zegt de student dat het afgesproken is (de eigenaar geeft het af, of ze doen het samen), zet dan beide namen of de nieuwe naam, zoals afgesproken.
   - **Blok is afgewerkt**: zeg dat en laat opnieuw kiezen.
   - **Blok moet nog wachten**: kiezen mag. Zeg alleen op welke blokken of taken het wacht, zodat de student weet wanneer hij of zij kan starten.
   - **Vrijgeven**: zegt de student dat hij of zij een eigen blok wil afgeven, haal dan de naam weg. Noteer in `docs/voortgang.md` een korte notitie over waar het blok staat, zodat de volgende eigenaar kan verdergaan.

5. **Schrijf de keuze weg.**
   - Zet de naam in de kolom "Eigenaar" van het blok in `docs/planning.md`.
   - Commit alleen dat bestand: `git commit -m "planning: <naam> claimt blok <blok>" -- docs/planning.md` (of `-- docs/planning.md docs/voortgang.md` bij vrijgeven).
   - Is er een remote, push dan meteen. Mislukt de push door nieuwe commits: `git pull --rebase`. Heeft iemand anders het blok intussen genomen? Draai je wijziging terug, meld het, en laat opnieuw kiezen.

6. **Eindig met**:
   "Blok `<blok>` is van jou. Lees het plan in `openspec/changes/<blok>/proposal.md` en `design.md`, en start met `/volgende`."
