# Template

## Objective

Map extracted service mentions to business-recognized services.

## Workflow position

Post-profiling skill focused on catalog-aligned service classification.

## Primary owner

`developer`

## Supporting agents

- `orchestrator`
- `architect`
- `tester`

## Responsibilities by agent

- `orchestrator`: verify readiness and track reopen decisions
- `architect`: define taxonomy and ambiguity rules
- `developer`: implement mapping and evidence capture
- `tester`: validate conflicts and negative cases

## Required inputs

- extracted evidence
- service catalog
- synonym rules

## Expected outputs

- mapped services
- unmatched mentions
- confidence notes

## Acceptance criteria

- ambiguous wording
- duplicate services
- unsupported aliases

## Traceability requirements

- service-to-evidence mapping
- alias or normalization note
- unresolved-catalog-gap markers

## Failure and escalation rules

- taxonomy defect -> `architect`
- mapping implementation defect -> `developer`
- unverifiable classification -> `tester`
- unresolved blocker -> `orchestrator`
