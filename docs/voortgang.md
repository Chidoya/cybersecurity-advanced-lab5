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

### 2026-12-05 — exploit-onderzoek 2.2: PoC stap voor stap beschreven — Yorben
- **Wat gedaan:** [exploit.md](docs/exploit.md) aangevuld met zes stappen: per stap de request (methode, URL-sjabloon, body), wat er in het antwoord zit, en waarom die stap nodig is. De keten is uitgelegd zonder document: sessie, reset-route, sticky note, geparkeerde e-mailstap, opnieuw openen, lege POST zonder tokencontrole.
- **Waar staat het:** [exploit.md](docs/exploit.md), onder "Stap 1" tot en met "Stap 6".
- **Beslissingen:** de requests staan als URL-sjabloon, en niet als code, zodat ze leesbaar zijn voor het verslag.
- **Valkuilen:** Claude verwees eerst naar functies uit het andere script (prot0tw), niet uit Snizi. Die zijn gecorrigeerd. Bij het eerste opschrijven stond de volgorde van het parkeren omgedraaid; ook dat is hersteld.
- **Voor de volgende:** het klaar-criterium zegt "elk groepslid". Een ander groepslid moet de keten nog uitleggen. Vóór de lab draait: de poorten van de Snizi-compose naar `127.0.0.1` zetten (zie risico 1 in exploit.md). Blok E (`aanvalsketen`) begint pas als blok B t/m 4.1 klaar is.

### 2026-12-04 — exploit-onderzoek 2.1: PoC gekozen (Snizi) — Yorben
- **Wat gedaan:** Claude heeft twee publieke PoC's gelezen en vergeleken (alleen lezen, niet gedraaid). Yorben heeft Snizi gekozen. Gekozen: Snizi ([github.com/Snizi/CVE-2026-18963-Exploit](https://github.com/Snizi/CVE-2026-18963-Exploit)). Afgewezen als basis: prot0tw, omdat de herkomst "reconstructed" is en er geen licentie is.
- **Waar staat het:** [exploit.md](docs/exploit.md), met de keuze, de bron, de reden en de risico's.
- **Beslissingen:** Snizi, vanwege de duidelijke root-cause, de modes en de MIT-licentie.
- **Valkuilen:** de lab-compose van Snizi publiceert de poorten op alle interfaces. Dat moet naar `127.0.0.1` of het host-only netwerk voordat we het draaien. De PoC is niet uitgevoerd.
- **Voor de volgende:** taak 2.2 (stap voor stap beschrijven en vaststellen wat we moeten aanpassen). Die doet de student zelf. De code staat tijdelijk in de scratchpad, niet in de repo.

### 2026-12-04 — exploit-onderzoek 1.1: oorzaak en fix uitgelegd — Yorben
- **Wat gedaan:** `docs/kwetsbaarheid.md` geschreven en de oorzaak en de fix in eigen woorden uitgelegd. De uitleg bevat twee ontbrekende controles: de vlag van de selector is niet gekoppeld aan de stap die hem zette, en het action-token van de e-mailstap wordt niet aan de gebruiker gekoppeld. De fix voegt per stap één controle toe.
- **Waar staat het:** [kwetsbaarheid.md](docs/kwetsbaarheid.md).
- **Beslissingen:** de tekst is in eigen woorden herschreven. Zinnen uit een AI-draft over een agent-omgeving zijn verwijderd.
- **Valkuilen:** de eerste versie van het document bevatte zinnen die over een AI-agent gingen, niet over de student, en verwees naar bronnen die niet nagekeken waren. Dat is hersteld.
- **Voor de volgende:** de bronnen in `docs/kwetsbaarheid.md` moeten nog zelf geopend en nagelezen worden, vooral de Keycloak-commit, de Red Hat-advisory en de GHSA-versies. Het klaar-criterium zegt "elk groepslid": de andere leden moeten de uitleg ook kunnen geven. Volgende taak is 2.1 (code-review van twee PoC's).

### 2026-12-02 — lab-vms 3.1: snapshot schone toestand — Yorben
- **Wat gedaan:** snapshot `schoon-na-installatie` op Kali en de doel-VM, met de VM's uitgeschakeld. Na het terugzetten en opnieuw opstarten staan de adressen nog goed: Kali `192.168.150.3/24` op `eth0`, doel-VM `192.168.150.20/24` op `ens33`.
- **Waar staat het:** VMware, en de naam in [opstelling.md](docs/opstelling.md) onder "Herstelpunt".
- **Beslissingen:** de snapshot genomen met de VM's uit en zonder NAT-adapter, en na de netwerkinstelling maar vóór elke aanval.
- **Valkuilen:** de VM's staan op **VMnet6**, niet op VMnet11 zoals in de notities van 2.1 en 2.2 staat. In de VMware-instelling van die VM's is VMnet6 het host-only netwerk. VMnet6 heeft op de host geen 192.168.150-adres, en dat verklaart de time-out van de host-ping.
- **Voor de volgende:** blok A is klaar. Blok E (`aanvalsketen`) wacht nog op B t/m 4.1 en C. Blok D wacht op B taak 2.1.

### 2026-12-01 — lab-vms 2.2: isolatie gedocumenteerd — Yorben
- **Wat gedaan:** `docs/opstelling.md` aangemaakt met de adressen, de instellingen en de isolatiecontroles. Gecontroleerd: `ping 8.8.8.8` faalt op Kali en op de doel-VM, geen default route op beide, geen forwarding op de host.
- **Waar staat het:** [opstelling.md](docs/opstelling.md). Instellingen in VMware Virtual Network Editor (VMnet11) en in de VM's zelf.
- **Beslissingen:** vaste adressen buiten DHCP en zonder gateway. Het labonetwerk heeft geen route naar buiten.
- **Valkuilen:** (1) Kali kreeg via nmcli per ongeluk een gateway (`192.168.150.1`), waardoor er een default route was. Opgelost met `ipv4.gateway ""`. (2) Ping van de host naar de doel-VM time-out. Dat komt waarschijnlijk doordat de host zelf geen adres op VMnet11 heeft. Het is dus **geen** bewijs van isolatie.
- **Niet getest:** een directe LAN-test vanaf een tweede apparaat. De isolatie is onderbouwd via de instellingen en de redenering in [opstelling.md](docs/opstelling.md).
- **Voor de volgende:** taak 3.1 (snapshot van beide VM's in schone toestand, naam in `docs/opstelling.md`).

### 2026-12-01 — lab-vms 2.1: netwerk tussen Kali en doel-VM — Yorben
- **Wat gedaan:** VMware host-only netwerk op `192.168.150.0/24`, zonder DHCP en zonder NAT. Kali op `192.168.150.3` (handmatig), doel-VM op `192.168.150.20` (handmatig via netplan). `ping -c 3 192.168.150.20` vanuit Kali werkt, 0% verlies.
- **Waar staat het:** VMnet11 in de Virtual Network Editor van VMware. Netplan-bestand `/etc/netplan/99-lab.yaml` in de doel-VM. Kali via NetworkManager.
- **Beslissingen:** vaste adressen buiten de DHCP-pool, zonder gateway en DNS op dit netwerk. Zo heeft het labonetwerk geen route naar buiten.
- **Valkuilen:** het subnet op de host stond eerst op `192.168.50.0/24`. Dat is gewijzigd, zodat het overeenkomt met de adressen in de VM's.
- **Voor de volgende:** taak 2.2 controleert de isolatie. Daarin hoort een test dat internet onbereikbaar is (bijv. `ping -c 2 8.8.8.8` moet falen, en `ip route` mag geen default route tonen). Die is nog niet aangetoond. Ook de host-LAN-test hoort in 2.2. Noteer de adressen in `docs/opstelling.md`.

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
