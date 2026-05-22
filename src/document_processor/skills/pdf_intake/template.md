# Template

## Objective

Prepare a PDF source for business analysis.

## Workflow position

Entry-stage skill executed before any extraction or classification.

## Primary owner

`developer`

## Supporting agents

- `orchestrator`
- `architect`
- `tester`

## Responsibilities by agent

- `orchestrator`: verify preconditions and permit stage entry
- `architect`: define intake contract and control points
- `developer`: implement validation and intake orchestration
- `tester`: verify acceptance and rejection paths

## Required inputs

- source path
- source metadata
- allowed file policy

## Expected outputs

- validated intake request
- extraction preconditions
- traceability record

## Acceptance criteria

- file extension
- path policy
- source ownership
- duplicate detection

## Traceability requirements

- source identifier
- correlation identifier
- intake decision

## Failure and escalation rules

- invalid policy definition -> `architect`
- implementation defect -> `developer`
- inconsistent validation result -> `tester`
- unresolved blocker -> `orchestrator`
