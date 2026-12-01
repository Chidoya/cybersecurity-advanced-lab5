# Tasks

Blok F — afhankelijkheden: `bunkerweb-proxy` (af) en `aanvalsketen` (t.e.m. 2.2). Zie `docs/planning.md`.

## 1. Standaardregels

- [ ] 1.1 Voer de volledige aanval uit via BunkerWeb met de standaardregels **(zelf)**; klaar als het resultaat (geblokkeerd of doorgelaten) met logs en screenshots in `docs/bunkerweb.md` staat

## 2. Eigen regel (alleen als 1.1 de aanval doorlaat)

- [ ] 2.1 Schrijf een gerichte eigen regel die de aanval blokkeert; klaar als de aanval via BunkerWeb faalt en de blokkade in de logs staat (laat 1.1 de aanval al tegenhouden: noteer dat in `docs/bunkerweb.md` en vink deze taak af)
- [ ] 2.2 Test legitiem gebruik met de eigen regel actief (login, normale wachtwoordreset); klaar als alles nog werkt, of noteer en verhelp de false positives

## 3. Conclusie

- [ ] 3.1 Beschrijf in `docs/bunkerweb.md` waarom de WAF de aanval wel of niet herkende, en waarom een patch beter is dan een WAF-regel **(zelf)**; klaar als elk groepslid het kan uitleggen
