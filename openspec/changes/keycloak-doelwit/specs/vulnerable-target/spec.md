# Spec Delta

## Purpose

Het doelwit van de demo: een Keycloak-installatie in een kwetsbare versie voor CVE-2026-18963, met database, test-mailserver, testdata en een gepatchte versie ter vergelijking.

## ADDED Requirements

### Requirement: Kwetsbare Keycloak-versie
Het doel SHALL een Keycloak-versie draaien die volgens de officiële advisory kwetsbaar is voor CVE-2026-18963.

#### Scenario: Versie gecontroleerd
- **WHEN** de groep de draaiende Keycloak-versie opvraagt
- **THEN** valt die versie binnen het kwetsbare bereik uit de officiële advisory

### Requirement: Gepatchte vergelijkingsversie
Het labo SHALL ook een Keycloak-versie kunnen draaien die de fix voor CVE-2026-18963 bevat, met dezelfde configuratie en testdata.

#### Scenario: Wisselen van versie
- **WHEN** de groep overschakelt naar de gepatchte versie
- **THEN** start Keycloak in de gepatchte versie met dezelfde realm en gebruikers

### Requirement: Werkende wachtwoordherstel-flow
De realm van de demo SHALL "Forgot password" ingeschakeld hebben, en Keycloak SHALL mails kunnen versturen naar de test-mailserver.

#### Scenario: Legitieme reset
- **WHEN** een testgebruiker op normale wijze een wachtwoordreset aanvraagt
- **THEN** verschijnt de resetmail in de test-mailserver

### Requirement: Alleen testdata
Het doel MUST alleen fictieve gebruikers en gegevens bevatten, waaronder minstens een gewone gebruiker en een realm-admin als doelwit.

#### Scenario: Testdata geladen
- **WHEN** de opstelling vers gestart wordt
- **THEN** bestaan de fictieve gebruikers uit de realm-export, en geen enkele echte persoon

### Requirement: Reproduceerbare begintoestand
De opstelling MUST in minder dan 5 minuten terug te zetten zijn naar de begintoestand van de demo.

#### Scenario: Reset na een testrun
- **WHEN** de groep de opstelling reset na een aanval
- **THEN** zijn alle accounts, wachtwoorden en testdata terug zoals in de begintoestand
