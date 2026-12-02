# Opstelling lab 5 (werkversie)

Netwerk en isolatie van de labo-VM's. Hoort bij blok `lab-vms`, taken 2.1 en 2.2.

## Adressen

| Machine | Rol | Adres | Interface | Gateway |
|---|---|---|---|---|
| Kali | aanvaller-VM | 192.168.150.3/24 (handmatig) | `eth0` | geen |
| Ubuntu Server 26.04 | doel-VM | 192.168.150.20/24 (handmatig, netplan) | `ens33` | geen |
| Windows-host | VMware | VMnet6, host-only, subnet 192.168.150.0/24 | — | — |

## Instellingen

- **VMware, VMnet6:** host-only netwerk op `192.168.150.0/24`. DHCP staat uit en NAT staat uit.
- **Kali:** NetworkManager-verbinding `Wired connection 1`, `ipv4.method manual`, `ipv4.gateway` leeg.
- **Doel-VM:** netplan-configuratie met `dhcp4: false`, adres `192.168.150.20/24` op `ens33`, en geen gateway of route naar buiten.
- **Host:** IP-forwarding staat uit op alle interfaces (`Get-NetIPInterface` toont geen enkele met forwarding `Enabled`).

## Isolatie: gecontroleerd

| Waar | Commando | Resultaat |
|---|---|---|
| Kali | `ping -c 2 8.8.8.8` | `Network is unreachable` |
| Kali | `ip route` | alleen `192.168.150.0/24` op `eth0`, geen `default` |
| Doel-VM | `ping 8.8.8.8` | `Network is unreachable` |
| Doel-VM | `ip route` | geen `default`; `ens33` voor het labonetwerk, `docker0` (linkdown) |
| Host | `Get-NetIPInterface ... Forwarding -eq 'Enabled'` | geen resultaten |

De instellingen die het labonetwerk van buiten afsluiten zijn: geen NAT op VMnet6, geen forwarding op de host en geen default route op de VM's.

## Redenering: waarom het LAN de doel-VM niet bereikt

Een apparaat op het Wi-Fi-netwerk (`10.150.3.0/16`) kan het labonetwerk `192.168.150.0/24` alleen bereiken als er een route naar dat subnet bestaat. Die route is er niet, om vier redenen:

1. **Geen route op het LAN.** Het adres `192.168.150.20` ligt buiten het Wi-Fi-subnet. Een apparaat stuurt het verkeer dus naar zijn standaardgateway (de router van het Wi-Fi-netwerk).
2. **De host stuurt niet door.** IP-forwarding staat uit op alle Windows-interfaces, dus de host verbindt het Wi-Fi-netwerk niet met VMnet6.
3. **Het labonetwerk heeft geen uitgang.** VMnet6 heeft geen NAT, en de VM's hebben geen default route. Een VM kan dus niet naar buiten, en het verkeer van buiten heeft geen bekend pad naar binnen.
4. **Het adres is niet publiek.** `192.168.150.0/24` is een privaat subnet dat de router niet kent. Die laat het pakket dus vallen.

**Enige aanname die logica niet kan bewijzen:** dat de router van het Wi-Fi-netwerk geen statische route naar `192.168.150.0/24` heeft en geen port forwarding naar dat subnet. Dat hoort in de routerinstellingen te staan, en die heb ik niet gecontroleerd.

## Wat nog niet getest is

- **Directe LAN-test:** niet uitgevoerd. De isolatie is onderbouwd via de instellingen en de redenering hierboven. Een ping van de host naar `192.168.150.20` time-out, maar dat bewijst niets, omdat de host waarschijnlijk zelf geen adres op dit netwerk heeft.
- **Netwerkkaarten van de doel-VM:** `ip -br addr` is niet vastgelegd. Controleer dat er geen tweede interface met NAT is.
- **Snapshot terugzetten:** de snapshot bestaat op beide VM's, maar het terugkeren ernaar is nog niet getest.

## Herstelpunt

- **Snapshotnaam (beide VM's):** `schoon-na-installatie`
- Gemaakt in VMware Workstation, met de VM's uitgeschakeld en zonder NAT-adapter.
- Terugkeren: VMware → VM → Snapshot → Snapshot Manager → Go To `schoon-na-installatie`.
