# Template

## Objective

Identify the customer profile from extracted evidence.

## Workflow position

Post-extraction, pre-reporting skill focused on customer identity and segment.

## Primary owner

`developer`

## Supporting agents

- `orchestrator`
- `architect`
- `tester`

## Responsibilities by agent

- `orchestrator`: gate entry and track unresolved ambiguity
- `architect`: define profile rules and required business fields
- `developer`: implement field extraction and evidence association
- `tester`: validate conflicts, null paths, and confidence-sensitive outcomes

## Required inputs

- extracted text blocks
- account identifiers
- segmentation rules

## Expected outputs

- customer profile candidate
- missing fields
- evidence map

## Acceptance criteria

- evidence completeness
- ambiguity markers
- manual review triggers

## Traceability requirements

- field-to-evidence mapping
- unresolved-field markers
- confidence-sensitive review notes

## Failure and escalation rules

- undefined business rule -> `architect`
- extraction mapping defect -> `developer`
- unverifiable result -> `tester`
- unresolved blocker -> `orchestrator`
