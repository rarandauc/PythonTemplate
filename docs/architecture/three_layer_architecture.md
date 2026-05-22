# Three-Layer Architecture

## Overview

This scaffold follows a formal three-layer architecture:

1. `presentation`
   Owns user interaction concerns only.
2. `business`
   Owns domain rules, application orchestration, validation, and contracts.
3. `data`
   Owns data access concerns, external source integration, and mapping.

## Dependency direction

The intended direction is:

`presentation -> business -> data`

The business layer defines the rules and contracts that the system depends on.
The data layer provides the concrete implementations in future iterations.

## Design constraints

- Keep controllers, views, and event handlers thin.
- Do not place business rules in `presentation` or `data`.
- Do not place ORM models in the domain.
- Validate every external input before it reaches business logic.
- Keep async boundaries explicit.
- Preserve traceability from PDF source to business findings.

## Business scope for this project

The business layer is expected to support:

- document intake requests
- PDF extraction orchestration through contracts
- customer identification
- service classification
- evidence capture
- confidence scoring
- reporting input preparation

## Security baseline

- Validate file types and file paths.
- Avoid implicit trust in extracted text.
- Keep personally identifiable information isolated and traceable.
- Record business evidence for every relevant classification.

