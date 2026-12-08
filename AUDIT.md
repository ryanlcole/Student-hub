# Student Hub audit — 2026-12-08

**PARTIAL; NOT RELEASE READY.** Baseline commit 85f426a878f4f12a7ac822d5df76a09ad9a972ad. Branch audit/student-hub. No merge or deployment authorized. Inventory: 13 tracked files, including app.js (143 KB), index.html, lab.js, four MCP code/dependency files, MCP README, two widget files, README, POLICY-REVIEW and .gitignore. File inventory complete; full line-by-line review of large scripts and repository history incomplete. No license file or dependency lock identified. WebRoller tree and temporal viewer protocol inspected; no code imported.

| ID | Severity | Observation and correction | Status |
|---|---|---|---|
| SH-01 | High | v1 export included course metadata and optional KSA records. v2 excludes both, checks all exported text metadata for common identifiers and confirms export; MCP rejects old snapshots and drops extra fields. Regex is not a privacy guarantee. | Patched; runtime verification pending |
| SH-02 | High | Portfolio edit/copy handlers could select held entries by ID; editor did not independently exclude held content. Added guards and blocked teacher copy/edit. Other quarantine pathways and appeals still need comprehensive tests. | Patched; pending |
| SH-03 | Medium | Custom policy with matching URL replaced mandatory catalog default. Defaults now cannot be shadowed by custom ID or URL. Local acknowledgments remain simulations. | Patched; pending |
| SH-04 | Medium | MCP malformed source list or non-string permission basis could crash processing; arbitrary metadata values could cross boundary. Added list/type/size validation and projected fields. | Patched; pending |
| SH-05 | High (production blocker) | No authenticated staff authorization, server-side quarantine, consent or institutional record storage. Local UI is not an access-control boundary. | Open; demo only |
| SH-06 | High | Public demo accepts arbitrary input and browser storage persists unencrypted. Cannot enforce fictional-only declarations or prevent all sensitive data entry; storage migration/recovery not fully tested. | Open |
| SH-07 | Medium | MCP dependency range mcp>=1.27,<2 is not a reproducible lock; transitive licensing and vulnerabilities unverified. | Open |
| SH-08 | Medium | Responsive footer and GPA markup/styles exist; actual reflow, overlap and assistive technology behavior unverified. | Open |
| SH-09 | Medium | Lab uses exact integer/rational routines and floating-point graphs; full scientific/numerical validation, manufacturer provenance, financial accuracy and real-browser tests incomplete. | Open |
| SH-10 | Medium | No explicit project license or complete third-party register established. Do not assume a public repo grants reuse. | Open |

No institution access, network scan, scraping or real records used in this audit. Absence of violations cannot be certified from sampled code. Full dependency, history, secret and copyright review remains open. See other audit documents.

## Follow-up corrections
- SH-01: removed obsolete KSA export control and aligned export count with metadata checks.
- SH-02: guard portfolio submission against editing held or teacher-origin records.
- SH-11 (High data integrity): failed storage parse now blocks writes rather than overwriting unreadable state. Nested malformed data and attachment transaction recovery remain open.
- Component tests executed; see TEST-RESULTS.md. Browser regression harness added but not executed.
