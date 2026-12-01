# Proposal

## Why

Alle andere blokken hebben een veilige plek nodig om te draaien: een aanvaller-VM en een doel-VM in een
afgesloten labonetwerk. Zonder isolatie mogen we de exploit niet uitvoeren.

## What Changes

- Een aanvaller-VM (Linux) met de tools voor recon en de aanval
- Een doel-VM (Linux) met Docker en Docker Compose
- Een intern netwerk tussen beide, zonder route naar buiten
- Snapshots om naar een schone toestand terug te keren

**Afhankelijkheden:** geen — dit blok kan meteen starten (golf 1, zie `docs/planning.md`).

## Capabilities

### New Capabilities
- `lab-environment`: de VM's en het afgesloten labonetwerk waarin alles draait

### Modified Capabilities

## Impact

- Hypervisor op elke laptop die de demo moet kunnen draaien
- Blok `keycloak-doelwit` deployt later in de doel-VM; blok `aanvalsketen` gebruikt de aanvaller-VM
