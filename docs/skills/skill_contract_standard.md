# Skill Contract Standard

## Purpose

This document defines the minimum structure every documentary skill in
`document_processor` must follow.

The standard is derived from:

- OpenAI's official Python Agents SDK guidance for manager-style orchestration,
  handoffs, guardrails, tracing, and human approval workflows
- Python's official guidance for typed contracts, structured concurrency, and
  package-level logging

This is an engineering policy, not a prompt-writing preference.

## Design principle

In this repository, a skill is not only a capability statement. A skill is a
role-aware operational contract that defines:

- what outcome is expected
- which agent owns the work
- which agents support or validate it
- what evidence is required
- how handoffs occur
- when the workflow must stop, escalate, or reopen

## Mandatory sections

Every skill must define at least:

1. objective
2. workflow position
3. primary owner
4. supporting agents
5. responsibilities by agent
6. required inputs
7. expected outputs
8. acceptance criteria
9. traceability requirements
10. failure and escalation rules

## Ownership model

Ownership must follow the orchestration policy:

- `orchestrator` owns workflow control, gates, and escalation
- `architect` owns boundaries, contracts, assumptions, and non-trivial design
  decisions
- `developer` owns implementation and integration details
- `tester` owns validation, regression risk, and acceptance evidence

Skills may vary in their primary owner, but they must never leave ownership
ambiguous.

## Input and output quality rules

Inputs must be:

- explicit
- typed or type-ready
- sufficient for the current stage
- minimal when passed across agent boundaries

Outputs must be:

- reviewable
- evidence-backed
- suitable for handoff
- compatible with the owning layer and approved contracts

## Acceptance rules

Every skill must define done criteria that are:

- observable
- testable
- tied to workflow value
- consistent with quality gates

## Escalation rules

Every skill must state:

- what blocks progress
- which agent owns recovery
- whether the workflow should pause, fail, or reopen

## Traceability rules

Skills that process document-derived information must preserve:

- source references
- reasoning evidence
- confidence considerations
- decision ownership

## Engineering note

The operational details in this standard are an application of official
documentation to this repository's workflow. The exact section names are a
project-level convention inferred from the documented runtime behaviors and
guardrail patterns, not a direct OpenAI or Python specification.

