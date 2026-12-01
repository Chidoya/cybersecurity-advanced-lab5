# Tasks

Blok B — afhankelijkheden: geen om te starten (bouw op eender welke laptop met Docker). Taak 4.1 heeft blok `lab-vms` nodig. Zie `docs/planning.md`.

## 1. Versies en images

- [ ] 1.1 Bevestig in de officiële Keycloak-advisory/release notes de laatste kwetsbare en de eerste gepatchte versie; klaar als beide versies met bronlink in `docs/opstelling.md` staan
- [ ] 1.2 Pull de images van de kwetsbare en gepatchte Keycloak, PostgreSQL en Mailpit, en bewaar ze met `docker save`; klaar als de `.tar`-bestanden lokaal staan (niet in git)

## 2. Compose-opstelling

- [ ] 2.1 Schrijf een `docker-compose.yml` met Keycloak (versie via variabele), PostgreSQL en Mailpit; klaar als `docker compose up -d` alle containers gezond start
- [ ] 2.2 Maak een demo-realm met fictieve gebruikers (o.a. een gewone gebruiker en een realm-admin), zet "Forgot password" aan, configureer SMTP naar Mailpit en exporteer de realm naar een bestand dat bij het opstarten geïmporteerd wordt; klaar als de realm na een `down -v` + `up` identiek terugkomt
- [ ] 2.3 Test een legitieme wachtwoordreset; klaar als de resetmail in de Mailpit-webinterface verschijnt

## 3. Gepatchte versie en reset

- [ ] 3.1 Zorg dat de gepatchte versie met dezelfde realm-export start; klaar als je met één commando of variabele tussen beide versies wisselt
- [ ] 3.2 Schrijf een resetscript of -commando en meet de tijd; klaar als een volledige reset minder dan 5 minuten duurt

## 4. In de doel-VM en documentatie

- [ ] 4.1 Deploy de opstelling in de doel-VM (vereist blok `lab-vms`); klaar als Keycloak en Mailpit vanaf de aanvaller-VM bereikbaar zijn
- [ ] 4.2 Documenteer de opstart-, wissel- en resetstappen in `docs/opstelling.md`; klaar als een ander groepslid de opstelling kan starten met alleen dat document
