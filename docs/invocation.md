# Invocation and compatibility

## Eligibility before optimization

The transport must distinguish request and response directions. Validate incoming calls against `#/$defs/request` and returned messages against only the three response branches. The combined schema is for mixed transcripts.

A host binds each call to one authenticated installation and access scope. Callers may request a route, never their own permissions, strategy or snapshot. Discovery returns only visible routes, their contract versions, effects and required input fields.

A proposed strategy manifest declares its route major, immutable engine versions, supported adapter and schema versions, mandatory fields, effects, resource bounds and invalidation requirements. Treat an unrecognized version as unsupported until tested. Do not infer compatibility from a similar product name or newer version number.

| Example strategy | Eligibility beyond read access | If unavailable |
| --- | --- | --- |
| Dated scan | Adapter supplies a consistent snapshot with supplier, SKU, positive pack size and validity dates | Return unsupported if no equivalent method is available |
| Persistent index | All scan conditions plus a trustworthy revision token covering every source change and a matching index revision | Scan a fresh snapshot if budget permits |

A supported host may still lack a record for one request. Missing facts, conflicting facts and missing host capabilities have different results.

## Message examples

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

## Execution and reuse

1. Authorize the route, bind the host snapshot and validate typed inputs.
2. Find permitted strategies whose version, data and resource requirements hold. Return the specific blocking reason if none qualify.
3. Prefer the verified baseline until comparative evidence exists. Among qualifying alternatives, apply the host's ordered objectives, such as correctness first, then latency, then cost.
4. Execute the graph, verify output invariants and record the selected path. If a required revision changes during execution, retry within budget or fail without returning stale data.
5. Link subsequent corrections or confirmed outcomes to the invocation. Keep unconfirmed predictions separate from labels.

Cache only pure computations. Include installation and access scope, route and strategy versions, normalized inputs, effective time and all relevant dependency revisions in the key. Reauthorize reads. If a dependency cannot be tracked reliably, skip reuse. Keep the first release read-only. Future write routes require separate authorization, explicit effects and duplicate prevention.

## Catalog contract details

The [schema](../contracts/catalog.resolve.v1.schema.json) validates each request or response independently. The caller checks that the response echoes the request ID. Use calendar dates in the host's business calendar. A row applies from its start date inclusive until its end date exclusive. A null end means open-ended. Reject invalid intervals during adapter ingestion.

Match supplier and SKU exactly after parsing. Use the requested lot when provided. No matching row means the caller needs a verified pack mapping. Equal active sizes agree. Different active sizes require a lot only if every lot has a single known size and the caller has not supplied one. Otherwise report conflict. Never infer a missing size from another merchant.

For this read-only example, quantity is a positive integer in pieces. The success envelope requires evidence, strategy and snapshot references. Failures carry only a request ID, status and, for clarification, the missing field names. Keep private diagnostic traces local. Reject malformed requests at the transport boundary before calling the route. Map unexpected execution errors to `failed`.

The examples bind the phrase to a synthetic parse. The schema cannot establish whether a parser understood Darija, whether evidence is true or whether the caller has permission. Those checks belong to the host.

[Overview](../README.md) · [Evaluation](transfer.md)
