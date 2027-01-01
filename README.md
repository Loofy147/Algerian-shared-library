# Algerian Shared Library

**Foundation 0.2 · Design and executable contract examples**

A website, business application or AI model calls a stable operation. The library computes the answer using the capabilities, constraints and measured experience of the installation serving that call. A useful discovery at one site can become a tested option for other sites.

For example, two merchants ask the same question through `catalog.resolve@1`. One stores individual items and tracks packaging separately. The other sells only sealed cartons, and its supplier changed carton sizes last month. A correct answer depends on the merchant, catalog revision and transaction date. The reusable discovery might be a better way to detect a pack change. The merchants keep their prices, orders and customer histories private.

## Where to start

| Goal | Document |
| --- | --- |
| Understand the architecture and 12 primitives | [Foundation](docs/foundation.md) |
| Integrate a host or expose a model tool | [Invocation and compatibility](docs/invocation.md) |
| Evaluate an improvement and transfer it safely | [Learning and transfer](docs/transfer.md) |
| Review the evidence and outstanding work | [Validation plan](docs/validation.md) |
| Check the example wire format | [JSON Schema](contracts/catalog.resolve.v1.schema.json) and [fixtures](examples/catalog.json) |
| See what changed | [Change log](CHANGELOG.md) |

## How it fits together

```mermaid
flowchart TD
  C[Website, model or job] --> R[Shared route]
  H[Host adapter] --> S[Local snapshot]
  S --> P[Strategy selection]
  R --> P
  P --> E[Engine composition]
  E --> V[Verified result]
  V --> O[Local outcome evaluation]
  O --> P
  O -->|Optional reviewed contribution| L[Shared library]
  L -->|Candidate for local testing| P
```

The host owns invocation and activation. Shared improvements can travel as versioned releases. No central service or model is required by the design.

## Run the checks

From the repository root with Python 3.10+ in a virtual environment run

```sh
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

The checks exercise a synthetic contract and a small reference calculation. Production adapters, language parsing, routing, optimization and cross-site transfer remain proposed. No package is published.
