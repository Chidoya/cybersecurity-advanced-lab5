# Opdracht 5 — End-to-end demo: CVE-2026-18963 (Keycloak)

**Vak:** Cyber Security Advanced — AP Hogeschool
**Groep:** …
**Groepsleden:** Jalil, Yorben, Pros
**Datum:** …

> **Woordlimiet: max. 800 woorden** voor de secties 1 t.e.m. 7.
> Niet meegeteld: screenshots, de architectuurtekening (sectie 2, de figuur zelf), bronnen en de AI-verantwoording (bijlage).
> Het richtaantal per sectie staat telkens bij de titel. Verwijder deze blokken met uitleg voor je indient.

---

## 1. Gekozen kwetsbaarheid en CVE *(± 80 woorden)*

> - CVE-nummer, product en kwetsbare/gepatchte versies
> - Type kwetsbaarheid (CWE-640) en CVSS-score met vector
> - Waarom we deze CVE kozen (kritiek, publieke exploit, vrij beschikbaar, webkwetsbaarheid)

## 2. Architectuur van de demo *(± 50 woorden + tekening)*

> - De architectuurtekening: alle componenten en welke component met welke praat (protocol, poort)
> - In een paar zinnen: aanvaller-VM, BunkerWeb, Keycloak, PostgreSQL, Mailpit en het afgesloten labonetwerk

*Figuur 1: Architectuur van de labo-opstelling*

## 3. Stappenplan van de aanval *(± 300 woorden)*

> Per verplichte MITRE ATT&CK-tactiek: wat de aanvaller doet, met welk hulpmiddel, en wat het resultaat is.
> Vermeld per stap de MITRE-techniek (ID). Screenshots tellen niet mee voor de woordlimiet.

### 3.1 Reconnaissance
### 3.2 Resource Development
### 3.3 Initial Access
### 3.4 Execution
### 3.5 Exfiltration

## 4. De exploit: bron en eigen aanpassingen *(± 100 woorden)*

> - Verwijzing naar de gebruikte publieke exploit (URL, auteur)
> - Wat we eraan aanpasten en waarom (verplicht volgens de beoordelingscriteria)

## 5. Oorzaak en oplossing *(± 120 woorden)*

> - **Oorzaak:** wat er precies fout gaat in de reset-credentials-flow
> - **Oplossing:** wat de patch verandert, plus de tijdelijke workaround (Forgot password uitschakelen)
> - Bewijs uit de demo: dezelfde aanval faalt op de gepatchte versie

## 6. Bevindingen BunkerWeb *(± 120 woorden)*

> - Hield BunkerWeb de aanval tegen met de standaardregels? Bewijs: log of screenshot
> - Indien nodig: onze eigen regel, wat ze doet en of legitiem gebruik nog werkt
> - Waarom de WAF de aanval wel of niet herkende, en waarom een WAF-regel geen vervanging is voor een patch

## 7. Conclusie *(± 30 woorden)*

> Eén à twee zinnen: wat de demo aantoont en wat de belangrijkste les is.

---

## Bronnen

> - Red Hat-advisory, CVE-record, officiële Keycloak-advisory/fix, gebruikte write-ups en PoC

## Bijlage A — AI-verantwoording

> Op basis van `docs/ai-logboek.md`: per gebruik de tool, waarvoor, en wat we zelf met het resultaat deden
> (gecontroleerd, aangepast, verworpen). Vermeld ook waar AI fout zat en hoe we dat corrigeerden.

| Tool | Waarvoor | Wat we zelf deden |
|---|---|---|
| | | |
