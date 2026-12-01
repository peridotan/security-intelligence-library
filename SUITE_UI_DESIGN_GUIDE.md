# Security Intelligence Suite UI Design Guide v1.0

Status: approved design direction, 2026-12-01 JST. Four consumer implementations merged on 2026-12-01 JST; independent live UI QA passed 144/144 on 2026-12-01 (run 46590212001). Existing all-article and target E2E passed 102/102 and 16/16 (run 46589046636). Representative screenshot review identified small contrast improvements; full detail-page visual review is not exhaustive.

Basis: owner-reviewed `security-intelligence-suite-ui-preview.html` (four-site interactive design prototype). The prototype uses sample data; production implementations preserve real content and existing behavior.

## 1. Roles and visual hierarchy

SIP is the overview; SIL is the knowledge base; TID is the investigation tool; VID is the vulnerability triage tool. Keep the same global chrome, then prioritize the task on each page. Do not duplicate large navigation cards. No independent scoring, data collection changes, or evidence inference in this UI phase.

## 2. Design tokens

Canonical CSS: [suite-ui-v1.css](design/suite-ui-v1.css). Vendor a local copy or embed the identical marked block at build time; never introduce runtime dependency on another site's deployment. Site-specific adapters may override layout or map existing CSS variables. The reference block is versioned and changes require regression QA.

| Token | Light | Dark |
| --- | --- | --- |
| Background | #F4F6F9 | #111B28 |
| Card | #FFFFFF | #1B2A39 |
| Text | #18283B | #EDF3F9 |
| Secondary text | #536578 | #B4C3D4 |
| Border | #DBE3EB | #3B4C5E |
| Primary | #17365D | #9CC9ED |
| Link | #245B89 | #A8D1F5 |
| Soft surface | #E9EFF6 | #233B51 |

Accent: SIP #17365D, SIL #32689B, TID #68609C, VID #287D68. Use accents sparingly for section markers, not full-page tints. Preserve risk/warning and existing state semantics; do not use accent color as a risk indicator. Active nav remains navy with white text in both themes.

## 3. Layout

- Content and global header: max 1500px; desktop horizontal gutters 20px, narrow screens 10px.
- Single compact common chrome (nominal 56px at standard size, may grow for accessibility), four links ordered SIP / SIL / TID / VID; mark exactly one current site using aria-current.
- Header controls: repository, standard/large/xlarge font control, light/dark. Tool-specific reload/reference controls belong near the relevant page header, not duplicated in nav.
- Site heading approximately 26px (mobile 21px); section 18px; card 15px; body 14px; supplementary 12px. SIP may use compact 10–14px metadata/summary hierarchy where necessary to preserve its one-screen purpose, with enlargement and full text available. SIL reading pages preserve article typography.
- Card radius 10px; typical padding 12–16px, gap 12px. Compact overview may reduce to 6–10px.
- At <=1050px wrap navigation below tools; <=760px use two-by-two navigation and stack major panels. Allow vertical scroll for narrow screens/enlarged text, never horizontal page overflow or clipped controls. Avoid hiding content solely to force fit.

## 4. Local presentation preferences

Reuse existing Suite font storage key `peridotan-security-suite-font-size-v1` with values standard / large / xlarge and factors 1 / 1.15 / 1.30. Preserve existing preferences and handle unavailable localStorage gracefully. For the new dark/light preference use `peridotan-security-suite-theme-v1` with light / dark; default light. Rollout is staged, so theme is only shared by sites that implement this contract. The keys hold presentation settings only; no environment data, network transmission, or synchronization service.

## 5. Rollout order and acceptance

1. SIP: common compact header, repository link, font controls and theme, 1500px shell. Preserve overview and data freshness/failure state, article/review links and CVE/ATT&CK handoffs.
2. TID: smaller title and compact investigation setup; preserve search, explicit investigation start, lenses, overlays, evidence and result flow.
3. VID: neutral background, compact header and view/scope controls; preserve population distinctions, triage, Watchlist, filtering and state semantics.
4. SIL: common chrome, category/topic/archive cards; preserve search, reading pages and all existing links.
5. Cross-site QA: standard desktop SIP overview at 1280x720, 1366x768, 1920x1080; responsive 360/390px and 320px where feasible; all three font sizes and light/dark; no horizontal overflow, clipped controls, or JavaScript errors. Real browser navigation, preserved saved preferences and relevant functional regressions. Each repo uses PR CI before merge. Record exceptions with evidence. Only claim actual verified results.

## 6. Non-goals

Do not redesign or migrate Environment Profile/Watchlist, change article selection, modify datasets or update schedules, change analytic scoring or source attribution, or issue new release tags without separate approval. Keep existing deep-link parameters and public/private boundaries.

## 7. Independent live acceptance
`python scripts/run_suite_live_ui.py` checks 144 site/viewport/font/theme combinations on the public GitHub Pages origin, with real navigation and local presentation preference persistence. It records measured geometry, token colors, computed navigation font, screenshots and failures. The existing Suite E2E checks remain independent. Trigger `Suite live UI acceptance` manually or on relevant PRs; do not mark acceptance complete until the live check and human visual review have both passed.
