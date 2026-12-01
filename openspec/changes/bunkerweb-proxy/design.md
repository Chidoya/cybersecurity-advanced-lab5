# Design

## Context

BunkerWeb mag hergebruikt worden uit eerdere opdrachten. De opdracht raadt aan om BunkerWeb als container
naast de kwetsbare applicatie te zetten, en niet op de labomachine van de aanvaller.

## Goals / Non-Goals

**Goals:**
- Alle verkeer naar Keycloak loopt via BunkerWeb; er is geen omweg
- Normaal Keycloak-gebruik werkt zonder blokkades
- Geblokkeerde requests zijn terug te vinden in de logs

**Non-Goals:**
- Testen of BunkerWeb de exploit tegenhoudt (blok `waf-test`)
- TLS met echte certificaten

## Decisions

- **Alleen BunkerWeb publiceert een poort**; Keycloak hangt alleen aan het interne Docker-netwerk.
- **Standaardconfiguratie als vertrekpunt**: alleen aanpassen wat nodig is voor legitiem Keycloak-gebruik,
  zodat de latere WAF-test eerlijk de standaardregels test. Elke afwijking documenteren.

## Risks / Trade-offs

- Keycloak-redirects en headers (hostname, `X-Forwarded-*`) kunnen misgaan achter een proxy → hostname-instellingen van Keycloak nakijken.
- Te strenge standaardregels blokkeren legitieme Keycloak-requests → oplossen met een gerichte uitzondering, niet door de WAF uit te zetten.
