# Design

## Context

De groep werkt op eigen laptops met gesandboxte VM's. De volledige architectuur staat in `docs/architectuur.md`.

## Goals / Non-Goals

**Goals:**
- Twee VM's die elkaar zien, maar van buiten het labo onbereikbaar zijn
- Snel terug te zetten naar een schone toestand

**Non-Goals:**
- Hardening van de VM's zelf
- Een gedeelde VM-infrastructuur tussen laptops (elke demo-laptop heeft zijn eigen kopie)

## Decisions

- **Host-only of intern netwerk** in de hypervisor, zodat de aanval nooit het schoolnetwerk raakt.
  Voor updates/pulls tijdelijk een NAT-adapter, die tijdens de aanval uit staat.
- **Kali als aanvaller-VM**: de meeste tools staan er al op.
- **Docker in de doel-VM** in plaats van een VM per component: lichter en makkelijk te resetten.

## Risks / Trade-offs

- Een vergeten NAT-adapter maakt het labo niet meer afgesloten → controle in taak 1.4.
- Weinig RAM op sommige laptops → Keycloak + BunkerWeb + PostgreSQL vragen samen ± 3 à 4 GB voor de doel-VM.
