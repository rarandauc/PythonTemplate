# Orchestration Policy

## Purpose

This document defines the formal orchestration policy for the
`document_processor` multi-agent workflow. It is grounded in official OpenAI
Agents SDK documentation for Python and official Python documentation for
concurrency, typing, and logging.

This policy exists outside prompts so that operational rules remain stable,
auditable, and enforceable across implementations.

## Official references

- OpenAI Agents SDK overview:
  https://developers.openai.com/api/docs/guides/agents
- OpenAI Agents SDK agent orchestration:
  https://openai.github.io/openai-agents-python/multi_agent/
- OpenAI Agents SDK handoffs:
  https://openai.github.io/openai-agents-python/handoffs/
- OpenAI Agents SDK running agents:
  https://openai.github.io/openai-agents-python/running_agents/
- OpenAI Agents SDK guardrails:
  https://openai.github.io/openai-agents-python/guardrails/
- OpenAI Agents SDK tracing:
  https://openai.github.io/openai-agents-python/tracing/
- OpenAI Agents SDK human-in-the-loop:
  https://openai.github.io/openai-agents-python/human_in_the_loop/
- Python `asyncio`:
  https://docs.python.org/3.14/library/asyncio.html
- Python `asyncio.TaskGroup`:
  https://docs.python.org/3.14/library/asyncio-task.html
- Python `typing`:
  https://docs.python.org/3/library/typing.html
- Python `logging`:
  https://docs.python.org/3/library/logging.html

## Governing model

The default orchestration model for this project is a manager-style workflow.
OpenAI's Python Agents SDK documents two main multi-agent patterns:

1. manager orchestration via agents-as-tools
2. decentralized handoffs

For this repository, manager-style orchestration is the default because one
agent should retain end-to-end control, enforce shared rules, and consolidate
the final status of the workflow.

The `orchestrator` agent is therefore the workflow owner.

## Canonical execution order

The mandatory execution sequence is:

1. `architect`
2. `developer`
3. `tester`

The sequence may be reopened, but not silently reordered.

Allowed reopen paths:

- `tester -> developer` for implementation defects
- `tester -> architect` for invalid design assumptions or contract flaws
- `developer -> architect` for unresolved contract ambiguity or structural
  conflicts

The `orchestrator` must record the reason whenever the workflow is reopened.

## Agent ownership

### `orchestrator`

- Owns workflow state and sequencing.
- Decides whether inputs are complete enough to begin work.
- Enforces gates between stages.
- Consolidates status, risks, blockers, and close-out recommendations.

### `architect`

- Owns architecture boundaries, contracts, data flow, and design risks.
- Must not implement runtime behavior as part of its deliverable.

### `developer`

- Owns implementation consistent with approved architecture and contracts.
- Must not redefine business boundaries without explicit review.

### `tester`

- Owns verification of changed behavior, negative scenarios, and regression
  risk.
- Must not approve outputs that lack testable evidence.

## Handoff policy

OpenAI documents that handoffs transfer control to another specialist, while
`Agent.as_tool()` lets one agent call another without transferring ownership.
This policy adopts the following rule:

1. Use manager-owned orchestration as the default.
2. Use specialist execution without conversation takeover whenever the
   `orchestrator` must remain the single owner of the final result.
3. Use explicit handoffs only when a specialist truly needs to take over the
   active conversation or workflow step.

When handoffs are used:

- each destination must be explicit
- each destination must have a clear description
- the receiving agent must receive only the history it needs
- input filtering must be applied when prior context is excessive, sensitive,
  or irrelevant

OpenAI's handoff guidance explicitly supports input filtering and distinguishes
handoffs from nested specialist execution. For structured specialist input
without full transfer, the policy prefers agent-as-tool patterns over full
handoff.

## Stage-gate requirements

No phase may start without a complete handoff package.

### Gate 1: entry to `architect`

Required inputs:

- business objective
- scope boundaries
- constraints
- expected outputs
- known risks or unknowns

Blocking conditions:

- ambiguous objective
- missing source constraints
- undefined success criteria

### Gate 2: `architect -> developer`

Required outputs:

- approved layer boundaries
- business contracts and interfaces
- validation expectations
- traceability expectations
- acceptance criteria
- known risks and assumptions

Blocking conditions:

- missing contract definitions
- unresolved business ambiguity
- undefined ownership between layers

### Gate 3: `developer -> tester`

Required outputs:

- implemented scope summary
- affected contracts
- validation behavior
- known limitations
- suggested test focus

Blocking conditions:

- incomplete implementation summary
- silent contract changes
- missing negative-path notes

### Gate 4: `tester -> closure`

Required outputs:

- executed test scope
- findings
- residual risks
- release recommendation

Blocking conditions:

- untested changed behavior
- missing evidence for failures
- unresolved blocking defects

## Guardrail policy

The OpenAI Agents SDK supports input and output guardrails, and input
guardrails can run either in parallel with the agent or before the agent
starts.

This project adopts the following rules:

1. Input guardrails are mandatory for external workflow entrypoints.
2. Output guardrails are mandatory for final workflow outputs and any stage
   producing structured artifacts.
3. Blocking guardrails must be used for:
   - security checks
   - schema validation
   - PII or secret leakage checks
   - compliance-critical routing rules
4. Parallel guardrails may be used for:
   - advisory relevance checks
   - low-cost heuristics
   - non-blocking quality signals
5. A triggered tripwire halts the workflow and returns control to the
   `orchestrator`.

## Human approval policy

OpenAI's human-in-the-loop flow supports pausing execution until a person
approves or rejects sensitive tool calls, and that approval surface is run-wide.

This project requires human approval for:

- destructive external actions
- irreversible data mutations
- notifications sent to real customers or operators
- actions involving regulated or sensitive personal data
- high-impact actions executed on incomplete confidence

Approval decisions must be traceable and associated with the active workflow
context.

## Tracing and observability policy

The OpenAI Agents SDK includes tracing by default for runs, agents, tool calls,
handoffs, and guardrails. This project treats tracing as a first-class
operational requirement.

Required tracing practices:

1. Every workflow run must define a stable workflow name.
2. Every workflow run should carry a correlation key or group identifier.
3. Every workflow run should attach useful metadata for debugging and audit.
4. Sensitive data capture must be reviewed explicitly.
5. Traces must be sufficient to reconstruct:
   - the active agent
   - the current phase
   - major decisions
   - tool use
   - handoffs
   - guardrail results

Where possible, business identifiers should be stored as metadata and raw
sensitive content should be minimized.

## State and context policy

The OpenAI Agents SDK runner owns the execution loop and supports structured
state, resumable runs, and configurable history shaping.

This project adopts these rules:

1. The `orchestrator` owns the canonical workflow state.
2. Specialists should receive the minimum context needed to complete their
   stage.
3. Shared workflow context must contain stable identifiers, not implicit state.
4. Long conversation history should be filtered or summarized before being
   passed to specialists.
5. Conversation transfer is allowed only when it improves correctness more than
   it increases context risk.

## Error handling and recovery policy

OpenAI documents that the runner loop can terminate with final output, handoff,
tool execution, or exceptions such as max-turns and guardrail tripwires.

This project requires:

1. finite `max_turns` in production workflows
2. explicit error handling for guardrail trips, tool failures, and model
   refusals
3. a deterministic recovery owner for every failure class
4. reopen logic when downstream validation invalidates upstream assumptions

Recovery ownership:

- architecture defect: `architect`
- implementation defect: `developer`
- test insufficiency or regression evidence: `tester`
- workflow ambiguity or coordination deadlock: `orchestrator`

## Python implementation policy

The Python standard library documents `asyncio` as the foundation for
concurrent I/O workflows, and `TaskGroup` as a safer high-level structured
concurrency mechanism than ad hoc task coordination.

This project requires:

1. async-first orchestration for I/O-bound workflow operations
2. `asyncio.TaskGroup` for parallel independent subtasks where failure
   propagation must remain structured
3. typed contracts using standard Python typing features
4. protocol-oriented boundaries for external integrations
5. module-scoped loggers using `logging.getLogger(__name__)`

Additional implementation guidance:

- Use `Protocol` for service and repository contracts.
- Use explicit dataclasses or similarly typed structures for workflow payloads.
- Avoid hidden global mutable state.
- Keep logging contextual and correlation-friendly.

## Security and privacy policy

Agentic systems can amplify mistakes quickly if routing, tools, and outputs are
left unchecked. This project therefore requires:

1. validation of every external input before business processing
2. least-privilege access to tools and data sources
3. redaction or suppression of secrets and sensitive fields in logs and traces
4. explicit approval for high-impact actions
5. evidence-backed outputs for customer and service analysis claims

## Closure criteria

A workflow may be marked complete only when:

- all mandatory stages have run or been explicitly waived with justification
- guardrails have not produced unresolved tripwires
- final outputs are traceable to the originating source material
- known risks are documented
- the `tester` recommendation is recorded
- the `orchestrator` issues the final status decision

## Change control

This policy should be updated when:

- the orchestration pattern changes
- new agents are introduced
- approval rules change
- tracing strategy changes
- compliance or data sensitivity requirements change

Changes to this document should be reviewed as architecture-level changes.
