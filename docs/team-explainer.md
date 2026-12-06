# Team explainer — how the demo works

For teammates who did not build the lab. After reading this you should be able to
explain the architecture and *why* the exploit gets code execution.

## The big picture

We run **Langflow** (a low-code tool for building LLM "flows") in a version with a
critical bug, and attack it from a second machine. **BunkerWeb** (a WAF) sits in
front of Langflow so we can show whether a WAF stops the attack. See
[`architecture.svg`](architecture.svg).

Two ways to reach the same Langflow:
- **Direct** (`:7860`) — straight to Langflow, no WAF. This is our baseline.
- **Through BunkerWeb** (`:8080`) — the WAF inspects the request first.

Langflow itself is on an internal Docker network; only those two ports are
published, and only to the lab network — never the internet.

## The vulnerability (CVE-2026-0770)

Langflow has an endpoint `POST /api/v1/validate/code` whose job is to *validate*
Python code a user types into a flow. The catch: to validate it, Langflow
**executes** it. The endpoint wants a bearer token, but affected images ship with
**AUTO_LOGIN on**, so `GET /api/v1/auto_login` hands out a token with **no
credentials** — effectively unauthenticated RCE. (In the 1.7.3 image the process
runs as `uid=1000(user)` in the root group — full RCE in the container, but *not*
literally root.)

### Why it executes — the trick (verified on 1.7.3)
`validate/code` compiles **each function definition in its own isolated namespace
and evaluates its default arguments**. So top-level statements and separate helper
functions don't run (names come back "not defined") — but a **default argument**
does. The payload is therefore fully self-contained in one default arg, uses only
builtins, and *raises* with the command output so it comes back in
`function.errors`:

```python
def _lab(a=exec("import os;raise Exception('MK'+os.popen('id').read()+'MK')")):
    pass
```
As soon as Langflow builds this function to "validate" it, `exec(...)` runs our
command. We wrap the output in a random `MARKER` and read it back from the
response. (Our tool also carries a `subprocess` variant for robustness.)

For an interactive shell we send a small **Python reverse shell** (the image has
no `bash`) that connects back to a `nc` listener on the attacker.

### Root cause & fix (the exam answer)
- **Cause:** untrusted input is executed. "Validation" compiles *and runs* the
  code; CWE-94 (code injection). Default-argument evaluation means even "just
  defining" the code is enough.
- **Fix:** never execute input to validate it — parse the AST **without
  evaluating** (`ast.parse`, static checks), or run user code only in a strong
  sandbox (no network, non-root, seccomp). Require real authentication (don't ship
  AUTO_LOGIN on by default). Upgrade to the patched Langflow. A WAF rule is a
  stop-gap, not the fix.

## How our exploit tool is built (`attacker/exploit.py`)

Standard-library Python, one file, modes:
- `recon` — fingerprint Langflow, read the version, probe the endpoint.
- `exec` — run a command, with `--auth none|default|token` (we report which).
- `shell` — reverse shell to `--lhost/--lport`.
- `exfil` — read the seeded fake secrets/flow and save them locally.
It has a **lab-only guard**: it refuses any target that isn't loopback/private
unless you pass `--allow-public`. It is adapted from the public PoC
`affix/CVE-2026-0770-PoC` — [`../attacker/UPSTREAM.md`](../attacker/UPSTREAM.md)
lists exactly what we reused vs. added.

## What BunkerWeb shows

- **Default rules** (OWASP CRS): in our host run the exploit was **blocked (403)**
  by CRS anomaly scoring (rule `949110`, score 8 ≥ 5), while a *benign*
  `validate/code` still passed (200). Fast repeated requests also tripped the
  rate-limiter (429). So BunkerWeb's defaults already stop this one.
- **Custom rule**: we add a ModSecurity rule that **denies the `validate/code`
  route** ([`../victim/bunkerweb/cve-2026-0770.conf`](../victim/bunkerweb/cve-2026-0770.conf)) —
  a "virtual patch". Keyword rules (block `subprocess`) are weak because the
  payload can build strings at runtime, so we block the route instead. It blocked
  the exploit (rule `100770` in the logs) and **normal UI traffic still worked**.
  Full evidence: [`smoke-test-results.md`](smoke-test-results.md).

## Run it yourself in 1 minute
```bash
bash scripts/smoke-test.sh     # starts the lab, runs every phase, prints GO/NO-GO
```
