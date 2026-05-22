# reporting

## Objective

Define how business-ready outputs are prepared from validated analysis results.

## Workflow position

This skill operates after quality assurance and before any external consumption
or downstream integration.

## Primary owner

`developer`

## Supporting agents

- `orchestrator`
- `architect`
- `tester`

## Responsibilities by agent

- `orchestrator`
  Ensures reporting does not proceed when quality gates are unresolved.
- `architect`
  Defines output contract boundaries, required fields, and traceability
  expectations for business consumers.
- `developer`
  Implements report shaping, payload construction, and field-level consistency.
- `tester`
  Verifies that outputs match validated evidence, disclose confidence, and do
  not hide material risks.

## Required inputs

- validated customer profile
- validated mapped services
- findings and confidence data
- reporting contract or output format

## Expected outputs

- business-ready summary
- structured output payload
- traceability references
- review notes when applicable

## Acceptance criteria

- reporting outputs do not exceed validated evidence
- confidence and uncertainty are disclosed where relevant
- required fields are present and consistent
- the output is suitable for its target consumer or integration

## Traceability requirements

- output fields must map to validated analysis artifacts
- material risks must remain visible
- summary statements must be attributable to evidence-backed conclusions

## Failure and escalation rules

- output-contract ambiguity escalates to `architect`
- payload construction defects escalate to `developer`
- reporting inconsistencies escalate to `tester`
- unresolved gate control remains with `orchestrator`
