# demo-documentation Specification

## Purpose

Defines the deliverable documents for the assignment and the team, so the demo can be reproduced, presented, graded, and understood by teammates.

## Requirements

### Requirement: Setup README
The lab SHALL include a README that lets a reader start the lab and run each test scenario from scratch.

#### Scenario: Reader reproduces the lab
- **WHEN** a reader follows the README on a machine with Docker
- **THEN** they can start the lab and run the direct, default-WAF and custom-rule scenarios

### Requirement: Assignment report
The deliverable SHALL include a report, written in Dutch, of at most 800 words excluding screenshots, the architecture drawing and the AI justification.

#### Scenario: Report content and length
- **WHEN** the report is reviewed
- **THEN** it covers the chosen CVE, the attack steps, the cause and fix, the architecture, the BunkerWeb findings and the AI justification, and its body is at most 800 words

### Requirement: Architecture drawing
The deliverable SHALL include an architecture drawing showing the components and which component talks to which.

#### Scenario: Drawing shows components and flows
- **WHEN** the drawing is viewed
- **THEN** it shows attacker, BunkerWeb, Langflow and datastore, and the direct and WAF-fronted paths between them

### Requirement: Demo script
The deliverable SHALL include a demo script mapping the commands to run to each required MITRE ATT&CK tactic.

#### Scenario: Presenter follows the script
- **WHEN** the presenter follows the demo script
- **THEN** each of Reconnaissance, Resource Development, Initial Access, Execution and Exfiltration has concrete commands to run

### Requirement: Team explainer
The deliverable SHALL include an explainer for teammates describing how the architecture and the PoC work.

#### Scenario: Teammate understands the demo
- **WHEN** a teammate who did not build the lab reads the explainer
- **THEN** they can explain the architecture and how the exploit achieves code execution

### Requirement: AI justification
The deliverable SHALL include an AI justification stating where AI was used.

#### Scenario: AI use disclosed
- **WHEN** the AI justification is reviewed
- **THEN** it states which parts were produced with AI assistance
