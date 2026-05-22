# document_processor


`document_processor` is a professional Python 3.14 scaffold for a document
processing system based on a formal three-layer architecture, designed for
students of Universidad de La Salle, leveraging the Codex tool to facilitate
learning, implementation, and best practices in software engineering.


## Architecture

This project uses three explicit layers:

1. `presentation`
   Contains only the user-facing structure. In this scaffold it is intentionally
   empty except for package placeholders.
2. `business`
   Contains domain models, use-case contracts, business services, and input
   validation rules.
3. `data`
   Contains the structure for repositories, data sources, and mappers used to
   integrate persistence and external document sources.

## Project goals

- Process data extracted from PDF sources.
- Analyze customers and their subscribed services.
- Provide a clean base for a multi-agent workflow with `orchestrator`,
  `architect`, `developer`, and `tester`.
- Enforce typing, clean separation of concerns, and testability.

## Key standards

- Python 3.14
- PEP 8 and Pythonic style
- Async-first contracts
- Mandatory typing
- Input validation
- Coverage target >= 90%
- Unit and integration test structure

## Directory overview

```text
docs/
src/document_processor/
  presentation/
    gui/
    viewmodels/
  business/
    domain/
    use_cases/
    services/
    contracts/
    validators/
  data/
    repositories/
    datasources/
    mappers/
  agents/
    orchestrator/
    architect/
    developer/
    tester/
  skills/
    pdf_intake/
    customer_profiling/
    service_mapping/
    quality_assurance/
    reporting/
  shared/
    exceptions/
    types/
    constants/
tests/
  unit/
  integration/
```

## Notes

- The `presentation` layer is deliberately left empty.
- PDF extraction is represented only through contracts and interfaces.
- Agent and skill folders are documentary scaffolds with prompts and templates.
