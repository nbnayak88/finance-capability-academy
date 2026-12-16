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

## Diagram-first edition (16 December 2026)

The Post-exit payroll BPMN replay is the approved quality benchmark. The existing General Ledger canonical URL stays unchanged. Five process journeys now provide a full-width gradient swimlane canvas, compact scenario/status strip, actual connector token animation, contextual guided choices, visible learner-controlled decisions, chronological event history, task inspection, and zoom. No FI process is removed. The Displaying journey intentionally hides unused lanes. Links to the shared Simulation Library and existing case are retained.

### BPMN downloads

Each journey has an individual non-executable BPMN 2.0 interchange XML file with collaboration, participant, responsibility lanes, flow nodes, sequence flow, branch labels and BPMN-DI coordinates. Rebuild from the page's model with `python export_models.py` (requires Node.js and Python). XML is parsed and IDs, references, lane containment, geometry and DI correspondences are checked; formal external XSD/Signavio import certification has not been performed.

### QA

`node test.mjs` exercises 20 normal/exception/rework scenarios across all five journeys, including all five read-only enquiries, guided presets, replay, pause/resume, next-step, reset, speed, zoom, download link selection, and progress state. `python export_models.py` validates five exports and tests orthogonal routes and absence of intersections with unrelated task/event/gateway bodies. Social metadata and assets remain at the existing canonical paths. This is a visual teaching simulation, not a live SAP transaction system or executable process engine.
