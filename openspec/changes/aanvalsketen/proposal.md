# Proposal

## Why

Dit is de kern van de demo: het aanvalsplan uit blok `exploit-onderzoek` effectief uitvoeren in het labo,
over alle verplichte MITRE ATT&CK-tactieken, en tonen dat de fix de aanval tegenhoudt.

## What Changes

- De aanval eerst manueel, daarna met de aangepaste PoC
- Alle vijf verplichte tactieken uitgevoerd en vastgelegd (Reconnaissance tot Exfiltration)
- Exfiltratie van uitsluitend testdata
- Dezelfde aanval tegen de gepatchte versie

**Afhankelijkheden:** blokken `lab-vms` (afgewerkt), `keycloak-doelwit` (t.e.m. taak 4.1, in de doel-VM)
en `exploit-onderzoek` (afgewerkt). Zie `docs/planning.md`.

## Capabilities

### New Capabilities
- `attack-demo`: de aanvalsketen over de verplichte MITRE ATT&CK-tactieken, zoals ze in de les getoond wordt

### Modified Capabilities

## Impact

- De aangepaste PoC en scripts komen in `attack/` in de repo
- `docs/stappenplan.md` wordt de definitieve versie, met commando's en bewijs
- Blok `waf-test` herhaalt deze aanval via BunkerWeb
