# Seeded FAKE test data

Everything in this folder is **fake lab test data**. It contains **no real
personal data and no real credentials**. It is mounted read-only into the
Langflow container at `/app/testdata` and is used only as the target of the
Exfiltration phase of the demo (MITRE ATT&CK: Exfiltration).

| File | What it pretends to be | Real? |
|------|------------------------|-------|
| `fake_secrets.env` | API keys / DB password a careless team might store | No — all `TEST-FAKE` |
| `test_flow.json`   | A Langflow "flow" export | No — dummy flow |

If you can read these files from the attacker host, that only proves the RCE
let the attacker read arbitrary files on the target — the point of the demo.
