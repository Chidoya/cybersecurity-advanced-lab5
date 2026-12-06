# CVE-2026-0770 — Langflow RCE end-to-end demo

An isolated lab that demonstrates **CVE-2026-0770**, an unauthenticated remote
code execution in Langflow's `POST /api/v1/validate/code` endpoint (CVSS 9.8,
RCE as root), and shows whether **BunkerWeb** can stop it.

> **Safety / scope.** Everything runs on a private lab network with clearly
> fake test data. The exploit refuses any non-lab (non loopback/RFC1918) target
> unless explicitly overridden. Built for AP Hogeschool — Cyber Security
> Advanced, Opdracht 5. Attack only your own lab.

## Layout

```
victim/      runs on the VICTIM VM (Docker: Langflow + BunkerWeb + seed data)
attacker/    runs on the ATTACKER VM (exploit.py, stdlib-only Python)
scripts/     single-host smoke test (dry run before the two-VM demo)
docs/        this README, the report, the architecture drawing, demo script,
             team explainer, AI justification
```

## Prerequisites

- **Victim host/VM:** Linux + Docker Engine + Docker Compose v2.
- **Attacker host/VM:** Python 3 (standard library only) and a `nc`/`ncat`/`socat`
  listener for the reverse shell.
- **Two-VM demo:** both VMs on a shared **host-only / internal** network,
  isolated from the internet (VM provisioning is done by the operator).

## Quick start (single host — recommended first)

```bash
# from the repo root, on a machine with Docker + python3 (use WSL/git-bash on Windows)
bash scripts/smoke-test.sh
```
This starts the victim lab, runs recon → execution → reverse shell →
exfiltration against `127.0.0.1`, then runs the exploit through BunkerWeb in
default-rule and custom-rule modes, and prints a **GO / NO-GO** verdict. It tears
the lab down on exit.

## Manual start

```bash
cd victim
cp .env.example .env        # defaults = loopback only (safe)
docker compose up -d        # start Langflow + BunkerWeb
curl -s http://127.0.0.1:7860/api/v1/version   # confirm the pinned version
```
Teardown (removes containers, networks and volumes):
```bash
cd victim && docker compose down -v
```

## The three scenarios

| # | Path | Command (attacker) | Expected |
|---|------|--------------------|----------|
| 1 | Direct, no WAF | `python3 attacker/exploit.py <victim>:7860 --mode full --cmd id` | RCE succeeds, fake data exfiltrated |
| 2 | WAF, default rules | `python3 attacker/exploit.py <victim>:8080 --mode exec --cmd id` | blocked **or** allowed — record which |
| 3 | WAF, custom rule | set `CUSTOM_MODSEC_RULE` in `victim/.env`, `docker compose up -d`, then repeat #2 | blocked (HTTP 403), benign UI still loads |

`<victim>` is `127.0.0.1` on one host, or the victim VM's host-only IP in the
two-VM demo. See [`../attacker/README.md`](../attacker/README.md) for the full
command reference and the reverse-shell listener setup.

## Two-VM demo

1. On the **victim VM**: set `BIND_ADDR` and `SERVER_NAME` in `victim/.env` to the
   victim VM's host-only NIC IP, then `docker compose up -d`.
2. Confirm from the **attacker VM**: `curl http://<victim-ip>:7860/health`.
3. Run the scenarios above with `<victim>` = the victim VM's IP.

## Version fallback

`victim/.env` pins `LANGFLOW_VERSION=1.7.3` (OSV's last-affected version). If
recon/exec show it is **not** exploitable, lower `LANGFLOW_VERSION` toward the
CVE record's version, `docker compose up -d`, and record the working version in
[`verslag.md`](verslag.md).

## Documents

- [`vm-setup.md`](vm-setup.md) — compact VMware two-VM setup (Kali attacker + Ubuntu victim).
- [`verslag.md`](verslag.md) — the assignment report (Dutch, ≤800 words).
- [`architecture.md`](architecture.md) — the architecture drawing.
- [`demo-script.md`](demo-script.md) — commands mapped to the MITRE ATT&CK phases.
- [`team-explainer.md`](team-explainer.md) — how it all works, for teammates.
- [`ai-justification.md`](ai-justification.md) — where AI was used.
