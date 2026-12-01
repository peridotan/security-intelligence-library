# Shared Environment Profile — Design v2.0 (proposal)

Status: owner approved staged design on 2026-12-01 JST. Canonical storage module implementation in progress; no consumer activation. 2026-12-01 JST.

## 1. Goal and boundaries

Register the environment once and use it in VID and TID. Keep the four tools' responsibilities: SIP overview/entry, SIL knowledge, TID investigation, VID triage. This is a user-defined set of analysis inputs, not an inventory/CMDB, a vulnerability assertion, an inferred ATT&CK relationship, or a risk score. No profile upload, telemetry, URL query values, external sync, cookies, or cross-device sharing. The four Pages paths share the peridotan.github.io origin. Any same-origin script can access localStorage; it is not an isolation boundary. Avoid confidential asset identifiers, secrets, hostnames, account identifiers, versions or quantities in this profile.

## 2. Current state (verified source)

- TID environment.js: `peridotan-security-environment-v1`, schema 1.0, platforms/products/technologies; small product and technology alias catalog; manual import from legacy VID watchlists. TID Environment Views and Investigation state have separate keys and remain untouched.
- VID app.js: `vulnerability-intelligence-watchlist-v0.9`; if absent, imports `kev-dashboard-watchlist-v0.7` and `emerging-risk-watchlist-v0.8`. Vendor/Product exact case-insensitive match; empty product means all products of that vendor. Current VID add-all replaces narrower entries. Existing watchlist keys and old matching results must be recoverable.
- TID currently states that products are shared with VID, but VID does not actually read the TID profile. Correct wording during rollout. Do not treat a successful old import as proof of synchronization.

## 3. Target design

Single canonical versioned store `peridotan-security-environment-v2`, vendored identical JS module in TID and VID, independently deployable. Data remains on the same browser/origin. TID is the full editor (platforms, vendor/products, technologies). VID exposes the shared products and a prominent direct link to the editor; VID no longer maintains independent product editing after migration. Provide quick access from VID and optionally SIP with no profile data in URL; SIL needs no profile editor. The TID editor should open via a dedicated settings anchor; preserve ordinary investigation and explicit overlay choices. Existing VID editor remains available until migration completes, avoiding surprise data changes. No change to app scoring or automatic actor-to-product inference.

Proposed schema:
```json
{
  "schema_version": "2.0",
  "revision": 1,
  "updated_at": "2026-12-01T00:00:00Z",
  "platforms": ["Windows"],
  "products": [{"vendor": "Microsoft", "product": "Windows"}],
  "technologies": ["PowerShell"]
}
```
Empty product means vendor-wide. Empty arrays are valid; an existing empty v2 profile is authoritative and must not trigger migration. Treat known aliases as explicit documented exact aliases only, never fuzzy auto-match. Preserve unknown values; display normalized suggestion where useful but retain original exact matching keys for VID legacy migration until equivalence is tested. Do not automatically collapse vendor-wide plus specific entries or infer additional products. No auto-mapping from Platform or Technology to CVE vendor/product. Distinguish exact raw match and explicit curated alias match in evidence. Vendor mismatch is a review candidate, not automatically corrected. TID direct match and overlays remain independent of VID filtering.

## 4. Migration and conflict handling

Before activation, inspect TID v1 and the effective VID legacy watchlist (v0.9 when present, including empty; otherwise the two older keys). Do not read old entries into a live v2 store. Show counts and previews, deduplication, source differences, vendor-wide versus product-specific overlap, and a warning about changes in match scope. For differing sets, show proposed union and allow explicit choice or editing before confirmation; never silently resurrect an intentionally deleted row. Preserve platforms and technologies from TID. An existing empty or divergent source may reflect intentional deletion. Never auto-merge divergent data. If no legacy data is found, a new empty profile may be initialized explicitly.

On confirmation validate schema, backup the exact effective input records in browser-local storage or allow a local JSON export, write v2 atomically as one localStorage value, read back and validate. Do not overwrite/delete legacy keys; never continuously mirror or import them. If a legacy input changes between preview and confirmation, require a fresh preview. If corrupt, unknown version, or blocked storage, do not replace it with empty; show a recoverable error, keep raw data untouched, allow export/repair. For existing v2 never auto-fallback to v1; report unsupported/corrupt v2 instead. For all clear operations explicitly confirm scope (all profile vs products only), save an empty v2 record with new revision, no legacy resurrection.

Use a local revision/freshness check before mutation; prefer Web Locks on the same origin when available, otherwise guard stale reads and disclose any concurrency limits. Reject/reload stale editor changes rather than silently overwrite a newer record. Handle cross-tab storage events and reload on return to a visible page. Avoid duplicate listeners. Changing profile invalidates only derived overlay/filter results where relevant, not source data, unrelated UI state, or explicit investigation history. Do not claim perfect atomic cross-tab conflict resolution if Web Locks are unavailable.

## 5. Consumer semantics

| Consumer | Reads | Effect |
| --- | --- | --- |
| TID | Platforms, Products, Technologies | Optional Environment Overlay and investigation context; evidence boundary unchanged |
| VID | Products only | Existing My Environment scope filters loaded KEV and Emerging records; missing mappings remain unknown |
| SIP | No profile values required | Link to full editor, optional local counts only if needed |
| SIL | None | Unchanged |

All remains the unfiltered view. My Environment is not proof of exposure; no matching CVE is not evidence of safety. Preserve article/Portal CVE intersection semantics and scope=all defaults for article links. Product selection must not modify source datasets or priority thresholds.

## 6. Staged implementation

1. Approve design and implement canonical storage/migration module, synthetic fixtures and tests without modifying consumers.
2. Add TID editor and VID shared-mode consumer with a disabled rollout activation until both versions are available. Legacy mode must not falsely claim shared state. Validate both deployments and use a deliberate migration confirmation as the activation boundary.
3. Add editor entry links and update docs; test real same-origin navigation, both directions, and same-origin multi-tab refresh.
4. Independent live E2E with disposable browser contexts and synthetic data. Keep existing 144 UI combinations, 102 article checks and 16 target checks independent; re-run actual current counts. Test that no network request, URL, or log contains profile values. Complete final acceptance only after operation QA and representative visual review.

## 7. Mandatory migration / operational QA

- fresh empty, only TID v1, only VID v0.9, absent v0.9 with older keys, explicitly empty v0.9 with older data; both identical, both divergent, vendor-wide plus specific, alias/punctuation/case differences, unknown vendor/product, no current CVE mapping;
- preview cancellation leaves bytes unchanged; explicit confirmation preserves platforms/technologies, creates valid revision; stale preview rejected; repeat load idempotent; deleted rows and intentionally empty profile never reimported;
- invalid JSON/unknown version/quota/storage blocked: no destructive overwrite, clear visible error;
- TID editor add/remove/clear then VID reload and cross-tab update; VID shared mode links to editor; no independent saves; preserve unfiltered All and article intersection;
- compare legacy VID exact-match sets with migration candidates; explicitly report deltas, no silent expansion or contraction;
- check stale concurrent writes, local export/import if provided, settings anchors, 320px through desktop and all presentation sizes/themes;
- profile stays local, no sensitive real data in test fixtures. Preserve original keys for rollback; rollback means explicit user decision, not silent import of obsolete data.

## 8. Decision requested

Owner approved one authoritative editor in TID, VID read-only product projection after migration, version 2 separate storage and explicit conflict-aware migration. No production profile mutation before consumer implementation and migration QA.

## 9. Canonical module (stage 1)

`design/shared-environment-v2.js` exports the local storage contract and read-only preview, explicit migration choice, exact raw backup/export, revision-checked save/clear, exact VID match comparator and storage/visibility subscription. Uses exact trim/case comparisons only; aliases remain a consumer review decision. Module does not automatically write on load and does not fetch network resources. In browsers lacking Web Locks, revision/raw comparisons detect stale state but cannot guarantee cross-tab atomicity. The Node fixture tests are only module acceptance, not production integration or a real migration. A failed activation with a conflicting backup requires explicit export/repair; it is never silently overwritten.

## 10. Public implementation and acceptance

VID v1.1.3 reader, TID v1.0.8 explicit activation and SIP v1.0.4 editor entry deployed. The TID candidate-to-live-VID operation test passed, including backup, explicit confirmation, cross-tab updates, deletion, and a synthetic network marker check. Independent production-only browser acceptance is pending; a live test selects a vendor with multiple products to verify a nonzero change in matching scope. The test uses disposable storage, no route overrides, and public dataset URLs. No user data migration is performed by QA. Custom edited migration selection is supported in the canonical module but the current UI offers union/TID/VID choices; edit after activation. Exact match only; no automatic alias inference.
