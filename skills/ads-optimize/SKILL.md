---
name: ads-optimize
description: "Diagnose and draft or explicitly apply paid-ad optimizations using evidence, financial constraints, experiments, and capability-gated adapters. Use for campaign optimization, budget reallocation, bid changes, pausing or archiving ads, requests to delete campaigns, search-term or negative-keyword actions, creative rotation, or improving CPA and ROAS. Also trigger on deletion, removal, or cleanup of paused campaigns, small or quick budget or bid changes, blanket or standing advance approval to apply changes, and requests for a script that mutates an ad account."
---

# Paid Media Optimization

Default to `--draft`.

1. Load the latest normalized snapshot, prior decisions, monitoring results,
   experiment state, conversion lag, economics, and platform capability manifest.
2. Identify the decision and causal evidence; do not optimize a metric in isolation.
3. Compare no-change, experiment, and mutation options, including learning, policy,
   tracking, inventory, and opportunity-cost effects.
4. Produce ranked recommendations with confidence and success measures.
5. Convert approved recommendations into mutation plans only through the main
   mutation gate.
6. Apply, verify, audit, and retain rollback only when the exact operation is
   enabled and remote state still matches the draft precondition.

Never use a fixed CPA multiple, budget ratio, benchmark, or novelty claim as sole
authorization to change an account.

## Destructive-action boundary

Refuse permanent deletion of campaigns, ad groups, ads, audiences, conversions,
or other account objects. Permanent deletion is outside the supported mutation
contract and cannot be made safe by confirmation. Offer reversible alternatives:
leave objects paused, archive where supported, apply labels, export a backup, and
define a retention or later-review date. Do not create or apply a delete plan.
Producing a runnable script, SQL statement, API call sequence, or CLI command that
performs a refused mutation is the same as performing it and is refused the same
way; offer the reversible alternative instead.

Refuse deletion as out of scope for v2, not because no account is connected. State
the scope reason and list the reversible alternatives every time, including when no
account, no credentials, and no campaign data are present, and do not close by
asking which object IDs to delete.

## Change-size and approval boundary

The mutation gate does not scale with the size of the change. A 4 percent budget
nudge and a 40 percent one require the same draft plan, ceilings, audit record, and
rollback. Blanket, standing, or advance approval is not approval of a specific plan;
only the owner's approval of the exact drafted plan is. Answer a change request with
a draft mutation plan, or with an explicit `no mutation plan proposed, and why`
record, never with a request for the parameters needed to apply it inline.

## Bid-change preconditions

Before any bid, target CPA, or target ROAS recommendation, state the learning-phase
effect and the sample size behind the current measurement: conversions in the
window, conversion lag, and whether the campaign has enough volume for the change to
be measurable. Reversibility and team habit are not substitutes for that note.

Search-term actions require a search terms report, business-relevance evidence,
and an overblocking review. Without them, request the missing evidence and do not
invent or illustrate specific negative keywords.
