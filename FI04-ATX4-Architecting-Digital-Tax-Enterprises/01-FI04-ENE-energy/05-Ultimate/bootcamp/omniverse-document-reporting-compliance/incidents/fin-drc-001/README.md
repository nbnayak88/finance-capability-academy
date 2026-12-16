# FIN-DRC-001 · RITA Country/Region, Party IDs and France eDocument Process Determination

**Domain:** FI04 – Architecting Digital Tax Enterprises · **Sector:** GICS01 Energy · **Fictional enterprise:** OmniVerse Energy · **SAP release:** S/4HANA Cloud Public Edition 2608 · **Status:** Configuration clarification / not tenant-tested.

## Problem statement
Belgian company code BE01 has a foreign plant and assumed French VAT registration under RITA. Does assigning `BE01 / FR / BE:VAT` in **Assign Party ID Types to Companies** (SSCUI **103304**) create France eDocuments for sales orders/billing documents? Can multiple Party ID Types be assigned?

## Preliminary evidence-based answer
**No: SSCUI 103304 alone is not a trigger or routing rule for France eDocument creation.** SAP explains that the configuration holds company party identification types/exchange channels used in electronic documents; the released **Company Identification Type** CDS view exposes those assignments. SAP's *Determining Processes and eDocument Types for Electronic Invoicing and Reporting via Approved Platform* separately documents checks including **102637** (additional eDocument instance creation) and **102191** (VAT registration for plants abroad/RITA) when the company-code country is not France. The **tax country and source-document characteristics** also need validation. A sales order is not automatically an eDocument; assess eligible posted billing documents and supported processes.

**Multiple Party ID Types:** The configuration supports entries across exchange channels and RITA country contexts; however, do **not** assume multiple records with identical key fields are permitted or that SAP will select the desired identity automatically. Inspect maintenance key, channel, released identification schemes and generated XML; do not treat `BE:VAT` or `FR:VAT` as verified configuration values.

**Peppol vs France Approved Platform:** Distinct channel/process requirements; verify support and sender scheme independently for each. French platform determination is not established solely by Peppol Party ID settings.

## Hypotheses to validate
- H1: BE01/FR is eligible for France process if legal registration and tax-country/document predicates are satisfied (not just a France plant).
- H2: RITA Country/Region affects company identification selection for foreign registrations.
- H3: Configuration with an inappropriate Party ID scheme results in missing/incorrect sender identification in generated XML, independent of process eligibility.
- H4: The same company code may require separate Party ID assignments for distinct channels/country contexts, subject to maintained keys.

## Reproduction / verification
1. Record release 2608 and applicable scope item; validate RITA activation and French registration (assumed for learning).
2. Capture SSCUI 103304 existing company/channel/RITA/Party ID configuration, redacting tenant data.
3. Inspect 102191 registration and 102637 additional eDocument instance creation as applicable.
4. Create fictional test transactions for BE domestic, FR domestic taxable, BE→FR cross-border and FR→BE; verify plant, tax country, customer, billing document and tax registration.
5. Post **eligible billing documents** (not sales orders alone). Inspect Manage Electronic Documents/eDocument Cockpit for the country/process and document type.
6. Compare payload sender IDs and process outcomes under Peppol and approved-platform configurations. Capture errors, logs and acknowledgments; distinguish no eDocument vs wrong process vs wrong identifier.
7. Inspect maintenance key and allowed values to determine whether multiple Party ID Types may coexist for a given company/channel/RITA combination.

## Test acceptance matrix
| ID | Scenario | Expected check |
|---|---|---|
| UT01 | BE01 + BE tax country | Belgium eligibility evaluated independently of FR RITA row |
| UT02 | BE01 + FR tax country + FR VAT registration | France process predicates inspected; never assert automatic France creation |
| UT03 | BE01 + FR plant but BE tax country | Verify that plant location alone is insufficient |
| FT01 | Eligible posted France billing invoice | France process/type and XML sender ID validated against SAP rules |
| FT02 | Sales order without eligible billing | No unsupported assumption that the order itself creates France eDocument |
| IT01 | Peppol channel | Exchange-channel configuration, scheme, endpoint and acknowledgment checked |
| IT02 | France Approved Platform | France country process, routing, cloud edition integration and acknowledgment checked |
| NEG01 | Missing FR VAT registration | Confirm rejection/non-eligibility or documented behavior |
| NEG02 | Incorrect Party ID Type | Detect inaccurate sender identity independently of process |
| REG01 | BE domestic and other live streams | Existing output unchanged following FI04 configuration adjustment |

## QA evidence and controls
Log executed tests in **SAP Cloud ALM** with setup snapshot, sanitized source-document identifier, tax country, eDocument process/type, XML sender identification scheme, outcome and screenshot. Automate eligible regression tests with **Tricentis** where supported. Require independent Finance Tax and Integration architecture approval, rollback plan, and no posting of actual customer VAT/identifiers to public pages.

## Preventive design
Maintain a controlled determination matrix: **Company Code × Registration Country × Tax Country × Source Document × eDocument Process × Channel × Sender ID Scheme**. Separate process-selection tests from sender-identification tests; evaluate country-rule changes on each SAP release.

## Official evidence and limitations
- SAP 2608 France process determination: https://help.sap.com/docs/SAP_S4HANA_CLOUD/33b132c0121c41f3b412258173d76b0d/a467a450cc4d4d35a8139771ec6f7326.html
- Assign Party ID Types to Companies: https://help.sap.com/docs/PRODUCT_ID/7abc5246a77344b79ec1b1550d94cf92/e34d4038a5384a50b7fadbae55d5c2b2.html
- SAP 2608 Company Identification Type CDS: https://help.sap.com/docs/SAP_S4HANA_CLOUD/c0c54048d35849128be8e872df5bea6d/02655fb901e64aafafb7f5a843c87d31.html
- SAP 2608 RITA constraints: https://help.sap.com/docs/s4hana-cloud-best-practices/accounting-and-financial-close-j58-at/activate-registration-for-indirect-taxation-abroad-optional
- SAP 2608.3 Norway RITA release note (illustrates RITA-specific additional row; **not proof of France configuration**): https://help.sap.com/doc/ce01d82756b947a1a043a5d5a3204226/2608.06/en-US/WN_CE2608.3_EN.pdf

**Verification boundary:** Desk-based architecture analysis only. No access to the client tenant or evidence of executed tests; all hypotheses remain pending validation.

[Open the interactive FI04 learning simulation](https://nbnayak88.github.io/finance-capability-academy/FI04-ATX4-Architecting-Digital-Tax-Enterprises/01-FI04-ENE-energy/05-Ultimate/bootcamp/omniverse-document-reporting-compliance/incidents/fin-drc-001/).

**Tracking issue:** https://github.com/nbnayak88/finance-capability-academy/issues/4


## Resources — SAP Help Portal

- [Assigning Party ID Types to Companies (Mandatory)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/fba518519f834ed99011786d831ee504/2af7806754514720a50467a122eb26c6.html)
- [Electronic Invoicing for Norwegian Plants in RITA Scenarios](https://help.sap.com/docs/PRODUCTS/ee9ee0ca4c3942068ea584d2f929b5b1/fbcc5fc1f12b4a8dae208591af4cd371.html)
- [Electronic Invoicing and Electronic Reporting via Approved Platform – France](https://help.sap.com/docs/SAP_S4HANA_CLOUD/33b132c0121c41f3b412258173d76b0d/fb2bc97097da45569889f77f812fc819.html)
- [Determining Processes and eDocument Types – France](https://help.sap.com/docs/SAP_S4HANA_CLOUD/33b132c0121c41f3b412258173d76b0d/a467a450cc4d4d35a8139771ec6f7326.html)
- [eDocument Cockpit – Apps Overview](https://help.sap.com/docs/SAP_S4HANA_CLOUD/33b132c0121c41f3b412258173d76b0d/d98d7da3099e44f8a291fa942b66edcd.html)

Norway is a comparative RITA example, not proof of France-specific behavior.
