# Opstelling lab 5 (werkversie)

Netwerk en isolatie van de labo-VM's. Hoort bij blok `lab-vms`, taken 2.1 en 2.2.

## Adressen

| Machine | Rol | Adres | Interface | Gateway |
|---|---|---|---|---|
| Kali | aanvaller-VM | 192.168.150.3/24 (handmatig) | `eth0` | geen |
| Ubuntu Server 26.04 | doel-VM | 192.168.150.20/24 (handmatig, netplan) | `ens33` | geen |
| Windows-host | VMware | VMnet11, host-only, subnet 192.168.150.0/24 | — | — |

## Instellingen

- **VMware, VMnet11:** host-only netwerk op `192.168.150.0/24`. DHCP staat uit en NAT staat uit.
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

De instellingen die het labonetwerk van buiten afsluiten zijn: geen NAT op VMnet11, geen forwarding op de host en geen default route op de VM's.

## Wat nog niet getest is

- **LAN-test vanaf een tweede apparaat:** nog niet uitgevoerd, want er was geen tweede apparaat op het Wi-Fi beschikbaar. Een ping van de host naar `192.168.150.20` time-out, maar de host heeft waarschijnlijk zelf geen adres op dit netwerk. Dat zegt dus niet of het LAN de doel-VM kan bereiken. Herhaal de test van een tweede apparaat met `ping 192.168.150.20`; een time-out is het goede resultaat.
- **Netwerkkaarten van de doel-VM:** `ip -br addr` is niet vastgelegd. Controleer dat er geen tweede interface met NAT is.
- **Snapshot:** taak 3.1, nog niet gedaan.
