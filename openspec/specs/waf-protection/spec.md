# waf-protection Specification

## Purpose

Places BunkerWeb in front of Langflow and defines the observable blocking behaviour, so the demo can show whether a WAF stops CVE-2026-0770 with default rules and with a custom rule.

## Requirements

### Requirement: Default-rule mode
BunkerWeb SHALL be deployable with only its default rule set (no CVE-specific custom rule), and the outcome of the exploit in this mode SHALL be observable and recorded.

#### Scenario: Exploit through default rules
- **WHEN** the exploit is sent through BunkerWeb in default-rule mode
- **THEN** the result (blocked or allowed) is visible to the operator and captured in the logs

### Requirement: Custom-rule mode
BunkerWeb SHALL support an added custom rule targeting CVE-2026-0770, and in this mode the exploit request SHALL be blocked.

#### Scenario: Exploit through custom rule
- **WHEN** the exploit is sent through BunkerWeb with the custom rule enabled
- **THEN** BunkerWeb blocks the request with an error response and does not forward it to Langflow

### Requirement: Benign traffic still works
With the custom rule enabled, normal use of Langflow SHALL still work.

#### Scenario: Legitimate request passes
- **WHEN** a benign request to the Langflow UI is sent through BunkerWeb with the custom rule enabled
- **THEN** the request reaches Langflow and succeeds

### Requirement: Observable blocking decision
BunkerWeb SHALL log each blocking decision so the demo can show which rule triggered and on which request.

#### Scenario: Block is logged
- **WHEN** BunkerWeb blocks an exploit request
- **THEN** a log entry identifies the blocked request and the triggering rule
