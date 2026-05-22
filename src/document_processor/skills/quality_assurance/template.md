# Template

## Objective

Review the quality of a customer and service analysis outcome.

## Workflow position

Final-stage verification skill before close-out.

## Primary owner

`tester`

## Supporting agents

- `orchestrator`
- `architect`
- `developer`

## Responsibilities by agent

- `orchestrator`: own final gate and reopen routing
- `architect`: clarify contract or design defects
- `developer`: resolve implementation-level failures
- `tester`: execute verification and issue recommendation

## Required inputs

- extracted evidence
- customer profile
- mapped services

## Expected outputs

- quality findings
- risk notes
- acceptance status

## Acceptance criteria

- missing evidence
- contradictory details
- low confidence

## Traceability requirements

- finding-to-evidence mapping
- reopen-owner declaration
- residual-risk record

## Failure and escalation rules

- design defect -> `architect`
- implementation defect -> `developer`
- unresolved gate -> `orchestrator`
- insufficient validation -> `tester`
