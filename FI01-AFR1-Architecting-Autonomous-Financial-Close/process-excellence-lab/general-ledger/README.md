# FI01 Process Excellence Lab — General Ledger

## Example user prompt

> /SLA-BPMN: I am a finance transformation architect at fictional OmniVerse Energy Ltd. Turn the supplied General Ledger MPP flowchart into an interactive SAP S/4HANA visual BPMN learning lab for FI01. Preserve all five event categories and every original process option. Model responsibility lanes, traceable gateways, validation, rework and terminal outcomes. Give learners actual animated connectors, start/pause/resume/step/reset, speed and zoom, event history, controls, artefacts and reflection questions. Publish under FI01 Process Excellence Lab, with an absolute, contextual dark lime-green social preview and downloadable formats.

## Source mapping

| Source event | Original activities covered | Illustrative controls and paths |
|---|---|---|
| Posting (FI) | Post G/L account document; process recurring original; list recurring originals; carry out recurring entries | Input checks; simulated posting failure and correction/retry |
| Displaying | Display document; balances; G/L balances list; compact document journal; document journal | Read-only enquiry and single selected outcome |
| Display and change | Display/change line items | Authorisation and changeability; refer disallowed change |
| Reversal | Reverse document | Check eligibility/clearing; recheck blocker; human approval or hold |
| Clearing | Automatic and manual account maintenance | Auto-match success, fallback to manual review, balanced/eligible or still open |

The supplied diagram is a legacy MPP process reference, not verified against a specific S/4HANA system. The fictional energy examples, responsibilities and authorisation checkpoints are learning-design assumptions. SAP Help is linked in the page for recurring postings and reversal; exact apps, configuration and rights differ by edition and deployment. No external transactions are invoked. BPMN shapes are visual teaching notation; this is not an executable BPMN engine.

## Share design

- Static canonical URL and Open Graph metadata: 1200 × 630 JPEG (absolute HTTPS image URL, dimensions, alternate text).
- Twitter summary_large_image metadata, and website title/description.
- Square 1080 × 1080, portrait 1000 × 1500 and 16:9 1280 × 720 images for manual upload where previews are not supported.
- Original context-specific journal, balance, edit, reversal and clearing icons, dark lime-green, existing academy logo. SAP logo extracted from user-supplied reference image; platform text is retained as fallback. Logos identify the learning context, not vendor endorsement.
- Individual platforms may cache or suppress previews. Instagram feed and YouTube generally require manually attaching an image/thumbnail to relevant content; no automatic cross-platform publishing is performed.

## QA

Local deterministic JS test harness covers 15 scenario paths, simulation token connector endpoints, orthogonal geometry/bounds, reset, step mode, pause/resume and speed changes. Cloud-browser QA confirmed the deployed page, five diagram views, rendered logos and the automatic-clearing exception to Still open. Visual QA prompted task-marker and event-label spacing adjustments. External crawler previews and mobile-device rendering were not independently verified. See `test.mjs` for reproducible logic tests.
