# lab-environment Specification

## Purpose

Een afgesloten labo-omgeving met een aanvaller-VM en een doel-VM, waarin de volledige demo veilig en reproduceerbaar kan draaien.

## Requirements


### Requirement: Afgesloten labonetwerk
De labo-omgeving SHALL alleen bestaan uit VM's op de eigen laptops, verbonden via een netwerk zonder route naar het internet of het schoolnetwerk tijdens de aanval.

#### Scenario: Doel niet bereikbaar van buiten het labo
- **WHEN** een toestel buiten het labonetwerk de doel-VM probeert te bereiken
- **THEN** is geen enkele dienst van de doel-VM bereikbaar

#### Scenario: Aanvaller bereikt het doel
- **WHEN** de aanvaller-VM de doel-VM aanspreekt via het labonetwerk
- **THEN** krijgt de aanvaller-VM antwoord van de doel-VM

### Requirement: Aanvaller-VM
De aanvaller-VM SHALL een Linux-systeem zijn met de tools voor recon, het uitvoeren van de aangepaste PoC en een listener, zonder Metasploit-modules voor de exploit zelf.

#### Scenario: Tools beschikbaar
- **WHEN** de groep de demo voorbereidt
- **THEN** draaien alle tools uit het stappenplan op de aanvaller-VM zonder internettoegang

### Requirement: Doel-VM
De doel-VM SHALL een Linux-systeem zijn met Docker en Docker Compose, waarop de doelcomponenten als containers kunnen draaien.

#### Scenario: Docker werkt
- **WHEN** de groep een testcontainer start in de doel-VM
- **THEN** start en stopt die container zonder fouten

### Requirement: Schone toestand herstelbaar
Beide VM's MUST naar een schone, gekende toestand teruggezet kunnen worden.

#### Scenario: Snapshot terugzetten
- **WHEN** de groep een VM terugzet naar de snapshot
- **THEN** is de VM in de schone toestand van na de installatie
