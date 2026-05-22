# service_mapping

## Objective

Define how service mentions are mapped from extracted evidence to an approved
service catalog.

## Workflow position

This skill operates after customer profiling and before final quality review.

## Primary owner

`developer`

## Supporting agents

- `orchestrator`
- `architect`
- `tester`

## Responsibilities by agent

- `orchestrator`
  Ensures the workflow has the required extracted evidence and approved mapping
  rules.
- `architect`
  Defines taxonomy, synonym rules, category boundaries, and ambiguity handling.
- `developer`
  Implements catalog matching, synonym resolution, and evidence-backed service
  classification.
- `tester`
  Validates duplicate mappings, unsupported aliases, conflicts, and
  confidence-related review paths.

## Required inputs

- extracted text evidence
- approved service catalog
- synonym and normalization rules
- customer context when relevant

## Expected outputs

- mapped services
- unmatched or ambiguous mentions
- evidence and confidence notes for each mapped service

## Acceptance criteria

- every mapped service corresponds to an approved catalog concept
- ambiguities are surfaced instead of silently guessed
- duplicate or conflicting mappings are detectable
- outputs can be audited by source evidence

## Traceability requirements

- keep evidence snippets for each mapped service
- preserve the normalization or synonym rule used when relevant
- mark catalog gaps and unsupported aliases

## Failure and escalation rules

- taxonomy ambiguity escalates to `architect`
- implementation mismatch escalates to `developer`
- low-confidence or conflicting mapping escalates to `tester`
- unresolved workflow blockage is owned by `orchestrator`
