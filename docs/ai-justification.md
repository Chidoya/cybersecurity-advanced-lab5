# AI-verantwoording

AI (Claude) is gebruikt als hulpmiddel bij deze opdracht. Hieronder staat
waarvoor, en wat ik zelf gecontroleerd en begrepen heb. Ik kan alles wat AI
schreef volledig uitleggen.

## Waar AI is gebruikt

- **Labopzet (`victim/`)**: hulp bij de `docker-compose.yml`, de `.env`-structuur
  (variabele bind-adressen), het seeden van *neppe* testdata en de BunkerWeb-
  reverse-proxyconfiguratie.
- **Exploittool (`attacker/exploit.py`)**: hulp bij het uitbreiden van de publieke
  PoC (`affix/CVE-2026-0770-PoC`) met recon-, auth-, reverse-shell- en
  exfiltratiemodi, de lab-only guard, en output-capture. De kern-exploitgedachte
  komt uit de publieke PoC (zie `attacker/UPSTREAM.md`).
- **WAF-regel (`victim/bunkerweb/cve-2026-0770.conf`)**: hulp bij het schrijven
  van de ModSecurity-regel die de kwetsbare route blokkeert.
- **Smoke test (`scripts/smoke-test.sh`)** en de **documentatie** (deze README,
  het verslag, de architectuurtekening, het demo-script, de team-uitleg).

## Wat ik zelf heb gedaan / gecontroleerd

- De keuze van de CVE en de controle dat ze aan de voorwaarden voldoet
  (kritiek, publieke exploit, vrij te downloaden container, geen Windows-licentie).
- Het **empirisch testen** in het lab: of versie 1.7.3 effectief kwetsbaar is, en
  of uitvoering zonder authenticatie werkt (de openstaande vragen uit het onderzoek).
- Het nalezen en begrijpen van elke payload en elke BunkerWeb-bevinding, zodat ik
  ze tijdens de presentatie kan verklaren.
- Alle aanvallen bleven beperkt tot mijn eigen geïsoleerde opstelling, met enkel
  neppe testdata.

## Verantwoord gebruik

AI-output is nagelezen op fouten en veiligheids-implicaties. Niets is
klakkeloos overgenomen; de exploit bevat een lab-only beveiliging en de testdata
is expliciet nep. De originele PoC wordt correct geattribueerd.
