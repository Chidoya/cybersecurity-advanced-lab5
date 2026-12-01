# Proposal

## Why

De opdracht vraagt dat we aantonen of BunkerWeb de exploit tegenhoudt: volstaan de standaardregels, of
hebben we een eigen regel nodig? En waarom wel of niet?

## What Changes

- De volledige aanval via BunkerWeb met de standaardregels, met bewijs
- Indien nodig: een eigen regel die de aanval blokkeert zonder legitiem gebruik te breken
- Een onderbouwde conclusie over WAF tegenover patch

**Afhankelijkheden:** blokken `bunkerweb-proxy` (afgewerkt) en `aanvalsketen` (t.e.m. taak 2.2). Zie `docs/planning.md`.

## Capabilities

### New Capabilities

### Modified Capabilities
- `waf-protection`: voegt de test met standaardregels, de eigen regel en de conclusie toe aan de BunkerWeb-capability uit blok `bunkerweb-proxy`

## Impact

- Mogelijk een eigen regel in de BunkerWeb-configuratie
- Nieuw document: `docs/bunkerweb.md` (resultaten en conclusie)
