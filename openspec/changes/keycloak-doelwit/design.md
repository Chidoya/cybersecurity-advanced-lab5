# Design

## Context

Volgens niet-officiële bronnen is Keycloak tot en met 26.7.1 kwetsbaar en zit de fix in 26.7.2; dat is nog te
bevestigen (taak 1.1). De oorzaak is volgens Red Hat "improper state validation" in de reset-credentials-flow.
De volledige architectuur staat in `docs/architectuur.md`.

## Goals / Non-Goals

**Goals:**
- Eén `docker compose up` geeft een volledig werkend doelwit met testdata
- Na een reset is de demotoestand altijd identiek
- Wisselen tussen kwetsbare en gepatchte versie zonder de rest te wijzigen

**Non-Goals:**
- Productiewaardige Keycloak-configuratie (TLS, clustering, hardening)
- BunkerWeb (dat is blok `bunkerweb-proxy`)

## Decisions

- **Image-tag als variabele** (bv. `KC_VERSION` in een `.env.example`): zo wissel je tussen kwetsbaar en gepatcht.
- **Realm-export in de repo** die Keycloak bij het opstarten importeert: testdata versiebeheerd en reproduceerbaar.
- **Mailpit** vangt alle uitgaande mail op en toont die in een webinterface; geen echte mail verlaat het labo.
- **Keycloak publiceert in dit blok tijdelijk een poort** om te testen. Blok `bunkerweb-proxy` haalt die weg.

## Risks / Trade-offs

- Oude image-tags kunnen verdwijnen → vroeg pullen en met `docker save` bewaren (taak 1.2).
- Testwachtwoorden in de realm-export staan in de repo → alleen fictieve, labo-only wachtwoorden gebruiken.
