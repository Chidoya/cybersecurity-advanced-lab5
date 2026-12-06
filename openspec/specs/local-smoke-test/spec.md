# local-smoke-test Specification

## Purpose

Provides a single-host dry run where both attacker and victim run on the operator's host, to prove the full exploit chain and the WAF scenarios work before anything is ported to separate VMs.

## Requirements

### Requirement: Single-host run
The smoke test SHALL run the victim lab and the exploit tooling on one host, with the exploit targeting the loopback address, requiring no VMs or external network.

#### Scenario: Run on the host
- **WHEN** the operator starts the victim lab and runs the exploit against `127.0.0.1` on the same host
- **THEN** the chain runs without any VM or host-only network

### Requirement: Full-chain verification
The smoke test SHALL exercise recon, command execution, reverse shell and exfiltration against the direct entry point and report a pass or fail for each.

#### Scenario: All stages pass
- **WHEN** the smoke test runs against the direct port
- **THEN** it reports recon, execution, reverse shell and exfiltration each as pass or fail

### Requirement: WAF scenarios verified
The smoke test SHALL run the exploit through BunkerWeb in default-rule and custom-rule modes and report the outcome of each.

#### Scenario: Both WAF modes checked
- **WHEN** the smoke test runs the WAF scenarios
- **THEN** it reports the default-rule outcome and confirms the custom rule blocks the exploit

### Requirement: Go / no-go result
The smoke test SHALL end with a clear overall verdict stating whether the chain is ready to port to the VMs.

#### Scenario: Verdict shown
- **WHEN** the smoke test finishes
- **THEN** it prints an overall pass/fail and, on failure, which stage failed

### Requirement: Parity with the VM setup
The smoke test SHALL use the same victim images, exploit code and WAF rules as the VM setup, differing only in network addresses, so a host pass is meaningful for the VMs.

#### Scenario: Only addressing differs
- **WHEN** the smoke test and the VM setup are compared
- **THEN** the images, exploit code and WAF rules are identical and only bind/target addresses differ
