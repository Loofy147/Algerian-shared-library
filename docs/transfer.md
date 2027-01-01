# Learning and transfer

## What can improve

| Host objective | Local change | Evidence needed |
| --- | --- | --- |
| More accurate user answers | Resolve pack sizes against dated records | Independently confirmed quantities and unresolved cases |
| Less infrastructure work | Replace repeated scans with a revision-aware index | Identical answers, lower total cost including index maintenance |
| Better user interaction | Ask for the one fact that distinguishes remaining candidates | Fewer clarification turns without more wrong resolutions |
| Additional service | Compose resolution and historical comparison into a pack-change warning | Confirmed changes detected, false alerts and missed changes |

## Local evaluation

Compare a candidate and the current baseline on the same eligible requests. Split historical cases by time. Keep later outcomes out of the selection process. Report wrong answers, unresolved requests and coverage separately so abstaining on every hard case cannot appear to improve accuracy.

Define the minimum sample, acceptable error, resource ceiling and required gain before testing. Count setup, storage, verification and fallback costs. Retain the baseline when evidence is insufficient. Run challengers without side effects, then enable a limited rollout and revert on regression. Recheck the affected decisions after a schema, software, catalog or workload change.

## From one installation to another

1. A host identifies a repeatable improvement or failure. Local operation continues even if sharing is disabled.
2. With opt-in approval, export a minimal reproducible contribution. Replace private examples with synthetic fixtures. Exclude raw logs, secrets, customer identifiers and merchant-specific mappings.
3. Review the proposed method and test it against positive cases, incompatible hosts and known failures. Record rejected conditions as well as successes.
4. Publish a versioned candidate with its compatibility predicate and rollback target. A shared release never silently activates a local policy.
5. A receiving host checks compatibility and compares the candidate with its own baseline. It may accept, narrow the predicate or reject it.

For example, a dated index can help a large catalog with reliable change events. A small store that replaces spreadsheets without revision markers may spend more rebuilding that index than it saves. The second store can adopt the date-resolution rule while continuing to scan its source locally. The reusable result includes the conditions under which indexing fails to pay off.

## Decision record

Record the route, candidate and baseline IDs, compatibility predicate, snapshot revisions, workload window, metrics, acceptance thresholds, decision, reviewer, expiry and rollback target. Keep each record scoped to one host. A rejected candidate may still supply a useful regression case.

1. **Proposed → shadow.** Reproduce the example and validate eligibility. Run on equivalent inputs without serving the candidate's result.
2. **Shadow → limited rollout.** Require the minimum labeled sample and every safety and correctness gate. Missing evidence keeps the baseline active.
3. **Limited rollout → active.** Require the declared gain on held-out traffic with comparable workloads. Limit shadow costs separately.
4. **Any enabled state → suspended.** Revoke eligibility when dependencies change, the decision expires or a guard fails. Revalidate the baseline against the new snapshot before restoring it. If neither strategy qualifies, report the blocking condition.

## Worked decision, hypothetical

A store requires exact equivalence on 1,000 labeled requests and at least 15% lower total CPU time. Its baseline consumes 100 seconds. An index consumes 65 seconds for lookups and 25 for maintenance. The 10% net gain fails the threshold. A receiver with no revision token rejects the persistent index before benchmarking. Neither decision prevents sharing an independently verified date-boundary fix.

These figures illustrate a rule, not measured performance. Set thresholds per route and workload. A contribution contains a reviewed method and synthetic evidence. It cannot grant permissions or activate itself.

[Overview](../README.md) · [Validation](validation.md)
