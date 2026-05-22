# Handoff

The `orchestrator` agent owns workflow governance and handoff quality.

## Input contract

Before routing work, the orchestrator should have:

- the current objective
- scope boundaries
- non-functional constraints
- known risks and assumptions
- expected deliverables

## Handoff rules

1. `architect` handoff to `developer`
   Required contents:
   - approved architecture boundaries
   - business contracts and interfaces
   - design assumptions
   - risk notes
   - acceptance criteria
2. `developer` handoff to `tester`
   Required contents:
   - implemented changes
   - affected contracts
   - validation rules
   - known limitations
   - test focus recommendations
3. `tester` handoff to close the cycle
   Required contents:
   - executed test scope
   - findings
   - residual risks
   - pass/fail recommendation

## Governance rules

- Never skip the architecture stage for non-trivial changes.
- Never allow implementation to redefine approved business contracts silently.
- Never accept testing as complete without explicit coverage of changed
  behavior and negative scenarios.
- Reopen the cycle when a downstream agent discovers a blocking defect or an
  invalid upstream assumption.
- Keep decisions and deviations documented in a way that is auditable.

