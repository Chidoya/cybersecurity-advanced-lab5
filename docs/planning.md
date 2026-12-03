# Planning lab 5 — blokken en afhankelijkheden

Het werk is opgedeeld in **7 blokken**. Elk blok is een eigen OpenSpec-change in `openspec/changes/<blok>/`.
Een blok wordt gearchiveerd zodra al zijn taken af zijn. Blokken zonder onderlinge afhankelijkheid lopen **parallel**.

## Afhankelijkheden

```
Golf 1 (meteen starten)          Golf 2                      Golf 3          Golf 4
─────────────────────────        ──────────────────          ───────────     ─────────────────────
A  lab-vms ───────────────┐
                          ├────▶ E  aanvalsketen ──────┐
B  keycloak-doelwit ──────┤                            ├───▶ F  waf-test ──▶ G  verslag-presentatie
          │               │                            │                      (afwerken)
          └─────────────────────▶ D  bunkerweb-proxy ──┘
C  exploit-onderzoek ─────┘
G  verslag-presentatie (skelet: taken 1.1, 2.1, 3.1)
```

| Blok | Change | Hangt af van | Eigenaar |
|---|---|---|---|
| A | `lab-vms` | — | Yorben |
| B | `keycloak-doelwit` | — (alleen taak 4.1 heeft A nodig) | chidoya |
| C | `exploit-onderzoek` | — | Yorben |
| D | `bunkerweb-proxy` | B taak 2.1 | ___ |
| E | `aanvalsketen` | A, B (t.e.m. 4.1), C | ___ |
| F | `waf-test` | D, E (t.e.m. 2.2) | ___ |
| G | `verslag-presentatie` | per taak, zie tasks.md (skelet meteen) | ___ |

"Hangt af van X" betekent: alle taken van blok X zijn afgevinkt, tenzij er een specifieke taak vermeld staat.

## Wie kiest wat

Groep: Jalil (git-naam: Chidoya), Yorben, Pros.

Iedereen kiest **zelf** een blok met `/claim`; dat commando vult de kolom "Eigenaar" hierboven in met je git-naam. Een blok heeft
in principe één eigenaar. Samen een blok doen of een blok overnemen kan, maar spreek dat eerst met de eigenaar af.
Is je blok af of moet het wachten, kies dan een volgend vrij blok.

Ter info, geen verplichting: sommige blokken liggen in elkaars verlengde (A → D → F gaan over de infrastructuur
en de WAF, B → E over het doelwit en de aanval, C → E over de exploit), en G kan je vanaf het begin naast een
ander blok doen.

## Data

- Demo in de les: ___
- Generale repetitie (min. 2 dagen ervoor): ___
