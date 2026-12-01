# Spec Delta

## Purpose

De stukken die de groep oplevert voor de beoordeling: architectuurtekening, verslag, AI-verantwoording en presentatie met live demo.

## ADDED Requirements

### Requirement: Architectuurtekening
De groep SHALL een architectuurtekening opleveren die alle componenten van de opstelling toont en aangeeft welke component met welke praat.

#### Scenario: Tekening volledig
- **WHEN** iemand de tekening naast de draaiende opstelling legt
- **THEN** staat elke component erop, met elke verbinding inclusief protocol en poort

### Requirement: Verslag binnen de woordlimiet
Het verslag SHALL de gekozen CVE, het stappenplan van de aanval, de oorzaak en de oplossing, de BunkerWeb-bevindingen en een verwijzing naar de exploit met de eigen aanpassingen bevatten, in max. 800 woorden.

#### Scenario: Woordlimiet
- **WHEN** de woorden geteld worden zonder screenshots, architectuurtekening en AI-verantwoording
- **THEN** is het totaal 800 of minder

#### Scenario: Alle verplichte onderdelen
- **WHEN** het verslag wordt nagelezen tegen de opdracht
- **THEN** zijn CVE, stappenplan, oorzaak, oplossing, architectuurtekening, BunkerWeb-bevindingen, exploitverwijzing en AI-verantwoording allemaal aanwezig

### Requirement: Verslag in eigen woorden
Gebruikt de groep een AI-draft als inspiratie, dan MUST de groep de tekst herschrijven, elk feit controleren en het gebruik vermelden in de AI-verantwoording.

#### Scenario: Groepslid verdedigt een passage
- **WHEN** de docent een groepslid vraagt een passage uit het verslag toe te lichten
- **THEN** kan dat groepslid die passage in eigen woorden uitleggen

### Requirement: AI-verantwoording
De groep SHALL een AI-verantwoording opleveren die per gebruik vermeldt welke tool, waarvoor, en wat de groep zelf met het resultaat deed.

#### Scenario: Verantwoording gebaseerd op logboek
- **WHEN** de AI-verantwoording wordt opgesteld
- **THEN** is ze gebaseerd op het AI-logboek dat tijdens het project werd bijgehouden

### Requirement: Presentatie met live demo
De groep SHALL een presentatie geven die de opstelling, de oorzaak en fix van de kwetsbaarheid, de live demo over alle verplichte tactieken en de BunkerWeb-resultaten behandelt.

#### Scenario: Elk groepslid kan uitleggen
- **WHEN** de docent een groepslid een vraag stelt over eender welk onderdeel
- **THEN** kan dat groepslid het onderdeel uitleggen, ook delen die met AI gemaakt werden

### Requirement: Betrouwbare live demo
De volledige demo SHALL in een generale repetitie twee keer na elkaar slagen vanuit een versgereset labo, en er MUST een opname van een geslaagde run als back-up zijn.

#### Scenario: Generale repetitie
- **WHEN** de groep de volledige demo twee keer na elkaar uitvoert, met een reset ertussen
- **THEN** slagen alle fases beide keren
