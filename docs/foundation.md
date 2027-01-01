# Foundation and primitives

The unit of specialization is **one installation at a known revision**. Its operational model describes which tasks it can perform, which implementations work under its current conditions, and what evidence supports each choice. A small table of rules and measurements can implement this model. A learned predictor is optional.

The library has three responsibilities.

1. **Serve the host.** Use its versions, data meanings, available services and resource limits to choose and execute a valid computation. Return a useful result or identify the exact missing fact.
2. **Improve locally.** Measure outcomes against the host's current implementation. Retain improvements only within the conditions supported by evidence. These can improve correctness, reduce computation or enable an additional service.
3. **Improve the shared library.** Extract a reproducible method, applicability conditions and counterexamples. Review and test them independently. Each receiving installation decides whether that method helps locally.

## Boundaries

| Owner | Owns | Can change |
| --- | --- | --- |
| Shared library | Route contracts, reusable engines, composition rules, test cases and reviewed releases | Available methods and supported capabilities |
| Host adapter | Mapping from native fields and functions to typed inputs, units, permissions and revision identifiers | How this installation supplies facts and performs approved actions |
| Installation | Private records, configuration, measured outcomes, local policy and active versions | Which eligible strategy serves each workload |
| Caller | Intent, supplied inputs and acceptable budget within granted rights | What to request |

An AI model, a website handler and a scheduled job can use the same contract. Calling a route confers no extra permissions. Shared routes are logical identifiers. A deployment may expose them as in-process functions, HTTP endpoints or model tools without a central service.

## Algerian context

Support Arabic, French, Darija and mixed-script inputs without discarding the original expression. Preserve explicit units, currency scales, supplier references and effective dates. A local convention must have a declared scope. For example, an ambiguous spoken amount remains unresolved until the host can establish its scale. Locale alone cannot establish the meaning of a price or carton.

## Primitives

| Primitive | Minimum representation | Role |
| --- | --- | --- |
| Fact | value, type, unit, source, validity interval, revision | Separates observed values from assumptions and stale records |
| Host snapshot | installation scope, software and schema versions, adapter revision, available operations, resource limits, data revisions | Describes the environment for one invocation |
| Adapter | native interface, supported versions, mappings, permitted effects | Connects existing software without changing its data model |
| Route | name, major version, input and output schemas, semantics, effects, failure states | Defines the promise a caller can rely on |
| Engine | immutable implementation ID, typed inputs and outputs, preconditions, resource requirements | Performs one computation |
| Strategy | versioned graph of engine calls, typed edges, guards, fallback and budget | Implements a route by combining methods |
| Policy | allowed operations, hard constraints, ordered objectives, baseline | Chooses among eligible strategies |
| Invocation | request ID, route, inputs, effective time, limits | Binds a request to trusted caller scope and a snapshot |
| Result | status, output, supporting facts, missing facts, strategy and snapshot references | Makes an answer inspectable |
| Outcome | invocation reference, observed result, measurement source, timestamp, costs | Records what actually happened after execution |
| Specialization | context predicate, route, preferred strategy, evidence, expiry, previous version | Captures a reversible local decision |
| Contribution | proposed change, compatibility predicate, synthetic cases, counterexamples, benchmark and provenance | Makes a discovery independently testable elsewhere |

A **capability** exists when at least one permitted strategy can satisfy a route contract on the current host. Discovery lists available routes and explains unavailable ones. A missing input for a particular request does not disable the whole route.

### Composition rules

- Connect outputs to inputs only when type, unit, scope and time semantics agree. Conversions are explicit engine calls.
- For the first implementation, use acyclic graphs. Nested calls inherit the caller's scope and consume one shared deadline and cost budget. Reject cycles before execution.
- Eliminate incompatible or unauthorized strategies before ranking. Unknown compatibility requires a check or a safe baseline.
- A fallback must preserve the same contract. A cheaper approximation requires explicit permission in that contract.
- New compositions can become named services after review of their contract, effects and tests. Local discovery alone cannot publish a route.

## What stays portable

Keep regional conventions in versioned mappings and fixtures. Keep installation facts in the adapter. Keep reusable computations independent of both. For example, interval selection can serve a packaging rule, a software compatibility window or a delivery schedule. Each route defines its own calendar and boundary conventions.

| Application | Shared computation | Private inputs | Outcome to measure |
| --- | --- | --- | --- |
| Storefront | Resolve units valid on a date | Supplier history and SKU mappings | Correct quantities per confirmed order |
| Website infrastructure | Choose an eligible image transformation | Installed codecs, device mix and CPU limits | Bytes and p95 latency at a fixed quality floor |
| Workshop | Rank compatible replacement candidates | Local inventory, dimensions and machine revision | Confirmed fits and false matches |

Only the storefront example has fixtures. The other rows illustrate possible uses. A route needs its own correctness criteria before it can share a strategy.

[Invocation](invocation.md) · [Overview](../README.md)
