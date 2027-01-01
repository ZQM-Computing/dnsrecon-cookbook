# Authorized DNS inventory with DNSRecon

This page describes a defensive operating pattern for DNSRecon: enumerating DNS records for zones the operator owns or is explicitly authorized to review. It is
written for operators reviewing their own attack surface. It does not describe
how to investigate, probe, or collect information about systems belonging to
anyone else, and every example identifier in this cookbook is synthetic, using
reserved example domains and documentation address ranges.

## Authorization and scope record

Before any run, write down the scope in a record that a reviewer can audit
later. Name the assets in scope by identifier, the person or team that owns
them, the approver who authorized the review, the date range in which the
review may run, and the question the review is meant to answer. Authorization
to review one domain or address range does not extend to a subsidiary, a
vendor, a customer, or a similarly named organization; each needs its own
record. If ownership of an identifier cannot be established from the asset
register, registrar account, or cloud account, leave it out of scope until it
can. Keep the scope record with the results, because findings without their
authorization context cannot be shared, retained, or defended later.

## Building the own-asset inventory

Use the zone export from the authoritative DNS provider as the ground truth and treat enumeration output as a second view of the same zone. Record record type, name, value, time-to-live, and the change ticket or owner that explains each entry. Defensive findings are usually mundane and important: forgotten test names, mail records pointing at decommissioned providers, text records left by a finished verification, and delegations to services the organization no longer uses.

## Rate limits and source etiquette

Public sources and APIs are shared infrastructure with published limits.
Configure conservative request rates, honor provider quotas and terms, cache
results instead of re-querying, and stop when a source signals throttling
rather than retrying aggressively. API keys belong in the operator's secret
store, never in this repository, in shell history shared with others, or in
result files; record only that a keyed source was enabled and who owns the
key. Schedule recurring reviews at a cadence the sources can sustain, and
prefer a complete review of a narrow scope over a partial sweep of everything.

## Data handling and retention

Results describe the organization's own exposure, which makes them sensitive
even though every input was public. Store them with access limited to the
teams that own the findings, encrypt them at rest where the platform supports
it, and set a retention period tied to the review cadence: long enough to diff
against the next review and to prove a finding was remediated, short enough
that stale inventories do not accumulate. Redact personal data that is not
needed for remediation before sharing summaries, and never publish raw result
files. When retention expires, delete results and the scope record together,
or archive both under the same access rules as incident records.

## Validation against known assets

Validate by confirming that a handful of known records, including the apex address record and the mail exchanger records, appear exactly as the zone export describes, and that a name deleted in a previous change does not reappear as current. Where resolvers disagree, record which resolver answered and treat the authoritative provider's answer as decisive for ownership questions.

## False-positive triage

Wildcard records make invented names appear to exist, cached answers outlive a change, and split-horizon configurations return different answers inside and outside the network. Triage by comparing against the zone export, checking time-to-live expiry, and asking the zone owner before classifying a record as unauthorized. Each candidate ends as expected, stale, vendor-required, or unexplained.

## Failure modes

Rate limiting by resolvers, truncated responses, and zone-transfer refusals are normal failure modes; a refused transfer is a correctly configured server, not an obstacle to work around. Record the resolver used, query volume, response codes, and which record types were checked, so the next review can distinguish a real change from a different vantage point.

## Reporting

Report findings as inventory deltas with owners and dates: what is newly
visible, what disappeared, what remains unexplained, and what was confirmed
expected. State coverage honestly, including sources that failed, quotas that
truncated results, and scopes that were excluded. A short report that a
service owner can act on is worth more than a raw dump, and every unexplained
item should leave the review with a named owner and a follow-up date. Close
the loop by re-running the same scope after remediation and recording that
the finding is gone, rather than assuming the fix worked.
