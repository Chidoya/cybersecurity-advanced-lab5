---
name: volgende
description: Geeft een student van lab 5 de volgende open taak uit zijn of haar eigen blok(ken) en legt uit wat die inhoudt, zodat de student weet wat apply zal doen. Alleen op vraag van de student (/volgende).
disable-model-invocation: true
---

# /volgende — wat is mijn volgende taak?

Deze stap voert niets uit en wijzigt geen bestanden. Ze zegt alleen **welke** taak er nu aan de beurt is en **wat** die inhoudt.

## Stappen

1. **Wie ben je?** Lees `git config user.name`. Is die leeg, vraag dan de voornaam van de student.

2. **Laatste versie.** Is er een git-remote, voer dan `git pull --ff-only` uit. Zonder remote: meld het en ga verder.

3. **Welke blokken heb je?** Zoek in `docs/planning.md` de blokken met deze student als eigenaar.
   - Geen blok? Zeg: "Je hebt nog geen blok. Kies er eerst een met `/claim`." Stop hier.

4. **Zoek de volgende taak** in `openspec/changes/<blok>/tasks.md` van die blokken: de eerste taak die nog niet afgevinkt is (`- [ ]`) en waarvan de afhankelijkheden klaar zijn (blokafhankelijkheden in `docs/planning.md`; in `verslag-presentatie` staan ze per taak tussen [haken]).
   - Heeft de student meerdere blokken met een open taak, laat dan kiezen.
   - Wachten al die blokken nog op een ander blok? Zeg op welk blok of welke taak, en van wie dat blok is. Stel voor om intussen een vrij blok te kiezen met `/claim`, of de eigenaar te helpen (in overleg).

5. **Leg de taak uit** in deze structuur:
   - **Blok / taak**: bv. `keycloak-doelwit` — taak 2.1, met de volledige tekst uit tasks.md
   - **Waarom deze taak**: wat ze bijdraagt aan de demo of het verslag, en welke spec-requirement ze dekt (zoek in `openspec/changes/<blok>/specs/`)
   - **Wat er al ligt**: de relevante resultaten en overdrachtsnotities van eerdere taken (uit `docs/voortgang.md`), met links
   - **Klaar als**: het criterium uit de taak, letterlijk
   - **(zelf)-taak?** Zo ja: zeg duidelijk wat de student zelf moet doen, en dat Claude alleen uitlegt, hints geeft en reviewt
   - **Aandachtspunten**: risico's of valkuilen (veiligheid, alleen testdata, PoC eerst reviewen, ...)

6. **Eindig met**:
   "Start nu: `/openspec-apply-change <blok>`. Claude werkt dan alleen taak X.Y uit. Klaar? Gebruik `/klaar`."
