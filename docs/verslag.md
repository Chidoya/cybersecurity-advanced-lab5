# Verslag — Opdracht 5: end-to-end demo van een aanval

**CVE-2026-0770 — Remote Code Execution in Langflow**

> De resultaten hieronder komen uit een echte host-run (zie
> `smoke-test-results.md`); voeg nog je eigen screenshots van de VM-demo toe. De
> AI-verantwoording (`ai-justification.md`), de architectuurtekening en
> screenshots tellen **niet** mee voor de 800 woorden.

## Gekozen kwetsbaarheid en CVE

Ik demonstreer **CVE-2026-0770**, een kritieke kwetsbaarheid (CVSS 9.8) in
**Langflow**, een low-code tool om LLM-"flows" te bouwen. Het endpoint
`POST /api/v1/validate/code` voert door de gebruiker aangeleverde Python-code
**uit** terwijl het die "valideert". Het endpoint verwacht wel een token, maar de
getroffen image heeft **AUTO_LOGIN** aan: `GET /api/v1/auto_login` geeft **zonder
inloggegevens** een geldig token. In de praktijk is de aanval dus
**ongeauthenticeerd**. Er bestaat een publieke exploit
(`affix/CVE-2026-0770-PoC`); de kwetsbare versie is vrij beschikbaar als
containerimage (`langflowai/langflow`), dus ze voldoet aan alle voorwaarden.

## Stappenplan van de aanval (MITRE ATT&CK)

1. **Reconnaissance** — `exploit.py --mode recon` identificeert het doel als
   Langflow, leest de versie (`/api/v1/version`) en controleert of
   `/api/v1/validate/code` antwoordt.
2. **Resource Development** — de publieke PoC uitgebreid tot één tool (recon,
   execution, reverse shell, exfiltratie) en een `nc`-listener klaargezet als
   reverse-shell-handler.
3. **Initial Access + Execution** — zonder inloggegevens een token halen via
   `auto_login`, dan via `validate/code` een commando uitvoeren
   (`--mode exec --cmd id`), daarna een interactieve **reverse shell**
   (`--mode shell`).
4. **Exfiltration** — `--mode exfil` haalt de geseede **neppe** testdata
   (dummy API-keys, een testflow) op naar de aanvaller. Geen echte
   persoonsgegevens.

Resultaat in mijn lab (versie **1.7.3**): ongeauthenticeerde RCE bevestigd. `id`
gaf `uid=1000(user) gid=0(root)` — het proces draait dus **niet als root**, maar
als gebruiker in de root-groep; de reverse shell verbond terug en de neppe
testdata werd geëxfiltreerd.

## Hoe de exploit werkt, de oorzaak en de oplossing

Langflow compileert elke functiedefinitie apart en **evalueert de
default-argumenten**. De payload zit dus volledig in één default-argument en
gebruikt enkel builtins (`exec`, `__import__`), en gooit een exception met de
uitvoer erin — die komt terug in `function.errors`:

```python
def _lab(a=exec("import os;raise Exception('MK'+os.popen('id').read()+'MK')")):
    pass
```

Zodra Langflow deze functie "valideert", draait mijn commando. De uitvoer wordt
tussen een willekeurige `MARKER` teruggelezen uit het HTTP-antwoord.

**Oorzaak:** niet-vertrouwde invoer wordt uitgevoerd in plaats van enkel
geanalyseerd — code-injectie (CWE-94). Zelfs het louter definiëren van de code is
al genoeg door evaluatie van default-arguments. Dat AUTO_LOGIN een gratis token
geeft (geen auth nodig) maakt de impact maximaal; de code draait als gebruiker
`uid=1000` in de root-groep.

**Oplossing:** code niet uitvoeren om ze te valideren — enkel de AST **statisch**
ontleden (`ast.parse` zonder evaluatie), of gebruikerscode alleen in een strikte
sandbox draaien (geen netwerk, niet-root, seccomp). Authenticatie afdwingen, root
laten vallen, en upgraden naar de gepatchte Langflow. Een WAF-regel is een
tijdelijke mitigatie, geen fix.

## Architectuur

Zie `architecture.svg`. Een **aanvaller-VM** (exploittool + listener) en een
**victim-VM** (Docker) staan op een gedeeld host-only netwerk, zonder internet.
Op de victim draait **Langflow** op een intern Docker-netwerk; de host publiceert
slechts twee poorten: **direct** (`:7860`, zonder WAF) en **via BunkerWeb**
(`:8080`). **BunkerWeb** staat als aparte container vóór Langflow en proxyt het
verkeer. De geseede neppe testdata is het doelwit van de exfiltratie. Zo kan ik
exact hetzelfde verzoek mét en zónder WAF vergelijken.

## Bevindingen over BunkerWeb

Ik testte dezelfde exploit langs drie paden:

- **Direct (zonder WAF):** werkt — RCE slaagt.
- **BunkerWeb, standaardregels (OWASP CRS):** **geblokkeerd (HTTP 403)**. De
  CRS-anomaliescore liep op tot 8 (drempel 5) → regel `id 949110`. Een onschuldig
  `validate/code`-verzoek kwam wél door (HTTP 200), dus de blokkering is op basis
  van de inhoud, niet van de route. De snelle, meervoudige exploit liep bovendien
  tegen rate-limiting aan (HTTP 429).
- **BunkerWeb, eigen regel:** een ModSecurity-regel die de route
  `/api/v1/validate/code` weigert (HTTP 403) — een "virtual patch". Keyword-
  regels (`subprocess`, `__import__`) zijn te omzeilen door strings runtime op te
  bouwen, dus ik blokkeer de route zelf. Bevestigd: exploit geblokkeerd (regel
  `id 100770` in de logs), terwijl gewoon UI-verkeer nog werkt (HTTP 200).

**Conclusie:** de standaardregels van BunkerWeb volstaan al om deze exploit te
stoppen; een gerichte eigen regel blokkeert de aanval nog explicieter zonder
legitiem verkeer te breken. Een WAF beperkt het risico maar vervangt de
eigenlijke patch niet.

---

*AI-verantwoording: zie `ai-justification.md` (telt niet mee voor de 800 woorden).*
