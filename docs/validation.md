# Validation plan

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

## Evidence boundary

The [fixtures](../examples/catalog.json) supply parsed values and rows directly. The [tests](../tests/test_contract.py) check envelope shape, date and lot semantics, supplier isolation, arithmetic and the documentation examples. Separate host snapshots demonstrate different correct answers. No cache, authorization layer, adapter, learned policy or network transfer runs in these tests.

## Remaining acceptance work

1. **Adapter parity.** Load the same records through SQL and spreadsheet adapters. Reject missing required columns and invalid intervals. Verify the same decisions with reordered rows.
2. **Runtime isolation.** Warm the cache, switch tenants and access scopes, revoke access, and change revisions during execution. Verify no stale or unauthorized answer crosses a boundary. Force cancellation and exhausted deadlines.
3. **Evaluation.** Compare scan and index on identical inputs, including build and update costs. Inject a faster incorrect strategy and verify rejection. Confirm suspension when the previous strategy is also ineligible.
4. **Transfer.** Verify sharing defaults to off. Inspect a synthetic contribution for private fields. Replay on a compatible and an incompatible receiver and record both decisions. Test local operation during disconnected use.

[Overview](../README.md)
