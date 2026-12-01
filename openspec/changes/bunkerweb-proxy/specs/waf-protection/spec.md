# Spec Delta

## Purpose

BunkerWeb als web application firewall vóór Keycloak, om aan te tonen of de standaardregels of een eigen regel de aanval op CVE-2026-18963 tegenhouden.

## ADDED Requirements

### Requirement: BunkerWeb als reverse proxy
BunkerWeb SHALL als reverse proxy vóór Keycloak staan, en legitiem gebruik van Keycloak (inloggen, admin-console, normale wachtwoordreset) SHALL via BunkerWeb blijven werken.

#### Scenario: Normale login door de WAF
- **WHEN** een testgebruiker via BunkerWeb inlogt met het juiste wachtwoord
- **THEN** slaagt de login zonder dat BunkerWeb het verkeer blokkeert

#### Scenario: Normale reset door de WAF
- **WHEN** een testgebruiker via BunkerWeb een wachtwoordreset aanvraagt
- **THEN** verschijnt de resetmail in de test-mailserver

### Requirement: Alleen bereikbaar via de WAF
Keycloak MUST vanaf de aanvaller-VM alleen bereikbaar zijn via BunkerWeb.

#### Scenario: Rechtstreekse toegang geweigerd
- **WHEN** de aanvaller-VM de Keycloak-container rechtstreeks probeert te bereiken, zonder BunkerWeb
- **THEN** komt er geen verbinding tot stand

### Requirement: Zichtbare blokkades
Geblokkeerde requests SHALL terug te vinden zijn in de logs van BunkerWeb.

#### Scenario: Bewust fout request
- **WHEN** een request met een duidelijk aanvalspatroon (bv. een eenvoudige XSS-string) naar BunkerWeb gestuurd wordt
- **THEN** wordt het request geblokkeerd en staat het in de BunkerWeb-logs
