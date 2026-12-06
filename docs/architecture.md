# Architecture drawing

This drawing replaces the threat model for Opdracht 5. It shows the components
and which component talks to which, including the two paths the exploit can take:
**direct** (no WAF) and **through BunkerWeb** (the WAF).

A portable image is in [`architecture.svg`](architecture.svg). The same diagram
as Mermaid (renders on GitHub):

```mermaid
flowchart LR
    subgraph ATK["Attacker VM (Kali / Linux)"]
        E["exploit.py<br/>recon · exec · reverse shell · exfil"]
        L["nc / ncat listener<br/>:4444"]
    end

    subgraph NET["Host-only / internal network (no internet)"]
    end

    subgraph VIC["Victim VM — Docker (cve-2026-0770-lab)"]
        direction TB
        BW["BunkerWeb<br/>WAF + reverse proxy<br/>:8080 / :8443"]
        subgraph INT["internal docker net: labnet"]
            LF["Langflow 1.7.3<br/>:7860 (uid 1000, root grp)<br/>/api/v1/validate/code"]
            DS["Seeded FAKE test data<br/>/app/testdata<br/>fake_secrets.env · test_flow.json"]
        end
    end

    E -- "(1) DIRECT  :7860  no WAF" --> LF
    E -- "(2) WAF     :8080" --> BW
    BW -- "reverse proxy" --> LF
    LF --- DS
    LF -. "(3) reverse shell /dev/tcp" .-> L

    classDef atk fill:#fde,stroke:#b36;
    classDef waf fill:#def,stroke:#36b;
    classDef vic fill:#efe,stroke:#3b6;
    class E,L atk; class BW waf; class LF,DS vic;
```

## Legend / flows

| # | Flow | Purpose |
|---|------|---------|
| 1 | Attacker → Langflow `:7860` (**direct**) | Baseline: exploit with no WAF in the way |
| 2 | Attacker → BunkerWeb `:8080` → Langflow | Same exploit through the WAF (default-rule / custom-rule) |
| 3 | Langflow → Attacker listener `:4444` | Reverse shell opened by the RCE |
| — | Langflow ↔ seeded test data | The fake data the Exfiltration phase steals |

- **BunkerWeb** sits *next to* the vulnerable app (its own container), not on the
  attacker machine — as the assignment suggests.
- **Langflow** is only reachable on the internal `labnet`; the host publishes
  exactly two ports (direct + WAF), bound to loopback (host test) or the victim
  VM's host-only NIC (two-VM demo). Nothing is exposed to the internet.
