# Design

## Context

BunkerWeb staat vóór Keycloak (blok `bunkerweb-proxy`) en de aanval werkt zonder WAF (blok `aanvalsketen`).
CVE-2026-18963 is een logicafout: de requests bevatten waarschijnlijk geen klassieke aanvalspatronen.

## Goals / Non-Goals

**Goals:**
- Een eerlijke test van de standaardregels, met bewijs
- Als het nodig is: een gerichte eigen regel zonder false positives
- Een conclusie die elk groepslid kan verdedigen

**Non-Goals:**
- BunkerWeb volledig tunen of andere aanvallen testen

## Decisions

- **Eerst standaardregels, dan pas een eigen regel**: zo zien we wat BunkerWeb uit zichzelf herkent.
- **Een eigen regel zo gericht mogelijk**: hij mag de normale wachtwoordreset niet breken; dat testen we expliciet.

## Risks / Trade-offs

- Een te brede regel blokkeert ook legitieme resets → expliciet testen (taak 2.2).
- Een WAF-regel kan omzeild worden met een variant van de aanval → in de conclusie benoemen waarom patchen de echte oplossing is.
