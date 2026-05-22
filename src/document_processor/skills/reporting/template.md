# Template

## Objective

Prepare an analysis output suitable for business consumption.

## Workflow position

Post-validation skill responsible for preparing final consumer-facing outputs.

## Primary owner

`developer`

## Supporting agents

- `orchestrator`
- `architect`
- `tester`

## Responsibilities by agent

- `orchestrator`: enforce release gate before reporting
- `architect`: define output contract and field boundaries
- `developer`: construct output payload and preserve consistency
- `tester`: verify evidence alignment and confidence disclosure

## Required inputs

- customer profile
- mapped services
- findings and confidence

## Expected outputs

- summary payload
- review notes
- traceability references

## Acceptance criteria

- wording clarity
- evidence references
- confidence disclosure

## Traceability requirements

- field-to-analysis mapping
- visible risk and confidence notes
- consumer-format decision record

## Failure and escalation rules

- contract ambiguity -> `architect`
- payload defect -> `developer`
- evidence mismatch -> `tester`
- unresolved release gate -> `orchestrator`
