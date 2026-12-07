# Keuzeverantwoording en controle CVE-2026-0770

Deze tekst controleert de gekozen CVE tegen opdracht 5 en legt uit waarom de testopzet zo is gekozen. Basis voor het verslag van persoon 2.

## 1. Wat de bronnen zeggen over CVE-2026-0770

| Punt | Wat de bronnen zeggen | Betrouwbaarheid |
|---|---|---|
| Soort kwetsbaarheid | Onveilige code-uitvoering in het endpoint `/api/v1/validate/code`, via `exec_globals`. CWE-829 (Inclusion of Functionality from Untrusted Control Sphere). | Consistent in meerdere bronnen (SonicWall, CSA, ZDI). |
| Authenticatie | Niet nodig. | Consistent. |
| CVSS | 9.8 (CVSS v3.1), vector AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H volgens ZDI-26-036. | Zelf de ZDI-pagina niet gelezen in deze sessie. NVD kon niet opgehaald worden (JavaScript-pagina). |
| Getroffen versies | Tot en met 1.7.3 (CSA en SonicWall). | Consistent. Een bron zegt 0.0.31 t/m 1.7.3. |
| Fixversie | Tegenstrijdig: 1.7.4 (één secundaire bron), 1.10.1 (SonicWall, met PR #13696), 1.9.0 (social media, niet betrouwbaar). Snyk zegt "geen fixversie", maar dat is waarschijnlijk verouderd. | Onopgelost. De NVD-pagina en de GitHub-advisory moeten gecontroleerd worden. |
| Oplossing | Volgens SonicWall verwijdert de update de onveilige uitvoering. `validate_code` compileert nu enkel de FunctionDef en voert die niet uit. | Consistent met de oorzaak. |
| Exploit | Publieke PoC-repositories (bijvoorbeeld 0xBlackash/CVE-2026-0770), en volgens SonicWall ook een Exploit-DB-entry. | Consistent. |
| Exploitatie in het wild | CISA KEV, volgens SonicWall en meerdere nieuwsbronnen. Datums verschillen per bron (21 juli 2026 bij CISA-bericht, eerste waarneming 27 juni). | KEV-status consistent, datums onzeker. |

Conclusie: de CVE voldoet aan "kritiek", "exploit bestaat" en "niet complex". De fixversie is het zwakke punt.

## 2. Controle tegen elke eis van opdracht 5

| Eis | Voldaan? | Toelichting |
|---|---|---|
| Kritieke CVE met bestaande exploit | Ja | CVSS 9.8, KEV, publieke PoC. |
| Niet extreem complex | Ja | Eén POST-request, geen memory corruption, geen authenticatie-omweg nodig. |
| Kwetsbare versie vrij downloadbaar | Ja | Docker Hub-image `langflowai/langflow:1.2.0`. |
| Versie valt in de getroffen range | Ja | 1.2.0 is kleiner dan 1.7.3, dus in de range volgens alle bronnen. |
| OS waarop de app draait | Ja | Linux-container. Geen Windows-licentie nodig. |
| Geen app die speciaal kwetsbaar is gebouwd | Ja, met kanttekening | Het is een echte Langflow-release. Maar de docent moet bevestigen dat een container-opstelling van een CVE-versie mag. |
| Geen Metasploit | Ja | Alleen `curl` en Python-`urllib`. |
| Opstelling lokaal of in containers | Ja | Twee lab-VM's: Ubuntu-victim (`172.16.120.128`) met de containers, Kali-aanvaller (`172.16.120.136`). |
| Fase Reconnaissance | Ja | Versiecontrole vanaf Kali: `GET /api/v1/version` via BunkerWeb geeft `1.2.0`. |
| Fase Resource Development | Ja | Payload aangepast en gedocumenteerd. |
| Fase Initial Access | Ja | Via BunkerWeb. |
| Fase Execution | Ja | `id` uitgevoerd in de container. |
| Fase Exfiltration | Ja | `/etc/passwd` van de container naar de listener op Kali (en neptestdata en `secret_key`). |
| Oorzaak in een paar zinnen | Ja | Zie sectie 1. |
| Oplossing in een paar zinnen | Gedeeltelijk | Oplossing is bekend (uitvoering verwijderen), maar de versie is onzeker. |
| Architectuurtekening | Gedeeltelijk | ASCII-schema in de documentatie. Nog een echte tekening maken. |
| BunkerWeb ervoor, aantonen of die tegenhoudt | Ja | WAF aan (ModSecurity en standaard CRS): geblokkeerd met 403. WAF uit: doorgelaten met 200. |
| Standaardregels of eigen regel | Ja | Standaardregels volstaan voor deze payload. |
| Niet-webkwetsbaarheid: waarom een WAF niet helpt | Niet van toepassing | Het is een webkwetsbaarheid. |
| Verslag max 800 woorden en AI-verantwoording | Nog niet | Nog te schrijven. |

## 3. Zijn de tests correct aangepakt?

**Wat klopt**
- Een gecontroleerde vergelijking: alleen `USE_MODSECURITY` en `USE_MODSECURITY_CRS` worden gewijzigd, en BunkerWeb wordt herstart en gecontroleerd voordat er getest wordt.
- De uitvoering wordt bewezen met een bestand in de container, niet alleen met een HTTP-statuscode. Dat voorkomt verkeerde conclusies bij een 200.
- Het valse-200-probleem (de wachtpagina van BunkerWeb) is herkend en in de documentatie opgenomen.
- De aanval gaat van Kali via BunkerWeb naar Langflow op de Ubuntu-victim, en de exfiltratie gaat naar een listener op Kali. Aanvaller en slachtoffer zijn aparte machines. Dat past bij de opdracht.
- De payloads zijn ongevaarlijk: `id`, neptestdata, en het lezen van bestanden (`/etc/passwd`, `secret_key`) zonder iets te wijzigen.
- De decorator-payload past bij de oorzaak zoals SonicWall die beschrijft: code in een FunctionDef wordt tijdens het definiëren uitgevoerd. De fix verwijdert precies dat pad.

**Wat niet klopt of ontbreekt**
1. De payloads staan niet als bestand in de repo. De documentatie vraagt om `body.json` aan te maken, maar het bestand zelf is niet opgeslagen. Dat maakt de test minder reproduceerbaar. Dit moet toegevoegd worden, bijvoorbeeld als `payloads/uitvoering.json` en `payloads/exfiltratie.json`.
2. De conclusie "BunkerWeb blokkeert de aanval" is te breed. We hebben één payload getest met de standaardregels. Bypasses zijn niet onderzocht. De juiste formulering is: "De standaard CRS-regels blokkeren deze payload".
3. De reconnaissance is zwak. Een versiecontrole zou sterker zijn, maar die moet eerst bevestigd worden met de API, en dat hebben we niet gedaan.
4. Het eerste exfiltratie-bewijs liep via het interne netwerk. Dat is inmiddels vervangen. De documentatie moet dat ook duidelijk zeggen, zodat niemand de oude versie reproduceert.
5. De versie 1.2.0 is getest, maar de fixversie is onzeker. De test bewijst dat 1.2.0 kwetsbaar is, niet welke versie de fix bevat.
6. De testrun met de listener gaf dubbele regels. Dat is verklaard, maar het verslag moet het niet als dubbele exfiltratie presenteren.
7. Aanvaller en slachtoffer waren eerst dezelfde Windows-machine. Dat bewijst minder over exfiltratie naar buiten.

**Status van de aanpassingen (bijgewerkt)**
- Payloads staan nu als bestand in `payloads/` (zonder het ongebruikte veld `exec_globals`, zie `DOCUMENTATIE.md` sectie 6.1).
- De formulering over BunkerWeb is aangescherpt naar "de standaard CRS-regels blokkeren de geteste payloads". De regels die afgaan, staan met regel-ID in `DOCUMENTATIE.md` sectie 7.2.
- De versiecontrole is gedaan: `GET /api/v1/version` via de proxy geeft `1.2.0`.
- De opstelling is verhuisd naar twee VM's: Kali als aanvaller, Ubuntu als victim.
- Nog open: uitvoering, neptestdata en `secret_key` opnieuw testen in de Kali/Ubuntu-opstelling (tot nu toe alleen `/etc/passwd`).

## 4. Waarom we het zo gedaan hebben, en de alternatieven

### 4.1 Keuze van de CVE

**Gekozen: CVE-2026-0770.** Argumenten:
- Recent, in KEV, met publieke PoC. Daardoor is de kans klein dat klasgenoten dezelfde CVE kiezen.
- Eén unauthenticated request, dus goed te demonstreren in een presentatie.
- Het endpoint is een echte webkwetsbaarheid, dus een WAF is relevant.

**Alternatief: CVE-2025-3248.** Dezelfde codebasis en hetzelfde endpoint. Argumenten voor dit alternatief:
- De fix staat er duidelijk in: Langflow 1.3.0, en dat is consistent in meerdere bronnen (NVD-referentie, Debian, OSV, Wiz).
- Oplossing is een requirement van de opdracht. Met 2025-3248 kun je die zonder onzekerheid beschrijven.
- Meer publieke documentatie en meer PoC's.

**Afweging:** voor de eis "oplossing" is 2025-3248 sterker. Voor "recent en minder bekend" is 0770 sterker. Die afweging hebben we bij de keuze niet bewust gemaakt. Ik raad aan om de keuze te heroverwegen. Als we bij 0770 blijven, moet het verslag de onzekere fixversie expliciet benoemen.

**Afgewezen: Log4Shell (CVE-2021-44228).** Erg bekend, dus waarschijnlijk door andere groepen gekozen. De standaardregels van WAF's vangen `${jndi:` vaak al af, dus de WAF-vergelijking is minder interessant.

**Afgewezen: Plex2Shell (CVE-2026-96652 en drie andere).** Vier stappen, uren werk om te begrijpen, en de exacte kwetsbare versie was niet duidelijk. Te veel risico met twee dagen.

**Afgewezen: Apache 2.4.49/2.4.50 path traversal (CVE-2021-41773).** Ook een webkwetsbaarheid, maar oud en bekend.

### 4.2 Keuze van de opstelling

**Gekozen: BunkerWeb all-in-one 1.6.8 en Langflow in Docker, op een Ubuntu-VM als victim, met Kali als aanvaller.** Argumenten:
- Eén BunkerWeb-container. Dat is het minst aan configuratie en het snelste om op te zetten. De opdracht zegt zelf: "Het eenvoudigste is om BunkerWeb als container naast de kwetsbare applicatie te zetten".
- Langflow en BunkerWeb in Docker: sneller en reproduceerbaar, en de opdracht staat containers toe. Alleen BunkerWeb publiceert een poort (`8080`).
- Aparte VM's voor aanvaller (Kali, `172.16.120.136`) en victim (Ubuntu, `172.16.120.128`): de aanval en de exfiltratie gaan echt over het netwerk, van de ene machine naar de andere.
- Vast subnet `10.20.30.0/24`: nodig omdat Docker geen vrij adresbereik meer had.

**Alternatief: BunkerWeb in de gesplitste opzet** (scheduler, UI, database, Redis). Dat is dichter bij productie, maar het is veel meer om te beheren. Dat past niet in twee dagen, en de WAF-werking blijft hetzelfde.

**Afgewezen: alles op één machine.** Dat was de eerste opzet (Windows-host met Docker Desktop). Het werkte, maar aanvaller en slachtoffer waren dezelfde machine, dus de exfiltratie verliet de server niet echt.

### 4.3 Keuze van de exploit-payload

**Gekozen: een decorator.** Argumenten:
- Eén request, zonder terugkoppeling van de uitvoer nodig.
- Het werkt op 1.2.0 en past bij de oorzaak zoals SonicWall die beschrijft.

**Afgewezen: `os.popen(...)` op modulniveau.** Die werkte niet: de validator voert modulniveau-code niet uit op de manier die we verwachtten.

**Afgewezen: reverse shell.** Die is niet nodig voor de demo, en de opdracht vraagt alleen om bewijs van uitvoering. Een reverse shell voegt risico toe zonder extra bewijswaarde.

### 4.4 Keuze van de WAF-test

**Gekozen: WAF aan en uit vergelijken** (`USE_MODSECURITY` en `USE_MODSECURITY_CRS` samen op `"yes"` of `"no"`). Argumenten:
- Dat beantwoordt de vraag van punt 7 direct: standaard of eigen regel nodig.
- Eén variabele wordt gewijzigd, dus het verschil komt echt door de WAF.

**Alternatief: eigen ModSecurity-regel schrijven.** Nu niet nodig, omdat de standaard CRS blokkeert. Die stap wordt pas relevant als we een bypass vinden. Dat is een aparte, extra test.

### 4.5 Keuze van de exfiltratie

**Gekozen: Python `urllib` vanuit de Langflow-container, naar een listener op Kali (`172.16.120.136:9000`).** Argumenten:
- Geen `curl` of `wget` in de container nodig.
- De data gaat echt van de victim naar de aanvaller-VM, en niet binnen de opstelling.
- Hoofddemo is `/etc/passwd`: een bestand dat al op de server staat, zonder setup. Neptestdata (`NEP-TESTDATA-001`) toont alleen het kanaal aan.

**Afgewezen: listener in een aparte container op het interne netwerk.** Dat was de eerste opzet, maar daardoor verliep de exfiltratie binnen de omgeving en was de aanvaller niet echt buiten de keten. Dat is correct afgekeurd.

## 5. Conclusie

De CVE voldoet aan de eisen van de opdracht, behalve de duidelijkheid van de fixversie. De tests zijn gecontroleerd en vergelijkbaar opgezet. De voornaamste verbeteringen zijn: payloads opslaan in de repo, de conclusie over BunkerWeb aanscherpen, en de keuze van CVE opnieuw afwegen met het oog op de oplossing.
