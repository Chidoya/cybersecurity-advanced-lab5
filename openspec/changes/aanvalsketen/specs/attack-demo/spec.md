# Spec Delta

## Purpose

De aanvalsketen zoals ze in de les getoond wordt: van verkenning tot exfiltratie van testdata, over de vijf verplichte MITRE ATT&CK-tactieken.

## ADDED Requirements

### Requirement: Reconnaissance
De demo SHALL tonen hoe de aanvaller het doel vindt en vaststelt dat het een kwetsbare Keycloak-versie draait.

#### Scenario: Kwetsbare dienst geïdentificeerd
- **WHEN** de aanvaller het labonetwerk verkent
- **THEN** toont de demo de gevonden webdienst, het product Keycloak en een aanwijzing voor de kwetsbare versie

### Requirement: Resource Development
De demo SHALL tonen hoe de aanvaller de aanval voorbereidt: de publieke exploit, de eigen aanpassingen en de eigen infrastructuur.

#### Scenario: Aangepaste exploit klaar
- **WHEN** de groep de voorbereiding toont
- **THEN** zijn de bron van de exploit en de eigen aanpassingen zichtbaar en uitlegbaar

### Requirement: Initial Access
De demo SHALL tonen dat een aanvaller zonder account de controle over een testaccount overneemt, zonder toegang tot de mailbox van het slachtoffer.

#### Scenario: Account overgenomen
- **WHEN** de aanvaller de aangepaste exploit uitvoert tegen het doelaccount
- **THEN** kan de aanvaller inloggen met een zelfgekozen wachtwoord, en heeft het slachtoffer de resetmail niet gebruikt

### Requirement: Execution
De demo SHALL een stap bevatten die past onder de MITRE ATT&CK-tactiek Execution, zoals beslist in de kwetsbaarheidsanalyse.

#### Scenario: Execution aangetoond
- **WHEN** de groep de Execution-fase toont
- **THEN** is zichtbaar welke door de aanvaller gekozen actie of code uitgevoerd wordt, en kan de groep de koppeling met MITRE ATT&CK uitleggen

### Requirement: Exfiltration
De demo SHALL tonen hoe de aanvaller gegevens uit het doel naar de aanvaller-VM haalt. Daarbij MUST het uitsluitend om testdata gaan.

#### Scenario: Testdata buitgemaakt
- **WHEN** de aanvaller de Exfiltration-fase uitvoert
- **THEN** staan fictieve gebruikersgegevens uit Keycloak op de aanvaller-VM

### Requirement: Vergelijking met de fix
De demo SHALL tonen dat dezelfde aanval faalt op de gepatchte Keycloak-versie.

#### Scenario: Fix houdt de aanval tegen
- **WHEN** de aanval wordt herhaald tegen de gepatchte versie
- **THEN** faalt de overname van het account
