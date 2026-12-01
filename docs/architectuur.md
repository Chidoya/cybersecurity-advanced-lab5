# Architectuur (werkversie)

Werkversie voor alle blokken. De definitieve tekening is taak 1.2 van blok `verslag-presentatie`.

```
 Aanvaller-VM (Kali)                       Doel-VM (Docker)
 ┌──────────────────┐   labonetwerk   ┌───────────┐     ┌──────────┐     ┌────────────┐
 │ recon-tools      │ ── HTTP(S) ───▶ │ BunkerWeb │ ──▶ │ Keycloak │ ──▶ │ PostgreSQL │
 │ aangepaste PoC   │                 │ (WAF)     │     │ (kwetsb.)│     └────────────┘
 │ listener         │                 └───────────┘     │          │ ──▶ ┌────────────┐
 └──────────────────┘                                   └──────────┘     │ Mailpit    │
                                                                         └────────────┘
```

| Component | Rol | Bereikbaar van |
|---|---|---|
| Aanvaller-VM | recon, aangepaste PoC, listener | — |
| BunkerWeb | WAF/reverse proxy, enige gepubliceerde poort | aanvaller-VM (labonetwerk) |
| Keycloak | het kwetsbare doelwit (CVE-2026-18963) | alleen BunkerWeb (intern Docker-netwerk) |
| PostgreSQL | database van Keycloak | alleen Keycloak |
| Mailpit | vangt de mails van Keycloak op (SMTP + webinterface) | Keycloak (SMTP); webinterface voor de groep |

Kernbeslissingen (details in de design.md van elk blok):
- Alles draait in containers in de doel-VM, zodat een reset met `docker compose down -v` + `up` kan.
- Keycloak publiceert geen eigen poort: alle verkeer moet door BunkerWeb.
- De Keycloak-versie is een variabele, zodat we tussen kwetsbaar en gepatcht kunnen wisselen.
