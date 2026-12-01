# Spec Delta

## Purpose

BunkerWeb als web application firewall vóór Keycloak, om aan te tonen of de standaardregels of een eigen regel de aanval op CVE-2026-18963 tegenhouden.

## ADDED Requirements

### Requirement: Test met standaardregels
De groep SHALL de aanval uitvoeren met BunkerWeb op de standaardconfiguratie en het resultaat vastleggen.

#### Scenario: Resultaat met standaardregels
- **WHEN** de aanval via BunkerWeb met standaardregels wordt uitgevoerd
- **THEN** is vastgelegd, met logs of screenshots, of BunkerWeb de aanval blokkeerde of doorliet

### Requirement: Eigen regel indien nodig
Als de standaardregels de aanval niet tegenhouden, SHALL de groep een eigen regel schrijven die de aanval blokkeert zonder legitiem gebruik te breken.

#### Scenario: Aanval geblokkeerd door eigen regel
- **WHEN** de aanval via BunkerWeb met de eigen regel wordt uitgevoerd
- **THEN** blokkeert BunkerWeb de aanval en is dat zichtbaar in de BunkerWeb-logs

#### Scenario: Geen false positive door eigen regel
- **WHEN** een testgebruiker met de eigen regel actief op normale wijze een wachtwoordreset uitvoert
- **THEN** slaagt die legitieme reset nog steeds

### Requirement: Onderbouwde conclusie
De groep SHALL kunnen uitleggen waarom BunkerWeb de aanval wel of niet herkende, en wat de beperkingen van een WAF zijn tegenover een patch.

#### Scenario: Uitleg in de les
- **WHEN** de docent vraagt waarom de WAF de aanval wel of niet tegenhield
- **THEN** kan elk groepslid dat uitleggen aan de hand van de vastgelegde resultaten
