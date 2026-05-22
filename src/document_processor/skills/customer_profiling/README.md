# customer_profiling

## Objective

Define how customer identity and segmentation are derived from extracted
document evidence.

## Workflow position

This skill operates after extraction and before service-level reporting.

## Primary owner

`developer`

## Supporting agents

- `orchestrator`
- `architect`
- `tester`

## Responsibilities by agent

- `orchestrator`
  Confirms that the workflow has enough extracted evidence to enter profiling.
- `architect`
  Defines the customer identity contract, required fields, ambiguity rules, and
  segment boundaries.
- `developer`
  Implements profile assembly, field extraction rules, and evidence linkage.
- `tester`
  Verifies ambiguous identities, missing fields, conflicting identifiers, and
  low-confidence profiling paths.

## Required inputs

- extracted text blocks
- document reference
- identity hints or known account fields
- segment mapping rules

## Expected outputs

- customer profile candidate
- unresolved profile fields
- evidence map for each identified field

## Acceptance criteria

- customer fields are not inferred without evidence
- conflicting identity signals are surfaced explicitly
- segmentation rules are applied consistently
- outputs are suitable for downstream service analysis

## Traceability requirements

- every profile field must map to evidence or be marked unresolved
- confidence-sensitive fields must be reviewable
- identity decisions must be attributable to a source segment or block

## Failure and escalation rules

- unresolved identity contract escalates to `architect`
- extraction-to-profile mapping defects escalate to `developer`
- unverifiable profile output escalates to `tester`
- stage-entry ambiguity is controlled by `orchestrator`
