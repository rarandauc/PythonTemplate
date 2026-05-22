# pdf_intake

## Objective

Define the intake contract for PDF sources before extraction begins.

## Workflow position

This is the first operational skill in the document-processing pipeline.

## Primary owner

`developer`

## Supporting agents

- `orchestrator`
- `architect`
- `tester`

## Responsibilities by agent

- `orchestrator`
  Ensures intake prerequisites are present and blocks workflow entry when source
  constraints are missing.
- `architect`
  Defines the intake contract, validation boundary, and traceability
  expectations for PDF sources.
- `developer`
  Implements the intake flow, file validation behavior, and integration points
  for future PDF readers or OCR providers.
- `tester`
  Validates valid, invalid, oversized, inaccessible, and malformed source-path
  scenarios.

## Required inputs

- source path
- file metadata when available
- allowed document policy
- correlation identifier

## Expected outputs

- validated intake request
- source metadata ready for extraction
- rejection reason when intake fails

## Acceptance criteria

- non-PDF inputs are rejected explicitly
- file-level constraints are evaluated before extraction
- every accepted request is traceable to its source
- failure conditions are deterministic and reviewable

## Traceability requirements

- preserve source identifier and correlation identifier
- record why a file was accepted or rejected
- keep validation results available for downstream audit

## Failure and escalation rules

- ambiguous source requirements escalate to `architect`
- implementation gaps escalate to `developer`
- inconsistent validation behavior escalates to `tester`
- workflow entry blockers are owned by `orchestrator`
