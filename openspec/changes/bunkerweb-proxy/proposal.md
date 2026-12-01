# Proposal

## Why

De opdracht vraagt BunkerWeb vóór de kwetsbare applicatie. Dit blok zet BunkerWeb op als reverse proxy,
zodat al het verkeer naar Keycloak door de WAF moet. Of BunkerWeb de aanval tegenhoudt, test blok `waf-test`.

## What Changes

- BunkerWeb als container in de compose-opstelling, vóór Keycloak
- Keycloak zelf niet meer rechtstreeks bereikbaar
- Legitiem gebruik werkt door de WAF; false positives zijn opgelost
- Logs en geblokkeerde requests zijn te bekijken

**Afhankelijkheden:** blok `keycloak-doelwit` taak 2.1 (een werkende compose-opstelling). Zie `docs/planning.md`.

## Capabilities

### New Capabilities
- `waf-protection`: BunkerWeb vóór Keycloak en de test of die de aanval tegenhoudt

### Modified Capabilities

## Impact

- `docker-compose.yml` krijgt een BunkerWeb-service; Keycloak verliest zijn gepubliceerde poort
- Blok `waf-test` gebruikt deze opstelling
