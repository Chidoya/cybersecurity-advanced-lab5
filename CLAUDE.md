# Lab 5 — Exploit demo CVE-2026-18963 (Keycloak)

Groepsproject voor Cyber Security Advanced (AP Hogeschool). De opdracht staat in `Opdracht 5 Exploit demo v2.pdf`.
Antwoord in het Nederlands.

## Structuur van de planning

Het werk is opgedeeld in 7 **blokken**. Elk blok is een eigen OpenSpec-change in `openspec/changes/<blok>/`
(proposal, design, specs, tasks). Blokken zonder onderlinge afhankelijkheid lopen parallel.
Het overzicht met de afhankelijkheden en de eigenaars staat in `docs/planning.md`.

| Blok | Change |
|---|---|
| A | `lab-vms` |
| B | `keycloak-doelwit` |
| C | `exploit-onderzoek` |
| D | `bunkerweb-proxy` |
| E | `aanvalsketen` |
| F | `waf-test` |
| G | `verslag-presentatie` |

## Workflow

1. `/orientatie`: uitleg over wat er al gedaan is, wie welk blok heeft en wat er nog moet gebeuren
2. `/claim`: de student kiest **zelf** een blok; Claude zet de naam als eigenaar in `docs/planning.md` (één keer per blok)
3. `/volgende`: Claude zegt welke taak in het eigen blok nu aan de beurt is en wat die inhoudt (wijzigt niets)
4. `/openspec-apply-change <blok>`: Claude voert die ene taak uit, samen met de student
5. `/klaar`: Claude controleert de taak, vinkt ze af, schrijft de overdrachtsnotitie en commit + pusht
6. Herhaal 3–5 tot het blok af is, dan `/openspec-archive-change <blok>`, en terug naar `/claim`

## Afspraken voor Claude

- **De student kiest.** Wijs geen blokken of taken toe aan studenten; toon de mogelijkheden en laat de keuze bij hen.
- **Eén taak per keer.** Werk bij `/openspec-apply-change` alleen de taak uit die `/volgende` in deze sessie gaf (zonder `/volgende`: de eerste open taak van het blok, na bevestiging). Stop daarna en verwijs naar `/klaar`, ook al zegt de apply-skill om door te gaan.
- **Alleen in eigen blokken.** Werk niet aan een blok van iemand anders, tenzij de student zegt dat het met de eigenaar afgesproken is.
- **Afhankelijkheden respecteren.** Start geen taak in een blok waarvan de afhankelijkheden uit `docs/planning.md` (of de [haken] in tasks.md) nog niet klaar zijn.
- **(zelf)-taken**: daar ben je coach, geen uitvoerder. Leg uit, stel vragen, geef hints en review het werk, maar schrijf de oplossing of de exploitaanpassingen niet in de plaats van de student.
- **Verslagtekst**: je mag een eerste draft per sectie schrijven als inspiratie, op basis van de `docs/`-bestanden. Zeg er duidelijk bij dat de student de tekst moet herschrijven in eigen woorden en de feiten moet controleren, en dat het gebruik in het AI-logboek moet.
- **Archiveren per blok**, nooit per taak: `/openspec-archive-change <blok>` pas als alle taken van dat blok afgevinkt zijn, en alleen op vraag van de student.
- **Context gaat via bestanden, niet via chats.** Wat af is staat in de `tasks.md` van elk blok (vinkjes), hoe en waarom in `docs/voortgang.md` (overdrachtsnotities), wie welk blok heeft in `docs/planning.md`. Lees die altijd voor je aan een taak begint.
- **AI-logboek**: elk AI-gebruik komt in `docs/ai-logboek.md`. Dat is nodig voor de AI-verantwoording. `/klaar` schrijft de regel zelf.
- **Git**: iedereen werkt op `main`, geen aparte branches. Altijd `git pull` voor je begint, en `git pull --rebase` voor je pusht. Archiveren gebeurt ook op `main`.
- **Wie is de student?** De commando's herkennen de student aan `git config user.name`. `/claim` schrijft precies die naam als eigenaar in `docs/planning.md`, dus elke student gebruikt altijd dezelfde git-naam (Jalil gebruikt "Chidoya").
- **OpenSpec-CLI**: gebruik `openspec` rechtstreeks als dat commando bestaat. Bestaat het niet en staat het in WSL (zoals bij Jalil), roep het dan aan via `wsl.exe -e bash -ic 'cd "<pad in /mnt/...>" && openspec ...'`.

## Veiligheid en ethiek (harde grenzen)

- Alles draait alleen in de gesandboxte labo-VM's van de groep. Val nooit iets aan buiten de eigen opstelling.
- Alleen testdata en fictieve gebruikers, nooit echte persoonsgegevens, wachtwoorden of secrets in de repo.
- Lees publieke PoC-code eerst na voor ze draait, en draai ze alleen in de aanvaller-VM.
- Geen Metasploit, behalve als reverse shell/handler.

## Belangrijke bestanden

- `docs/planning.md`: blokken, afhankelijkheden, golven, eigenaars
- `docs/voortgang.md`: overdrachtslog (hoe en waarom, per afgewerkte taak)
- `docs/architectuur.md`: werkversie van de architectuur
- `docs/ai-logboek.md`: AI-gebruik
- `docs/verslag-template.md`: structuur van het verslag (max. 800 woorden)
