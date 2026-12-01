# Design

## Context

Het plan per tactiek, de gekozen PoC en de aanpak voor Execution komen uit blok `exploit-onderzoek`
(`docs/stappenplan.md`, `docs/exploit.md`). De opstelling komt uit `keycloak-doelwit`.

## Goals / Non-Goals

**Goals:**
- Een aanvalsketen die betrouwbaar slaagt op de kwetsbare versie en faalt op de gepatchte
- Bewijs per tactiek (commando-output, screenshots) voor het verslag

**Non-Goals:**
- Testen of BunkerWeb de aanval tegenhoudt (blok `waf-test`)
- Iets aanvallen buiten de eigen opstelling

## Decisions

- **Eerst manueel, dan de PoC**: zo begrijpen we elk request voor we het automatiseren. De aanpassingen aan de PoC
  noteren we in `docs/exploit.md`, want het verslag moet die vermelden.
- **Ontwikkelen zonder WAF-interferentie**: staat BunkerWeb al vóór Keycloak en blokkeert het tijdens het ontwikkelen,
  test dan tijdelijk tegen een opstelling zonder WAF (bv. een compose-profiel). Noteer dat; de echte WAF-test is blok `waf-test`.
- **De PoC draait alleen in de aanvaller-VM.**

## Risks / Trade-offs

- De PoC werkt niet meteen op onze versie of configuratie → dat zijn net de aanpassingen die we moeten documenteren.
- Een aanval wijzigt wachtwoorden → na elke run de opstelling resetten (`keycloak-doelwit` taak 3.2).
