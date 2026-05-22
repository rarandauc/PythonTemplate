# quality_assurance

## Objective

Define how result quality is assessed before a business output is accepted.

## Workflow position

This is the final verification skill before workflow closure or reporting.

## Primary owner

`tester`

## Supporting agents

- `orchestrator`
- `architect`
- `developer`

## Responsibilities by agent

- `orchestrator`
  Owns final gate control and records whether the workflow closes or reopens.
- `architect`
  Clarifies whether failures indicate an invalid contract or design assumption.
- `developer`
  Resolves implementation defects and clarifies behavior under test.
- `tester`
  Verifies changed behavior, negative scenarios, consistency, confidence, and
  evidence sufficiency.

## Required inputs

- extracted evidence
- customer profile output
- service mapping output
- implemented scope notes
- acceptance criteria

## Expected outputs

- quality findings
- release or reject recommendation
- residual risk notes
- reopen target when needed

## Acceptance criteria

- changed behavior has evidence-backed validation
- blocking defects are visible and classified
- unresolved risks are explicit
- low-confidence output is not silently approved

## Traceability requirements

- every rejection or acceptance decision must cite evidence
- findings must be attributable to source, contract, or implementation behavior
- reopen paths must name the owning agent

## Failure and escalation rules

- contract or design flaw escalates to `architect`
- implementation defect escalates to `developer`
- unresolved gate decision remains with `orchestrator`
- insufficient verification remains with `tester`
