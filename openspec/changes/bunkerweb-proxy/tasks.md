# Tasks

Blok D — afhankelijkheden: `keycloak-doelwit` taak 2.1 (werkende compose-opstelling). Zie `docs/planning.md`.

## 1. BunkerWeb toevoegen

- [ ] 1.1 Voeg BunkerWeb toe aan de compose-opstelling als reverse proxy vóór Keycloak, en publiceer alleen de poort van BunkerWeb; klaar als Keycloak via BunkerWeb bereikbaar is en rechtstreeks niet
- [ ] 1.2 Test legitiem gebruik door BunkerWeb (login, admin-console, normale reset met mail in Mailpit); klaar als alles werkt zonder blokkades, of de false positives genoteerd en opgelost zijn met een gerichte uitzondering

## 2. Logging en documentatie

- [ ] 2.1 Zoek uit hoe je in BunkerWeb logs en geblokkeerde requests bekijkt; klaar als je een bewust fout request (bv. een eenvoudige XSS-string) als geblokkeerd terugvindt in de logs
- [ ] 2.2 Documenteer de BunkerWeb-configuratie, elke afwijking van de standaard en hoe je de logs bekijkt in `docs/opstelling.md`; klaar als een ander groepslid de logs kan openen met alleen dat document
