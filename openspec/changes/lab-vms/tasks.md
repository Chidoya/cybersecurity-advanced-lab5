# Tasks

Blok A — afhankelijkheden: geen. Zie `docs/planning.md`.

## 1. Virtuele machines

- [x] 1.1 Maak (of hergebruik) een aanvaller-VM (Linux, bv. Kali); klaar als de VM opstart en `nmap`, `curl` en Python werken
- [x] 1.2 Maak een doel-VM (Linux) met Docker en Docker Compose, met ± 4 GB RAM; klaar als `docker compose version` en `docker run hello-world` werken

## 2. Netwerk en isolatie

- [x] 2.1 Zet een intern/host-only netwerk op tussen beide VM's; klaar als de aanvaller-VM de doel-VM kan pingen
- [x] 2.2 Controleer de isolatie en documenteer de netwerkinstellingen in `docs/opstelling.md`; klaar als de doel-VM niet bereikbaar is vanaf de host-LAN en de instelling die dat garandeert beschreven staat

## 3. Herstelpunt

- [ ] 3.1 Neem van beide VM's een snapshot in schone toestand; klaar als je ernaar kan terugkeren en de naam van de snapshot in `docs/opstelling.md` staat
