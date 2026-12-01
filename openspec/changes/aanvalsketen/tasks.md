# Tasks

Blok E — afhankelijkheden: `lab-vms` (af), `keycloak-doelwit` (t.e.m. 4.1), `exploit-onderzoek` (af). Zie `docs/planning.md`.

## 1. Verkennen en voorbereiden

- [ ] 1.1 Voer de Reconnaissance-stappen uit het stappenplan uit vanaf de aanvaller-VM **(zelf)**; klaar als de output (dienst, product, versie-aanwijzing) als bewijs in `docs/stappenplan.md` staat
- [ ] 1.2 Zet de aanvallersinfrastructuur klaar (aangepaste PoC in `attack/`, eventuele listener) als Resource Development; klaar als alles in de aanvaller-VM klaarstaat en in `docs/stappenplan.md` beschreven is

## 2. Account overnemen

- [ ] 2.1 Voer de aanval eerst stap voor stap manueel uit (bv. met de browser-devtools of een proxy) **(zelf)**; klaar als het testaccount overgenomen is en de requests in `docs/exploit.md` uitgelegd staan
- [ ] 2.2 Pas de gekozen PoC aan voor onze opstelling en voer ze uit **(zelf)**; klaar als de PoC het account overneemt en elke aanpassing met reden in `docs/exploit.md` staat

## 3. Execution en Exfiltration

- [ ] 3.1 Voer de Execution-stap uit zoals beslist in `exploit-onderzoek` taak 3.1; klaar als het bewijs met MITRE-ID in `docs/stappenplan.md` staat
- [ ] 3.2 Voer Exfiltration uit met alleen testdata; klaar als fictieve gebruikersgegevens op de aanvaller-VM staan en het bewijs in `docs/stappenplan.md` staat

## 4. Vergelijking met de fix

- [ ] 4.1 Reset de opstelling, wissel naar de gepatchte versie en voer dezelfde aanval uit; klaar als de overname faalt en dat met een screenshot of log in `docs/stappenplan.md` staat
- [ ] 4.2 Voer de volledige keten twee keer na elkaar uit vanuit een versgereset labo; klaar als alle fases beide keren slagen en `docs/stappenplan.md` de definitieve commando's bevat
