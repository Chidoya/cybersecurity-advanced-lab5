# vulnerable-lab Specification

## Purpose

Provides an isolated, reproducible environment that runs a version of Langflow vulnerable to CVE-2026-0770, reachable both directly and through a WAF, so the attack can be demonstrated and compared safely.

## Requirements

### Requirement: Pinned vulnerable target
The lab SHALL run a specific, pinned Langflow version that is affected by CVE-2026-0770, never a floating tag such as `latest`.

#### Scenario: Version is fixed and visible
- **WHEN** the lab is started
- **THEN** the Langflow container runs the pinned version
- **AND** the running version can be confirmed through Langflow's version endpoint

### Requirement: Single-command start and teardown
The lab SHALL start with one command and be fully removable, including volumes, with one command.

#### Scenario: Start
- **WHEN** the operator runs the documented start command on a host with Docker
- **THEN** Langflow and BunkerWeb become reachable without further manual steps

#### Scenario: Teardown
- **WHEN** the operator runs the documented teardown command
- **THEN** all lab containers, networks and volumes are removed

### Requirement: Direct entry point without WAF
The lab SHALL expose Langflow directly on a dedicated host port that bypasses BunkerWeb, so the exploit can be tested without a WAF.

#### Scenario: Direct access
- **WHEN** a request is sent to the direct port
- **THEN** it reaches Langflow without passing through BunkerWeb

### Requirement: WAF-fronted entry point
The lab SHALL expose Langflow through BunkerWeb on a separate host port, with all traffic on that port passing through BunkerWeb.

#### Scenario: Access via WAF
- **WHEN** a benign request is sent to the WAF port
- **THEN** BunkerWeb forwards it to Langflow and the Langflow UI loads

### Requirement: Isolated exposure
The victim SHALL bind published ports only to the loopback interface or to a host-only/lab interface, never to a public interface, so the attacker VM can reach it while the internet cannot.

#### Scenario: Reachable from attacker VM
- **WHEN** the bind address is set to the victim VM's host-only NIC and the attacker VM connects
- **THEN** the attacker VM can reach both the direct and WAF entry points

#### Scenario: Not reachable from the internet
- **WHEN** a host outside the host-only network tries to connect to a lab port
- **THEN** the connection is refused

### Requirement: Fake test data for exfiltration
The lab SHALL seed the target with clearly labelled fake data, for example dummy API keys and a test flow. It SHALL NOT contain real personal data or real credentials.

#### Scenario: Test data present
- **WHEN** the lab is started
- **THEN** the seeded fake data exists on the target and is marked as test data
