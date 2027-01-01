# Algerian Shared Library

**Design draft 0.1 · No runtime or published package yet**

A website, business application or AI model calls a stable operation. The library computes the answer using the capabilities, constraints and measured experience of the installation serving that call. A useful discovery at one site can become a tested option for other sites.

For example, two merchants ask the same question through `catalog.resolve@1`. One stores individual items and tracks packaging separately. The other sells only sealed cartons, and its supplier changed carton sizes last month. A correct answer depends on the merchant, catalog revision and transaction date. The reusable discovery might be a better way to detect a pack change. The merchants keep their prices, orders and customer histories private.

[Foundation](#foundation) · [Primitives](#primitives) · [Invocation](#invocation) · [Learning and transfer](#learning-and-transfer) · [First validation](#first-validation)

## Foundation

The unit of specialization is **one installation at a known revision**. Its operational model describes which tasks it can perform, which implementations work under its current conditions, and what evidence supports each choice. A small table of rules and measurements can implement this model. A learned predictor is optional.

The library has three responsibilities.

1. **Serve the host.** Use its versions, data meanings, available services and resource limits to choose and execute a valid computation. Return a useful result or identify the exact missing fact.
2. **Improve locally.** Measure outcomes against the host's current implementation. Retain improvements only within the conditions supported by evidence. These can improve correctness, reduce computation or enable an additional service.
3. **Improve the shared library.** Extract a reproducible method, applicability conditions and counterexamples. Review and test them independently. Each receiving installation decides whether that method helps locally.

### Boundaries

| Owner | Owns | Can change |
| --- | --- | --- |
| Shared library | Route contracts, reusable engines, composition rules, test cases and reviewed releases | Available methods and supported capabilities |
| Host adapter | Mapping from native fields and functions to typed inputs, units, permissions and revision identifiers | How this installation supplies facts and performs approved actions |
| Installation | Private records, configuration, measured outcomes, local policy and active versions | Which eligible strategy serves each workload |
| Caller | Intent, supplied inputs and acceptable budget within granted rights | What to request |

An AI model, a website handler and a scheduled job can use the same contract. Calling a route confers no extra permissions. Shared routes are logical identifiers. A deployment may expose them as in-process functions, HTTP endpoints or model tools without a central service.

### Algerian context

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

## Invocation

The following JSON illustrates the proposed transport-independent interface. The host supplies identity, permissions and snapshot references through trusted bindings.

```json
{
  "request_id": "demo-17",
  "route": "catalog.resolve@1",
  "as_of": "2026-12-12",
  "inputs": {
    "text": "زوج كراتن X17",
    "supplier_ref": "S4"
  },
  "limits": {"deadline_ms": 200}
}
```

The route resolves a product and quantity in base units. It never places an order. In this synthetic fixture the parser recognizes two cartons. Merchant A has one valid mapping of 12 pieces per carton.

```json
{
  "request_id": "demo-17",
  "status": "ok",
  "output": {"sku": "X17", "quantity": 24, "unit": "piece"},
  "evidence": ["parse-17", "catalog-A-42/pack-S4-X17"],
  "missing": [],
  "strategy": "dated-pack-lookup@1",
  "snapshot": "A-42"
}
```

Merchant B's supplier changed from 12 to 10 pieces on 1 December 2026. The same input returns 20 for December and 24 for November. If both records cover December and the shipment lot is unknown, return `needs_input` with `lot_ref` if it can distinguish them. If no available fact can resolve the conflict, return `conflict`. Never choose the newest row solely because it is newer.

| Status | Caller behavior |
| --- | --- |
| `ok` | Use the result within the reported scope |
| `needs_input` | Supply the named missing information |
| `conflict` | Resolve contradictory evidence before relying on a value |
| `unsupported` | Inspect missing host capabilities or incompatible versions |
| `denied` | Stop without exposing restricted details |
| `budget_exceeded` | Retry only with an authorized budget or defer |
| `failed` | Inspect the local trace and retry only if safe |

Only `ok` carries an actionable answer. Breaking changes to meaning, units, effects or required fields require a new route major version. A strategy can change independently while satisfying the same contract.

### Execution and reuse

1. Authorize the route, bind the host snapshot and validate typed inputs.
2. Find permitted strategies whose version, data and resource requirements hold. Return the specific blocking reason if none qualify.
3. Prefer the verified baseline until comparative evidence exists. Among qualifying alternatives, apply the host's ordered objectives, such as correctness first, then latency, then cost.
4. Execute the graph, verify output invariants and record the selected path. If a required revision changes during execution, retry within budget or fail without returning stale data.
5. Link subsequent corrections or confirmed outcomes to the invocation. Keep unconfirmed predictions separate from labels.

Cache only pure computations. Include installation and access scope, route and strategy versions, normalized inputs, effective time and all relevant dependency revisions in the key. Reauthorize reads. If a dependency cannot be tracked reliably, skip reuse. Keep the first release read-only. Future write routes require separate authorization, explicit effects and duplicate prevention.

## Learning and transfer

### What can improve

| Host objective | Local change | Evidence needed |
| --- | --- | --- |
| More accurate user answers | Resolve pack sizes against dated records | Independently confirmed quantities and unresolved cases |
| Less infrastructure work | Replace repeated scans with a revision-aware index | Identical answers, lower total cost including index maintenance |
| Better user interaction | Ask for the one fact that distinguishes remaining candidates | Fewer clarification turns without more wrong resolutions |
| Additional service | Compose resolution and historical comparison into a pack-change warning | Confirmed changes detected, false alerts and missed changes |

### Local evaluation

Compare a candidate and the current baseline on the same eligible requests. Split historical cases by time. Keep later outcomes out of the selection process. Report wrong answers, unresolved requests and coverage separately so abstaining on every hard case cannot appear to improve accuracy.

Define the minimum sample, acceptable error, resource ceiling and required gain before testing. Count setup, storage, verification and fallback costs. Retain the baseline when evidence is insufficient. Run challengers without side effects, then enable a limited rollout and revert on regression. Recheck the affected decisions after a schema, software, catalog or workload change.

### From one installation to another

1. A host identifies a repeatable improvement or failure. Local operation continues even if sharing is disabled.
2. With opt-in approval, export a minimal reproducible contribution. Replace private examples with synthetic fixtures. Exclude raw logs, secrets, customer identifiers and merchant-specific mappings.
3. Review the proposed method and test it against positive cases, incompatible hosts and known failures. Record rejected conditions as well as successes.
4. Publish a versioned candidate with its compatibility predicate and rollback target. A shared release never silently activates a local policy.
5. A receiving host checks compatibility and compares the candidate with its own baseline. It may accept, narrow the predicate or reject it.

For example, a dated index can help a large catalog with reliable change events. A small store that replaces spreadsheets without revision markers may spend more rebuilding that index than it saves. The second store can adopt the date-resolution rule while continuing to scan its source locally. The reusable result includes the conditions under which indexing fails to pay off.

## First validation

Build one read-only route, two adapters and two strategies. Use a dated SQL catalog and a spreadsheet snapshot. Compare a direct scan with an indexed lookup. Use the same parser in both strategies to isolate the lookup effect.

| Synthetic check | Required observation |
| --- | --- |
| A and B receive the December example | A returns 24, B returns 20, no cross-host cache reuse |
| B receives the November request | B returns 24 despite the later supplier change |
| B has overlapping records | No guessed quantity, request a discriminating fact or report conflict |
| A changes its pack from 12 to 8 in a new revision | The next applicable call returns 16, even after warming the cache |
| Adapter loses a required field | Disable the affected strategy and report the missing prerequisite if no fallback qualifies |
| Candidate returns faster but wrong answers | Reject it and preserve the baseline |
| Receiver lacks reliable revision tracking | Reject persistent index reuse, retain correct scan behavior |
| Sharing is disabled | No contribution leaves the host and the local route still works |

**Exit condition.** Demonstrate one method discovered on A, independently replayed on B, and accepted or rejected for a measured reason. Publish the comparison with fixture revisions, workload sizes, errors, coverage, p95 latency, memory and total maintenance cost. Passing synthetic cases establishes contract behavior only. Claims about field performance require real deployment evidence.
