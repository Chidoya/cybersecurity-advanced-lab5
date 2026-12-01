# Proposal

## Why

De demo heeft een doelwit nodig: een Keycloak die kwetsbaar is voor CVE-2026-18963, met een werkende
wachtwoordherstel-flow, testdata, en een gepatchte versie om de fix te tonen.

## What Changes

- Een Docker Compose-opstelling met Keycloak (kwetsbaar), PostgreSQL en Mailpit
- Een demo-realm met fictieve gebruikers, "Forgot password" aan en SMTP naar Mailpit, als export die automatisch geïmporteerd wordt
- Een manier om te wisselen naar de gepatchte Keycloak-versie met dezelfde realm
- Een resetprocedure van minder dan 5 minuten

**Afhankelijkheden:** geen om te starten. De compose-opstelling kan je op eender welke laptop met Docker
bouwen en testen. Pas taak 4.1 (deployen in de doel-VM) heeft blok `lab-vms` nodig. Zie `docs/planning.md`.

## Capabilities

### New Capabilities
- `vulnerable-target`: de kwetsbare (en gepatchte) Keycloak met database, mailserver en testdata

### Modified Capabilities

## Impact

- Images: Keycloak (kwetsbare + gepatchte tag), PostgreSQL, Mailpit
- Blokken `bunkerweb-proxy` en `aanvalsketen` bouwen op deze opstelling verder
