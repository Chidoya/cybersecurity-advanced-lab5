# Handleiding lab 5 — zo werken we samen

We doen opdracht 5 (exploit demo van **CVE-2026-18963**, een account takeover in Keycloak) met Claude Code en OpenSpec.
Het werk is opgedeeld in **7 blokken**. Iedereen **kiest zelf** een blok en werkt het taak per taak af.
Claude legt uit, voert de taak samen met jou uit, controleert het resultaat en houdt de voortgang bij.

Repo: https://github.com/Chidoya/cybersecurity-advanced-lab5 (privé — vraag Jalil om je toe te voegen)

---

## A. Eén keer installeren (Windows, PowerShell)

Sla over wat je al hebt.

1. **Git** — nodig voor de repo en voor Claude Code.
   ```powershell
   winget install Git.Git
   ```
2. **Node.js** — OpenSpec draait erop.
   ```powershell
   winget install OpenJS.NodeJS.LTS
   ```
3. **Claude Code**
   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```
4. **OpenSpec** — nodig voor `/openspec-apply-change` en `/openspec-archive-change`.
   ```powershell
   npm install -g @fission-ai/openspec@latest
   ```
5. **Controleren** — open eerst een **nieuw** PowerShell-venster, zodat de nieuwe commando's gevonden worden.
   ```powershell
   claude --version; openspec --version
   ```

## B. Eén keer de repo ophalen

6. **Klonen** (lukt pas nadat Jalil je als collaborator toevoegde en je de uitnodiging op GitHub aanvaardde).
   ```powershell
   git clone https://github.com/Chidoya/cybersecurity-advanced-lab5.git
   ```
7. **Git-naam controleren.** De commando's herkennen je aan je git-naam, en `/claim` zet die naam in de planning.
   Kies er één en verander hem daarna niet meer.
   ```powershell
   git config --global user.name
   ```
   Leeg? Stel hem in, bv.:
   ```powershell
   git config --global user.name "Yorben"
   ```
8. **Claude Code starten in de map**: typ `claude` in een terminal in de map `cybersecurity-advanced-lab5`,
   of open die map in de Claude-desktop-app.

> Krijg je bij git de fout *"detected dubious ownership"* (gebeurt soms op een externe of F:-schijf)? Voer dan
> het commando uit dat git zelf voorstelt (`git config --global --add safe.directory <pad>`). Dat maakt een
> uitzondering voor alleen die ene map.

## C. Elke keer dat je werkt: de cyclus in Claude Code

| # | Commando | Wat het doet |
|---|---|---|
| 1 | `/orientatie` | Claude praat je bij: wat al gedaan is, wie welk blok heeft, wat nu kan starten. Eindigt met een paar denkvragen. |
| 2 | `/claim` | Je kiest **zelf** een blok, bv. `/claim keycloak-doelwit`. Je naam komt in de planning en wordt gepusht. Eén keer per blok. |
| 3 | `/volgende` | Claude zegt welke taak in jouw blok nu aan de beurt is, waarom, en wanneer ze klaar is. Wijzigt niets. |
| 4 | `/openspec-apply-change <blok>` | Claude voert **die ene taak** uit, samen met jou, en stopt dan. Je typt alleen de bloknaam. |
| 5 | `/klaar` | Claude controleert het resultaat, stelt je een begripsvraag, vinkt de taak af, schrijft de notities en commit + pusht. |
| 6 | herhaal 3 → 5 | Tot alle taken van je blok af zijn. |
| 7 | `/openspec-archive-change <blok>` | Blok afsluiten. Daarna terug naar `/claim` voor een nieuw blok. |

Doe `/volgende`, apply en `/klaar` in **dezelfde** Claude Code-sessie. Begin je een nieuwe dag of werkten de anderen intussen verder? Start dan met `/orientatie`.

## D. Blok of taak?

- **Blok** = een groot doel, een paar dagen werk, bv. `keycloak-doelwit`: "er draait een kwetsbare Keycloak met testdata".
- **Taak** = één kleine stap in dat blok (30–90 min), bv. "2.1 schrijf de docker-compose.yml".

| Blok | Waarover | Kan starten |
|---|---|---|
| `lab-vms` | aanvaller-VM en doel-VM in een afgesloten netwerk | meteen |
| `keycloak-doelwit` | kwetsbare + gepatchte Keycloak, PostgreSQL, Mailpit, testdata | meteen |
| `exploit-onderzoek` | oorzaak, fix, PoC kiezen, aanvalsplan per MITRE-fase | meteen |
| `bunkerweb-proxy` | BunkerWeb als WAF vóór Keycloak | na `keycloak-doelwit` taak 2.1 |
| `aanvalsketen` | de aanval uitvoeren over alle MITRE-fases | na `lab-vms`, `keycloak-doelwit`, `exploit-onderzoek` |
| `waf-test` | houdt BunkerWeb de aanval tegen? | na `bunkerweb-proxy` en `aanvalsketen` |
| `verslag-presentatie` | tekening, verslag, AI-verantwoording, presentatie | skelet meteen, rest op het einde |

Alle details: `docs/planning.md`.

## E. Afspraken

- **Iedereen werkt op `main`.** De commando's doen zelf `git pull` en `git push`.
- **Alleen in het eigen labo**, met **alleen testdata**. Nooit iets aanvallen buiten onze eigen VM's.
- **PoC-code eerst lezen**, en alleen draaien in de aanvaller-VM. Geen Metasploit (behalve als handler).
- **(zelf)-taken** doe je zelf; Claude helpt dan alleen met uitleg, hints en review.
- **Verslag**: Claude mag een eerste draft als inspiratie schrijven, maar je herschrijft het in eigen woorden. De lector vraagt dat je **alles** kan uitleggen.
- **AI-logboek**: `/klaar` schrijft na elke taak zelf een regel in `docs/ai-logboek.md`. Dat hebben we nodig voor de AI-verantwoording.

## F. Waar staat wat?

| Bestand | Inhoud |
|---|---|
| `docs/planning.md` | blokken, afhankelijkheden, wie welk blok heeft |
| `docs/voortgang.md` | overdrachtsnotities: wat iedereen deed en wat de volgende moet weten |
| `openspec/changes/<blok>/tasks.md` | de taken van een blok, met vinkjes |
| `docs/architectuur.md` | hoe de opstelling eruitziet |
| `docs/verslag-template.md` | structuur van het verslag (max. 800 woorden) |
| `docs/ai-logboek.md` | AI-gebruik |
| `CLAUDE.md` | de afspraken die Claude automatisch volgt |
