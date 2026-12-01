# Voortgang lab 5 — overdrachtslog

**Waarom dit bestand naast `tasks.md`?**
- `tasks.md` zegt **wat** af is: een vinkje per taak.
- Dit bestand zegt **hoe en waarom**: wat iemand precies deed, waar het staat, welke keuzes er gemaakt werden,
  wat misliep, en wat de volgende moet weten. Dat staat niet in een vinkje.

`/klaar` schrijft hier na elke taak een korte notitie, en `/orientatie` leest ze om je bij te praten.
Wie welk blok heeft, staat in `docs/planning.md`.

## Startafspraken (één keer, met de hele groep)

- [ ] Lees samen `CLAUDE.md` en `docs/planning.md` en spreek de workflow af
- [ ] Maak de private GitHub-repo aan en geef iedereen toegang (iedereen werkt op `main`)
- [ ] Iedereen heeft een git-naam ingesteld (`git config user.name`) en houdt die altijd dezelfde, want de commando's herkennen je daaraan (zie `HANDLEIDING.md`)
- [ ] Iedereen kiest een eerste blok met `/claim`
- [ ] Vul de data (demo, generale repetitie) in `docs/planning.md` in

## Logboek

Nieuwste notitie bovenaan. Sjabloon:

```
### JJJJ-MM-DD — <blok> X.Y: <korte titel> — <naam>
- **Wat gedaan:** wat is er gebouwd, getest of beslist
- **Waar staat het:** bestanden, commando's, VM/container (links)
- **Beslissingen:** wat we kozen en waarom
- **Valkuilen:** wat misliep en hoe we het oplosten
- **Voor de volgende:** wat je collega moet weten of eerst moet doen
```

### 2026-12-01 — lab-vms 1.2: doel-VM met Docker — Yorben
- **Wat gedaan:** Ubuntu Server (26.04, hostname `ubuntu`) als doel-VM. Docker Engine 29.10.1 en het Compose-plugin (v5.8.1) geïnstalleerd. `docker run hello-world` werkt, en `docker compose version` werkt.
- **Waar staat het:** VM `ubuntu` op de laptop van Yorben. Het Docker-installatiepad staat in de officiële Docker-docs voor Ubuntu.
- **Beslissingen:** een aparte VM naast Kali, zodat aanval en doelwit gescheiden blijven. Docker in de doel-VM, zodat een containerreset snel en schoon kan.
- **Valkuilen:** (1) apt bleef falen op de installer-cd (`file:/cdrom`). Opgelost door `/etc/apt/sources.list.d/cdrom.sources` te verplaatsen. (2) Na de Docker-installatie was de service niet gestart. Opgelost met `sudo systemctl start docker`.
- **Voor de volgende:** `hello-world` bewijst alleen dat Docker werkt, niet dat een opstelling goed is ingesteld. Taak 2.1 zet het interne netwerk op tussen Kali en de doel-VM. Zet de NAT-adapter na de pull uit. De `hello-world`-image staat nu lokaal.

### 2026-12-01 — lab-vms 1.1: aanvaller-VM — Yorben
- **Wat gedaan:** Kali-VM aangemaakt. Gecontroleerd in de VM: `nmap` 7.99, `curl` 8.20.0 en Python 3.13.12 werken.
- **Waar staat het:** VM `kali` op de laptop van Yorben. Netwerk nog niet ingesteld (dat is taak 2.1); de VM-naam komt in `docs/opstelling.md` bij taak 3.1.
- **Beslissingen:** Kali als aanvaller-VM, omdat de recon-tools er al op staan (zie [design.md](../openspec/changes/lab-vms/design.md)).
- **Valkuilen:** geen.
- **Voor de volgende:** taak 2.1 zet het netwerk op, en de NAT-adapter moet dan uit. Voor de pulls van taak 1.2 (Docker in de doel-VM) heb je de NAT-adapter wel nodig. Zet hem daarvoor tijdelijk aan en daarna weer uit.

### 2026-12-01 — Projectopzet — Jalil
- **Wat gedaan:** CVE-2026-18963 gekozen en getoetst aan de opdracht (kritiek, publieke PoC's, kwetsbare versie vrij beschikbaar, webkwetsbaarheid). De planning opgedeeld in 7 OpenSpec-blokken met afhankelijkheden. `CLAUDE.md`, de commando's `/orientatie`, `/claim`, `/volgende` en `/klaar` en het verslagsjabloon aangemaakt.
- **Waar staat het:** [planning.md](planning.md), [architectuur.md](architectuur.md), [openspec/changes/](../openspec/changes/), [CLAUDE.md](../CLAUDE.md), [verslag-template.md](verslag-template.md)
- **Beslissingen:** Docker-opstelling met Keycloak + PostgreSQL + Mailpit achter BunkerWeb; een gepatchte Keycloak om de fix te tonen; elk blok is een eigen change die gearchiveerd wordt zodra het af is; iedereen kiest zelf zijn blok.
- **Valkuilen:** de exacte kwetsbare/gepatchte versie is nog niet officieel bevestigd (`keycloak-doelwit` 1.1). Hoe we Execution aantonen is nog open (`exploit-onderzoek` 3.1).
- **Voor de volgende:** doe eerst de startafspraken hierboven. Daarna kunnen A, B, C en het skelet van G meteen parallel starten.
