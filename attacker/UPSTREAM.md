# Upstream PoC attribution

This exploit tool is **adapted** from the public proof-of-concept:

- **Source:** `affix/CVE-2026-0770-PoC` — https://github.com/affix/CVE-2026-0770-PoC
- **Vulnerability class:** Langflow `POST /api/v1/validate/code` remote code
  execution (same class as the publicly documented Langflow validate/code RCE,
  CVSS 9.8, analysed by Horizon3 and ZDI).
- **License:** the upstream repo ships no license file. We therefore treat it
  as all-rights-reserved: we **reference it by URL and re-implement** the added
  parts ourselves rather than copying files wholesale.

## Reused from upstream

- The core attack idea: send attacker-controlled Python to `/api/v1/validate/code`,
  which Langflow executes while "validating" it.
- The execution trick: code that runs at **function-definition time** (default
  arguments / decorators), so it fires even when only function bodies are checked.

## Added / changed for this lab (`exploit.py`)

| Area | Upstream (minimal PoC) | This tool |
|------|------------------------|-----------|
| Recon | — | `--mode recon`: health, version endpoint, endpoint probe, no exec |
| Auth | logs in with default creds | `--auth none\|default\|token`, reports which was used |
| Output capture | single payload | 3 payload variants + marker-based reflection |
| Honesty | assumes success | reports HTTP status; never claims success without proof |
| Reverse shell | — | in-process Python reverse shell (image has no bash) |
| Exfiltration | — | `--mode exfil` pulls the seeded fake test data |
| Safety | none | lab-only target guard (loopback/RFC1918) + `--allow-public` override |
| Deps | `requests` | standard library only (`urllib`) |

## The open questions — resolved empirically (host run on 1.7.3)

1. **Does execution work with no authentication?** **Yes.** `validate/code` wants
   a bearer token, but the image ships `AUTO_LOGIN` on, so `GET /api/v1/auto_login`
   returns a token with no credentials; `--auth none` uses it automatically. `id`
   returned `uid=1000(user) gid=0(root)` — RCE in the container, **not root**.
2. **Is the pinned version 1.7.3 actually exploitable?** **Yes**, confirmed. (If a
   future image patches it, lower `LANGFLOW_VERSION` in `victim/.env` and re-test.)
3. **How does the code actually run?** `validate/code` compiles each function in an
   isolated namespace and **evaluates its default arguments**. The payload is a
   self-contained default-arg `exec(...)` using only builtins that raises with the
   command output, which is reflected in the response's `function.errors`.

See `docs/smoke-test-results.md` for the full evidence and the WAF findings.
