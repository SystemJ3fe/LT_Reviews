---
doc_id: AI-REF-LIQ-AUDIT
file: 1 of 5 (AI-REF-LIQ_1-of-5_Core-Rules-Indexes-Actions_v1.1.md)
version: v1.1 (07.12.2026)
contents: sections 0-3 and 6-11: rules, definitions, summary, search indexes, cross-product items, recommended actions, example fixes, legacy May 2026 defects, pending reports, open points
set: AI-REF-LIQ_1-of-5_Core-Rules-Indexes-Actions_v1.1.md; AI-REF-LIQ_2-of-5_Records_DocsComms-Emails-Routing_v1.1.md; AI-REF-LIQ_3-of-5_Records_DocsComms-Schedules-AOMS_v1.1.md; AI-REF-LIQ_4-of-5_Records_Pricing-Radar-LexisNexis_v1.1.md; AI-REF-LIQ_5-of-5_Records_Contracts-Accounts-BXonly_v1.1.md
rules: Project custom instructions (copy in file 1 section 0). Indexes are in file 1; records are in files 2-5.
basis: audit Round 1; templates as at 14.11.2026; samples up to 07.12.2026; status as at 07.12.2026; companion report Summary-Overview-Report_v1.1_071226 (dataset overview-data_v0.7_071226)
generated_by: _reference/ai-reference/build_ai_reference.py (do not hand-edit; rebuild)
---

# 0. INSTRUCTIONS FOR THE AI USING THESE FILES

## 0.1 Purpose
Match Jira bugs, incidents and stories to defects found by the Round 1 liquid template audit of the Azure middleware (Instanda Quote & Buy and PAS integrations), for Complete Computers (BX) and Directors & Officers (LB). For each Jira issue, decide which findings could explain it, how strongly, and what to check next.

## 0.2 Where things are (five files, doc_id AI-REF-LIQ-AUDIT v1.1)
- File 1: AI-REF-LIQ_1-of-5_Core-Rules-Indexes-Actions_v1.1.md - sections 0-3 and 6-11: rules, definitions, summary, search indexes, cross-product items, recommended actions, example fixes, legacy May 2026 defects, pending reports, open points
- File 2: AI-REF-LIQ_2-of-5_Records_DocsComms-Emails-Routing_v1.1.md - section 4.1: finding records for report W2a (Docs & Comms emails, routing, cancellations, claims experience)
- File 3: AI-REF-LIQ_3-of-5_Records_DocsComms-Schedules-AOMS_v1.1.md - sections 4.2, 4.3 and 5: finding records for W2b (policy schedules) and AOMS documents, plus the 7 duplicates
- File 4: AI-REF-LIQ_4-of-5_Records_Pricing-Radar-LexisNexis_v1.1.md - sections 4.4 and 4.8: finding records for Radar pricing (W3) and LexisNexis
- File 5: AI-REF-LIQ_5-of-5_Records_Contracts-Accounts-BXonly_v1.1.md - sections 4.5-4.7 and 4.9: finding records for ABS booking, ABS policy, MDM/Salesforce/Sparta and the BX-only APIs (Paycol, Claims History, DeltaView, Pricing Enrichment, UAMC; also RAD-BX-26)
- Every finding has one record headed `### <ID>` with the same fields (severity, fix_status, product, system, files, where, defect, fix, related_actions, tags, search_terms, source). A record is complete on its own.

## 0.3 Matching procedure (apply in order; list every plausible match, strongest first)
1. EXACT ID: the issue text contains a finding ID, alias or legacy ID (file 1 sections 3.5 and 9). -> STRONG.
2. TEMPLATE FILE: the issue names a .liquid file or template (file 1 section 3.3). -> STRONG if the symptom also matches; else POSSIBLE.
3. FIELD/ATTRIBUTE: the issue names a field listed in `field_tokens_derived` (file 1 section 3.4) and the system matches. -> POSSIBLE; STRONG if the symptom and the trigger also match.
4. SYMPTOM + SYSTEM + PRODUCT: e.g. "invalid JSON" + "LexisNexis" + "D&O" (file 1 sections 3.1, 3.2). -> POSSIBLE.
5. SYMPTOM ONLY: -> WEAK. Report it only as a lead.
Always check `product` (BX = Complete Computers, LB = Directors & Officers, shared = same code in both) and `transaction_tags_derived` (NB, MTA, renewal, reinstatement, cancellation and so on) against the issue.

## 0.4 Counting and listing
To answer "how many" or "which findings" on a topic, use the indexes only to find candidates, then confirm each one in its record (files 2-5) and report the confirmed list with IDs. Indexes and `_derived` tags are keyword matches: they can over- or under-match. Count counted findings only (counted_in_overview: yes); name duplicates separately. Also check file 1 section 9 for legacy May 2026 items on the same topic and give their status.

## 0.5 Output format for a match
`<Jira key> -> <finding ID> | match: STRONG/POSSIBLE/WEAK | matched on: <ID/file/field/symptom> | severity: <sev> | finding status: <fix_status> | next step: <related action or fix>`

## 0.6 Caveats (state them with any match)
- Evidence is local: findings were reproduced on DotLiquid 2.3.260 on a local copy ("proven (local)"), not on the host. The host (Function Apps since 01.11.2026; Logic Apps before) is configured by a third party and its settings are unconfirmed.
- Template versions are those as at 14.11.2026. A fix may have been deployed since: check the deployed version before concluding.
- Status is as at 07.12.2026. "Example fix, not deployed" means an example exists in the report; it is not the prescribed fix and is not deployed.
- Duplicates (file 3 section 5) are the same defect raised twice: report the canonical ID.
- Reports R11, R12, R13 and R15 (work system) are NOT in these files' findings (file 1 section 10). A Jira issue on D&O ABS, the D&O MTA policy schedule 1.0.0.5 or Radar request pairs may match those.
- Fields ending `_derived` are keyword matches made by the build script, not audit statements. Use them to search, not as evidence.
- Sample data in this project is stub data with no relation to real people (decision D14).
- Do not invent findings, IDs, line numbers or statuses. If no record fits, say so.

# 1. ENUMERATIONS

## 1.1 Severity (project scale; every report uses it)

- Critical: Invalid output or fatal crash across transaction types. (plain: Every quote, policy or renewal using this template can fail.)
- Blocking: Wrong or invalid output, fails to deploy or resolve, or silent data corruption, in a specific case. (plain: Some documents or calls will be wrong or rejected, or data quietly corrupted, under certain conditions.)
- High: Silent data loss, XSD violation, acceptance-criteria breach, untraceable code. (plain: Something is missing or non-compliant, but the output still goes through.)
- Medium: Latent bug, consistency risk, decision needed. (plain: Not causing harm today, but could under realistic changes.)
- Low: Hygiene or tooling. (plain: Tidiness; no customer effect.)
- Blocking label: "Blocking – urgent confirmation on host system required". Carried by PAY-BX-01 (rated Blocking) and by ABS-B12 and ABS-P9 (rated High; re-rated once the host DotLiquid syntax level is known).
- Rating practice note: output that breaks only for particular input (e.g. a quote mark in a typed name) is mostly rated High, some Medium. The scale wording for High does not describe these; treat severity as the audit's rating, not a re-derivation.
- Tie-break (D31): a wrong value sent is Blocking; a missing value is High.

## 1.2 Fix status

- Example fix, not deployed: An example corrected template is provided to illustrate the issue. Not deployed, and not the only acceptable solution.
- Fix described, no example: The issue and a suggested approach are described; no example template has been drafted.
- Closed / accepted by owner: Owner confirmed as intended, known, or below threshold.
- Open (no fix position): Carried in from an earlier review; no fix position stated.
- Recommended action (owner confirmation or host test first): An owner confirmation or a host test is recommended. It is listed as a recommended action in the report; the report does not wait for it.
- fix_recommended = yes: rated High or above and not closed; fix needed as soon as possible.

## 1.3 Classification codes (AUDIT-RULES.md; CC/BX = baseline, D&O/LB = comparator)
- DEFECT: a defect in the template code.
- ALIGNED: same in both products.  EXPECTED: an intended difference.  DRIFT: an unintended difference between products.
- ONE-SIDED-FIX: fixed in one product only.  BASELINE-ISSUE: a defect in the CC baseline.  SHARED-ISSUE: the same defect in both products.
- VALIDATE: needs an owner confirmation or host test before it can be settled.  LOGGED / RAISED: status of a drift item.
- source_status values come from each report (open, carried-in, VALIDATE, closed and similar).

## 1.4 Host scope
- Both: occurs on Logic Apps and Function Apps.  Logic Apps / Function Apps: one host only.  Verify: depends on unconfirmed host configuration (DotLiquid version or syntax level, filter naming convention, input binding, culture, time zone).

## 1.5 Evidence
- proven (local): reproduced by rendering on DotLiquid 2.3.260 locally (real or synthetic input as stated).  inferred: from reading the code.  unknown: not determinable without the host or a sample.

## 1.6 Problem types and families

- PT01 Special characters break the output | family: Unusual data breaks the output | technical: Unescaped text (XML/JSON) | A character such as &, < or " in a name, address or note makes the whole document or call invalid.
- PT02 Blank numbers break the output | family: Unusual data breaks the output | technical: Unquoted numeric without validation or default | A number is written without a safety check; if it is missing or blank the output becomes invalid.
- PT03 Text treated as a number | family: Unusual data breaks the output | technical: Arithmetic or formatting on a string value | A value that arrives as text is used in a calculation, so the result is wrong or the step fails.
- PT04 Missing data not handled | family: Missing data slips through | technical: No validation / placeholder defaults | When data is missing the template prints blanks, NA or 0 and still reports success, instead of raising an error.
- PT05 Checks that cannot work | family: Missing data slips through | technical: Ineffective validation or filter logic | A safety check exists but tests the wrong thing, so it never fires.
- PT06 Reads a missing or wrong field | family: Data read from the wrong place | technical: Gate or binding on a field absent from the payload, or the wrong field | The template looks for data under a name the payload does not use, or uses the wrong source, so a value is lost or wrong.
- PT07 Lists and separators | family: Unusual data breaks the output | technical: Loop separators, markers, empty or missing lists | Commas, list items or empty lists are handled by hand, so some list shapes give invalid or wrong output.
- PT08 Wrong item matched | family: Data read from the wrong place | technical: Index or premise matching | An item (for example a clause) is matched to the wrong premises or position.
- PT09 Gaps in decision logic | family: Missing data slips through | technical: Missing fallback branch or unhandled condition | A decision has no "otherwise" path or skips a case, so unexpected input falls through or disappears.
- PT10 Date and time errors | family: Output does not match the agreed format | technical: Date format, type or time-zone handling | Dates or times are formatted, typed or time-zoned wrongly (for example 12-hour clock with no AM/PM).
- PT11 Hidden dependence on the platform or input shape | family: Data read from the wrong place | technical: Host, engine, binding or input-shape dependency | The template only works if the hosting platform or incoming data behaves in an undocumented way.
- PT12 Output differs from the agreed specification | family: Output does not match the agreed format | technical: Schema, contract or acceptance-criteria mismatch | What is sent does not match the schema, contract, workbook or acceptance criteria it should follow.
- PT13 Hard-coded values | family: Housekeeping and control | technical: Hard-coded constants | A fixed value is written into the template where it should come from data or configuration.
- PT14 Version and release control | family: Housekeeping and control | technical: Live-version uncertainty, version numbering | It is unclear which version is live, or version numbers do not follow the standard.
- PT15 Housekeeping | family: Housekeeping and control | technical: Hygiene: whitespace, dead code, duplication, typos | Tidiness issues with no customer effect today.
- PT16 Performance | family: Housekeeping and control | technical: Output size or processing time | The template does unnecessary work, so large policies produce larger or slower output.
- PT17 Copied without adapting | family: Data read from the wrong place | technical: Cross-product clone not adapted | D&O carries Complete Computers values or routes that were copied across and not adapted.

## 1.7 Product and system codes
- BX = Complete Computers (CC), baseline. LB = Directors & Officers (D&O), comparator. Finding ID = <system>-<product>-<n> (e.g. PAY-BX-01 = Paycol, BX, 1). DC = Docs & Comms. RAD = Radar. LN = LexisNexis. MDM, SF = Salesforce, SPA = Sparta, CH = Claims History, PAY = Paycol, DV = DeltaView, PE = Pricing Enrichment, UAMC. ABS-B = ABS booking (createBooking), ABS-P = ABS policy transform (createContract). N1-N22 = AOMS review new defects. X in an ID = cross-product item.
- Transactions: NB new business, NBQ NB quote, MTA mid-term adjustment, MTAQ MTA quote, renewal, renewal invitation, reinstatement, cancellation.
- Host syntax level: DotLiquid setting 20, 21 or 22; some templates give different output by level; the host level is unconfirmed (compliance gap, actions PQ-1/BQ-1).

# 2. SUMMARY (as at the overview v1.1)

- counted findings: 263 (Blocking 1, High 51, Medium 113, Low 98; Critical 0). First reported 270; 7 duplicates.
- open: 242; closed/accepted: 21; example fix not deployed: 74; fix described: 89; recommended action first: 76; open no position: 3; fix_recommended: 52.
- products: BX only 145, LB only 63, shared 55.
- urgent (host confirmation): PAY-BX-01 (Blocking), ABS-B12, ABS-P9 (High, Blocking label, compliance gap).
- compliance gap: The DotLiquid syntax level of the host is not confirmed, for the Function App host now or the Logic Apps host before 01.11.2026. On a level 20 host the reinstatement policy ID and booking reference break the ABS transaction sequence, and ABS cannot process out-of-sequence transactions. Confirming the level is a critical action for the CoE team. Owner: CoE team; actions PQ-1, BQ-1.

## 2.1 Reports (source of each finding)
- W2a: Docs & Comms: emails, routing, cancellations and claims (W2a) | v1.1 24.11.2026 | held: Work system | counted 80 | files: DC-W2a_code-audit_v1_1_241126.html
- W2b: Docs & Comms: policy schedules NB, NBQ, MTA, MTAQ and renewal (W2b) | v1.1 25.11.2026 | held: Work system | counted 37 | files: DC-W2b_summary-overview_v1.1_251126.html, DC-W2b-NB-schedules_BX-vs-LB_code-audit_v1.1_251126.html, DC-W2b-MTA-schedules_BX-vs-LB_code-audit_v1.1_251126.html, DC-W2b-Renewal-schedules_BX_code-audit_v1.1_251126.html
- AOMS: AOMS BX document defect resolution review | 1.1 19.11.2026 | held: Here (findings/) | counted 15 | files: AOMS-BX-defect-resolution-review-1.1.md
- W3: Radar pricing: request and response (W3) | v1.2 07.12.2026 | held: Here (reports/) | counted 38 | files: Radar-request_BX-vs-LB_code-audit_v1.2_071226.html, Radar-response_BX-vs-LB_code-audit_v1.2_071226.html, Radar-W3_summary-overview_v1.2_071226.html
- ABS-B: ABS policy booking (createBooking) | v1.5 07.12.2026 | held: Here (reports/) | counted 13 | files: ABS-booking_BX-vs-LB_code-audit_v1.5_071226.html
- ABS-P: ABS policy transform (createContract) | v1.6 07.12.2026 | held: Here (reports/) | counted 13 | files: ABS-policy-transform_BX-vs-LB_code-audit_v1.6_071226.html
- W1-A: Account and customer: MDM, Salesforce, Sparta | v1.5 07.12.2026 | held: Here (reports/) | counted 16 | files: Account-and-customer_BX-vs-LB_code-audit_v1.5_071226.html
- W1-L: LexisNexis risk data | v1.5 07.12.2026 | held: Here (reports/) | counted 14 | files: LexisNexis-risk-data_BX-vs-LB_code-audit_v1.5_071226.html
- W4: BX-only APIs: DeltaView, Claims History, Paycol, Pricing Enrichment, UAMC | v1.5 07.12.2026 | held: Here (reports/) | counted 37 | files: BX-only-APIs_code-audit_v1.5_071226.html
- RAD-LEG: Radar BX legacy defect status (May 2026 reports re-checked) | v1.2 07.12.2026 | held: Here (reports/) | counted 0 | files: Radar-BX_legacy-defect-status_v1.2_071226.html

# 3. REVERSE INDEXES (counted findings; [B]/[H]/[M]/[L] = severity; most serious first)

## 3.1 By symptom tag (derived)
- Indexes are search aids. To count or list findings on a topic, confirm each ID in its record (section 4); a tag can over- or under-match.
- CLOCK_12_HOUR (6): DC-BX-35[H], DC-BX-47[H], DC-LB-30[H], DC-LB-36[H], ABS-P5[M], UAMC-BX-07[M]
- INVALID_JSON (28) [part 1/2]: PAY-BX-01[B], ABS-P12[H], CH-BX-01[H], CH-BX-03[H], DV-BX-01[H], LN-02[H], LN-03[H], MDM-01[H], N13[H], PAY-BX-02[H], PE-BX-01[H], PE-BX-02[H], RAD-BX-01[H], RAD-BX-04[H], RAD-LB-01[H], SPA-01[H], SPA-04[H], UAMC-BX-01[H], CH-BX-04[M], DV-BX-04[M]
- INVALID_JSON (28) [part 2/2]: N12[M], PAY-BX-05[M], RAD-BX-07[M], SPA-02[M], SPA-03[M], SPA-05[M], ABS-B16[L], SF-08[L]
- INVALID_XML (5): DC-BX-70[H], LN-01[H], N5[H], DC-BX-86[M], N19[M]
- XSD_OR_CONTRACT (27) [part 1/2]: ABS-B12[H], ABS-P9[H], DC-LB-54[H], DC-LB-55[H], RAD-BX-02[H], DC-BX-40[M], DC-BX-48[M], DC-BX-50[M], DC-BX-53[M], DC-BX-54[M], DC-BX-59[M], DC-BX-60[M], DC-BX-66[M], DC-BX-67[M], DC-BX-69[M], DC-BX-72[M], DC-BX-80[M], DC-BX-81[M], DC-BX-87[M], DC-LB-35[M]
- XSD_OR_CONTRACT (27) [part 2/2]: DC-LB-39[M], DC-BX-28[L], DC-BX-65[L], DC-BX-75[L], DC-BX-77[L], DC-LB-66[L], DC-LB-67[L]
- UNESCAPED_TEXT (32) [part 1/2]: ABS-P12[H], CH-BX-03[H], DC-BX-70[H], DC-LB-47[H], DC-LB-58[H], DV-BX-01[H], LN-01[H], LN-02[H], MDM-01[H], N5[H], PE-BX-02[H], RAD-BX-03[H], RAD-BX-04[H], RAD-LB-02[H], SF-06[H], SPA-04[H], UAMC-BX-02[H], ABS-B15[M], DC-BX-81[M], DC-BX-86[M]
- UNESCAPED_TEXT (32) [part 2/2]: DC-LB-18[M], DC-LB-29[M], DC-LB-57[M], N12[M], N19[M], PAY-BX-05[M], DC-BX-62[L], DC-LB-62[L], DC-LB-64[L], N18[L], N9[L], PE-BX-07[L]
- VALUE_MISSING_OR_BLANK (97) [part 1/5]: ABS-B13[H], ABS-P13[H], CH-BX-01[H], CH-BX-02[H], DC-LB-54[H], LN-03[H], LN-05[H], N13[H], RAD-BX-02[H], RAD-BX-03[H], RAD-BX-09[H], RAD-BX-26[H], SPA-01[H], ABS-B20[M], ABS-B6[M], ABS-P1[M], ABS-P14[M], ABS-P15[M], ABS-P4[M], CH-BX-04[M]
- VALUE_MISSING_OR_BLANK (97) [part 2/5]: DC-BX-23[M], DC-BX-24[M], DC-BX-36[M], DC-BX-48[M], DC-BX-54[M], DC-BX-57[M], DC-BX-58[M], DC-BX-60[M], DC-BX-69[M], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-76[M], DC-BX-82[M], DC-LB-19[M], DC-LB-35[M], DC-LB-56[M], DC-LB-57[M], DV-BX-03[M], DV-BX-04[M]
- VALUE_MISSING_OR_BLANK (97) [part 3/5]: LN-06[M], LN-09[M], MDM-02[M], N11[M], N3[M], N7[M], PAY-BX-03[M], PAY-BX-04[M], PE-BX-03[M], PE-BX-04[M], RAD-BX-05[M], RAD-BX-06[M], RAD-BX-07[M], RAD-BX-11[M], RAD-BX-12[M], RAD-BX-13[M], RAD-BX-14[M], RAD-BX-15[M], RAD-BX-16[M], RAD-BX-18[M]
- VALUE_MISSING_OR_BLANK (97) [part 4/5]: RAD-BX-20[M], RAD-LB-04[M], RAD-LB-06[M], RAD-LB-07[M], RAD-LB-08[M], RAD-LB-09[M], SF-09[M], SPA-02[M], SPA-05[M], ABS-B16[L], ABS-B17[L], ABS-B23[L], CH-BX-06[L], CH-BX-07[L], DC-BX-28[L], DC-BX-31[L], DC-BX-49[L], DC-BX-61[L], DC-BX-74[L], DC-BX-78[L]
- VALUE_MISSING_OR_BLANK (97) [part 5/5]: DC-BX-83[L], DC-BX-84[L], DC-BX-88[L], DC-LB-40[L], DC-LB-41[L], DC-LB-63[L], DC-LB-67[L], LN-12[L], LN-13[L], LN-14[L], MDM-04[L], RAD-BX-22[L], RAD-BX-23[L], RAD-BX-24[L], RAD-BX-25[L], SF-08[L], UAMC-BX-09[L]
- WRONG_FIELD_OR_VALUE (12): ABS-B14[H], DC-BX-79[H], DC-LB-54[H], ABS-P14[M], DC-BX-73[M], DV-BX-03[M], LN-09[M], RAD-BX-11[M], RAD-BX-15[M], RAD-LB-09[M], SPA-02[M], UAMC-BX-08[L]
- DATE_TIME (22) [part 1/2]: CH-BX-01[H], DC-BX-35[H], DC-BX-47[H], DC-LB-30[H], DC-LB-36[H], RAD-BX-26[H], ABS-P5[M], DC-BX-48[M], DC-BX-54[M], DC-BX-59[M], DC-BX-60[M], DC-BX-66[M], DC-LB-37[M], DC-LB-42[M], DC-LB-48[M], PAY-BX-04[M], UAMC-BX-07[M], ABS-P7[L], DC-BX-65[L], DC-LB-66[L]
- DATE_TIME (22) [part 2/2]: N14[L], N21[L]
- NUMBER_OR_TYPE (21) [part 1/2]: ABS-B12[H], ABS-P9[H], CH-BX-02[H], LN-15[H], N5[H], RAD-BX-02[H], SPA-01[H], DC-BX-23[M], DC-BX-50[M], DC-BX-71[M], DC-BX-72[M], DC-BX-86[M], PAY-BX-04[M], RAD-BX-11[M], RAD-BX-13[M], ABS-B16[L], DC-BX-61[L], LN-07[L], LN-14[L], MDM-04[L]
- NUMBER_OR_TYPE (21) [part 2/2]: RAD-BX-25[L]
- ROUTING_NO_FALLBACK (12): CH-BX-01[H], DC-LB-28[H], N13[H], DV-BX-03[M], DC-BX-27[L], DC-BX-30[L], DC-BX-34[L], DC-BX-38[L], DC-BX-45[L], DC-LB-26[L], DC-LB-32[L], N22[L]
- SILENT_FAILURE (10): RAD-BX-09[H], ABS-B20[M], ABS-P14[M], DC-BX-73[M], PAY-BX-03[M], SF-07[M], UAMC-BX-04[M], CH-BX-07[L], DC-BX-28[L], LN-14[L]
- HOST_SYNTAX_LEVEL (21) [part 1/2]: PAY-BX-01[B], ABS-B12[H], ABS-P9[H], DC-LB-55[H], DV-BX-02[H], PE-BX-01[H], RAD-BX-01[H], RAD-LB-01[H], DC-BX-71[M], DV-BX-05[M], N3[M], ABS-B21[L], ABS-B23[L], ABS-P18[L], DC-BX-31[L], DC-BX-77[L], DC-BX-92[L], DC-LB-27[L], DC-LB-65[L], DC-LB-67[L]
- HOST_SYNTAX_LEVEL (21) [part 2/2]: RAD-BX-19[L]
- HOST_INPUT_SHAPE (9): ABS-B13[H], ABS-P13[H], RAD-BX-02[H], RAD-LB-03[H], DC-BX-36[M], DC-BX-57[M], DC-LB-21[M], RAD-LB-06[M], SF-09[M]
- HOST_FILTER_NAMING (1): ABS-B14[H]
- SEQUENCE (2): ABS-B12[H], ABS-P9[H]
- LIST_VS_SINGLE (4): LN-05[H], LN-15[H], DC-BX-23[M], PAY-BX-03[M]
- DEFAULT_VALUE (29) [part 1/2]: CH-BX-02[H], DC-LB-55[H], SPA-01[H], DC-BX-50[M], DC-BX-58[M], DC-BX-59[M], DC-BX-69[M], DC-BX-73[M], DC-BX-76[M], DC-BX-80[M], DC-LB-39[M], DC-LB-44[M], DC-LB-51[M], DC-LB-56[M], DC-LB-57[M], N7[M], RAD-BX-07[M], RAD-BX-12[M], RAD-LB-05[M], SPA-05[M]
- DEFAULT_VALUE (29) [part 2/2]: DC-BX-62[L], DC-BX-83[L], DC-BX-84[L], DC-BX-88[L], DC-LB-52[L], DC-LB-62[L], DC-LB-63[L], N15[L], N18[L]
- HARD_CODED (2): DC-BX-30[L], RAD-BX-25[L]
- COPIED_CODE (4): DC-BX-40[M], DC-BX-92[L], DC-LB-32[L], DC-LB-33[L]
- VERSION_CONTROL (8): DC-BX-53[M], DC-BX-59[M], DC-BX-81[M], ABS-P3[L], DC-LB-53[L], DC-LB-65[L], RAD-LB-13[L], SF-05[L]
- PERFORMANCE (1): N3[M]
- DEAD_GATE_OR_CHECK (12): PE-BX-01[H], RAD-BX-09[H], DC-BX-72[M], DC-LB-56[M], DC-LB-59[M], RAD-BX-08[M], RAD-LB-06[M], DC-BX-43[L], DC-BX-62[L], DC-LB-34[L], DC-LB-61[L], RAD-BX-25[L]

## 3.2 By system / review area
- ABS bookings (13): ABS-B12[H], ABS-B13[H], ABS-B14[H], ABS-B15[M], ABS-B20[M], ABS-B6[M], ABS-B16[L], ABS-B17[L], ABS-B18[L], ABS-B19[L], ABS-B21[L], ABS-B23[L], ABS-B5/B7[L]
- ABS policy (13): ABS-P12[H], ABS-P13[H], ABS-P9[H], ABS-P1[M], ABS-P14[M], ABS-P15[M], ABS-P17[M], ABS-P4[M], ABS-P5[M], ABS-P18[L], ABS-P3[L], ABS-P6[L], ABS-P7[L]
- AOMS documents / AOMS document templates (15): N13[H], N5[H], N11[M], N12[M], N16[M], N19[M], N20[M], N3[M], N7[M], N14[L], N15[L], N18[L], N21[L], N22[L], N9[L]
- Claims & Paycol (5): PAY-BX-01[B], PAY-BX-02[H], PAY-BX-03[M], PAY-BX-04[M], PAY-BX-05[M]
- Claims & Paycol / Claims History (6): CH-BX-01[H], CH-BX-02[H], CH-BX-03[H], CH-BX-04[M], CH-BX-06[L], CH-BX-07[L]
- DeltaView (6): DV-BX-01[H], DV-BX-02[H], DV-BX-03[M], DV-BX-04[M], DV-BX-05[M], DV-BX-06[L]
- Emails & routing / Cancellation confirmation (7): DC-BX-54[M], DC-BX-55[M], DC-LB-42[M], DC-LB-43[M], DC-LB-44[M], DC-BX-56[L], DC-LB-45[L]
- Emails & routing / Cancellation schedule (12): DC-BX-47[H], DC-LB-36[H], DC-BX-48[M], DC-BX-50[M], DC-BX-52[M], DC-BX-53[M], DC-LB-37[M], DC-LB-38[M], DC-LB-39[M], DC-BX-49[L], DC-LB-40[L], DC-LB-41[L]
- Emails & routing / Claims experience & policy update (7): DC-BX-57[M], DC-BX-58[M], DC-BX-59[M], DC-BX-60[M], DC-BX-61[L], DC-BX-62[L], DC-BX-65[L]
- Emails & routing / Document routing (18): DC-BX-35[H], DC-LB-28[H], DC-LB-30[H], DC-BX-36[M], DC-BX-40[M], DC-LB-29[M], DC-LB-31[M], DC-LB-35[M], DC-BX-37[L], DC-BX-38[L], DC-BX-39[L], DC-BX-41[L], DC-BX-42[L], DC-BX-43[L], DC-BX-45[L], DC-LB-32[L], DC-LB-33[L], DC-LB-34[L]
- Emails & routing / Email bodies (12): DC-LB-46[H], DC-LB-47[H], DC-BX-66[M], DC-BX-67[M], DC-BX-68[M], DC-BX-69[M], DC-LB-48[M], DC-LB-49[M], DC-LB-50[M], DC-LB-51[M], DC-LB-52[L], DC-LB-53[L]
- Emails & routing / Email event (24) [part 1/2]: DC-BX-23[M], DC-BX-24[M], DC-BX-25[M], DC-BX-32[M], DC-BX-33[M], DC-BX-44[M], DC-LB-18[M], DC-LB-19[M], DC-LB-20[M], DC-LB-21[M], DC-LB-22[M], DC-LB-24[M], DC-BX-26[L], DC-BX-27[L], DC-BX-28[L], DC-BX-29[L], DC-BX-30[L], DC-BX-31[L], DC-BX-34[L], DC-BX-46[L]
- Emails & routing / Email event (24) [part 2/2]: DC-LB-23[L], DC-LB-25[L], DC-LB-26[L], DC-LB-27[L]
- LexisNexis (14): LN-01[H], LN-02[H], LN-03[H], LN-04[H], LN-05[H], LN-15[H], LN-06[M], LN-09[M], LN-07[L], LN-10[L], LN-11[L], LN-12[L], LN-13[L], LN-14[L]
- MDM & Salesforce (9): MDM-01[H], SF-06[H], MDM-02[M], SF-07[M], SF-09[M], MDM-03[L], MDM-04[L], SF-05[L], SF-08[L]
- Policy schedules / MTA policy schedule (4): DC-LB-58[H], DC-LB-62[L], DC-LB-64[L], DC-LB-67[L]
- Policy schedules / MTA policy schedule; MTA quote schedule (2): DC-BX-82[M], DC-LB-65[L]
- Policy schedules / MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule (8): DC-LB-55[H], DC-BX-72[M], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], DC-BX-78[L], DC-LB-61[L]
- Policy schedules / MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule; Renewal invitation; Renewal schedule (8): DC-BX-79[H], DC-BX-71[M], DC-BX-73[M], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-83[L], DC-BX-92[L]
- Policy schedules / MTA policy schedule; NB policy schedule (3): DC-BX-70[H], DC-LB-54[H], DC-BX-81[M]
- Policy schedules / MTA policy schedule; NB policy schedule; NB quote schedule (1): DC-BX-76[M]
- Policy schedules / MTA quote schedule; NB quote schedule (1): DC-LB-63[L]
- Policy schedules / MTA quote schedule; NB quote schedule; Renewal invitation (1): DC-BX-80[M]
- Policy schedules / NB policy schedule; NB quote schedule; Renewal invitation (1): DC-BX-84[L]
- Policy schedules / NB quote schedule (1): DC-LB-66[L]
- Policy schedules / Renewal invitation (4): DC-BX-85[H], DC-BX-89[M], DC-BX-90[L], DC-BX-91[L]
- Policy schedules / Renewal invitation; Renewal schedule (2): DC-BX-86[M], DC-BX-87[M]
- Policy schedules / Renewal schedule (1): DC-BX-88[L]
- Pricing (Radar) (1): RAD-BX-26[H]
- Pricing (Radar) / Radar request (28) [part 1/2]: RAD-BX-02[H], RAD-BX-03[H], RAD-BX-04[H], RAD-BX-09[H], RAD-LB-01[H], RAD-LB-02[H], RAD-LB-03[H], RAD-BX-05[M], RAD-BX-06[M], RAD-BX-07[M], RAD-BX-08[M], RAD-BX-11[M], RAD-BX-12[M], RAD-BX-13[M], RAD-BX-14[M], RAD-BX-15[M], RAD-BX-16[M], RAD-LB-04[M], RAD-LB-06[M], RAD-LB-07[M]
- Pricing (Radar) / Radar request (28) [part 2/2]: RAD-LB-08[M], RAD-LB-09[M], RAD-LB-10[M], RAD-LB-11[M], RAD-BX-10[L], RAD-BX-22[L], RAD-BX-24[L], RAD-BX-25[L]
- Pricing (Radar) / Radar request; response (4): RAD-BX-01[H], RAD-LB-05[M], RAD-BX-21[L], RAD-LB-13[L]
- Pricing (Radar) / Radar response (6): RAD-BX-17[H], RAD-BX-18[M], RAD-BX-20[M], RAD-BX-19[L], RAD-BX-23[L], RAD-LB-12[L]
- Pricing Enrichment (7): PE-BX-01[H], PE-BX-02[H], PE-BX-03[M], PE-BX-04[M], PE-BX-05[L], PE-BX-06[L], PE-BX-07[L]
- Sparta (7): SPA-01[H], SPA-04[H], SPA-02[M], SPA-03[M], SPA-05[M], SPA-06[L], SPA-07[L]
- UAMC (12): UAMC-BX-01[H], UAMC-BX-02[H], UAMC-BX-03[M], UAMC-BX-04[M], UAMC-BX-05[M], UAMC-BX-06[M], UAMC-BX-07[M], UAMC-BX-08[L], UAMC-BX-09[L], UAMC-BX-10[L], UAMC-BX-11[L], UAMC-BX-12[L]

## 3.3 By template file (as named in the reports; W2a/AOMS short names where the report gives only those)
- abs-completecomputer-policy-booking-transform-request.liquid (13): ABS-B12[H], ABS-B13[H], ABS-B14[H], ABS-B15[M], ABS-B20[M], ABS-B6[M], ABS-B16[L], ABS-B17[L], ABS-B18[L], ABS-B19[L], ABS-B21[L], ABS-B23[L], ABS-B5/B7[L]
- abs-completecomputer-policy-transform-request.liquid (13): ABS-P12[H], ABS-P13[H], ABS-P9[H], ABS-P1[M], ABS-P14[M], ABS-P15[M], ABS-P17[M], ABS-P4[M], ABS-P5[M], ABS-P18[L], ABS-P3[L], ABS-P6[L], ABS-P7[L]
- abs-completedirectorsandofficers-policy-booking-transform-request.liquid (13): ABS-B12[H], ABS-B13[H], ABS-B14[H], ABS-B15[M], ABS-B20[M], ABS-B6[M], ABS-B16[L], ABS-B17[L], ABS-B18[L], ABS-B19[L], ABS-B21[L], ABS-B23[L], ABS-B5/B7[L]
- abs-completedirectorsandofficers-policy-transform-request.liquid (12): ABS-P12[H], ABS-P13[H], ABS-P9[H], ABS-P14[M], ABS-P15[M], ABS-P17[M], ABS-P4[M], ABS-P5[M], ABS-P18[L], ABS-P3[L], ABS-P6[L], ABS-P7[L]
- cancellation-confirmation-policy (3): DC-BX-54[M], DC-BX-55[M], DC-BX-56[L]
- cancellation-schedule (6): DC-BX-47[H], DC-BX-48[M], DC-BX-50[M], DC-BX-52[M], DC-BX-53[M], DC-BX-49[L]
- claimshistory-completecomputer-retrieveclaimshistory-transform-response.liquid (6): CH-BX-01[H], CH-BX-02[H], CH-BX-03[H], CH-BX-04[M], CH-BX-06[L], CH-BX-07[L]
- clones (1): N15[L]
- CompleteComputersRenewalRequest.liquid (18): RAD-BX-01[H], RAD-BX-02[H], RAD-BX-03[H], RAD-BX-04[H], RAD-BX-09[H], RAD-BX-26[H], RAD-BX-05[M], RAD-BX-06[M], RAD-BX-07[M], RAD-BX-08[M], RAD-BX-11[M], RAD-BX-12[M], RAD-BX-13[M], RAD-BX-15[M], RAD-BX-16[M], RAD-BX-10[L], RAD-BX-24[L], RAD-BX-25[L]
- CompleteComputersRenewalResponse.liquid (5): RAD-BX-01[H], RAD-BX-18[M], RAD-BX-20[M], RAD-BX-19[L], RAD-BX-23[L]
- CompleteComputersRequest.liquid (16): RAD-BX-01[H], RAD-BX-02[H], RAD-BX-03[H], RAD-BX-04[H], RAD-BX-09[H], RAD-BX-05[M], RAD-BX-06[M], RAD-BX-07[M], RAD-BX-08[M], RAD-BX-11[M], RAD-BX-12[M], RAD-BX-14[M], RAD-BX-21[L], RAD-BX-22[L], RAD-BX-24[L], RAD-BX-25[L]
- CompleteComputersResponse.liquid (6): RAD-BX-01[H], RAD-BX-17[H], RAD-BX-18[M], RAD-BX-19[L], RAD-BX-21[L], RAD-BX-23[L]
- CompleteDirectorsAndOfficersRequest.liquid (12): RAD-LB-01[H], RAD-LB-02[H], RAD-LB-03[H], RAD-LB-04[M], RAD-LB-05[M], RAD-LB-06[M], RAD-LB-07[M], RAD-LB-08[M], RAD-LB-09[M], RAD-LB-10[M], RAD-LB-11[M], RAD-LB-13[L]
- CompleteDirectorsAndOfficersResponse.liquid (3): RAD-LB-05[M], RAD-LB-12[L], RAD-LB-13[L]
- confirmedclaimsexperience (6): DC-BX-57[M], DC-BX-58[M], DC-BX-59[M], DC-BX-60[M], DC-BX-61[L], DC-BX-62[L]
- dao-documentpolicy-transform-request.liquid (8): DC-LB-28[H], DC-LB-30[H], DC-LB-29[M], DC-LB-31[M], DC-LB-35[M], DC-LB-32[L], DC-LB-33[L], DC-LB-34[L]
- dao-email-transform-request.liquid (10): DC-LB-18[M], DC-LB-19[M], DC-LB-20[M], DC-LB-21[M], DC-LB-22[M], DC-LB-24[M], DC-LB-23[L], DC-LB-25[L], DC-LB-26[L], DC-LB-27[L]
- dao_cancellation-confirmation-policy (4): DC-LB-42[M], DC-LB-43[M], DC-LB-44[M], DC-LB-45[L]
- dao_cancellation-schedule (6): DC-LB-36[H], DC-LB-37[M], DC-LB-38[M], DC-LB-39[M], DC-LB-40[L], DC-LB-41[L]
- dao_mtapolicyconfirmation (2): DC-LB-46[H], DC-LB-52[L]
- dao_mtapolicyschedule-transform-request.liquid (12): DC-LB-54[H], DC-LB-55[H], DC-LB-58[H], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], DC-LB-61[L], DC-LB-62[L], DC-LB-64[L], DC-LB-65[L], DC-LB-67[L]
- dao_mtaquoteconfirmation (2): DC-LB-46[H], DC-LB-52[L]
- dao_mtaquoteschedule-transform-request.liquid (8): DC-LB-55[H], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], DC-LB-61[L], DC-LB-63[L], DC-LB-65[L]
- dao_newbusinesspolicyconfirmation (2): DC-LB-49[M], DC-LB-52[L]
- dao_newbusinesspolicyschedule-transform-request.liquid (7): DC-LB-54[H], DC-LB-55[H], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], DC-LB-61[L]
- dao_newbusinessquoteconfirmation (2): DC-LB-46[H], DC-LB-49[M]
- dao_newbusinessquoteschedule-transform-request.liquid (8): DC-LB-55[H], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], DC-LB-61[L], DC-LB-63[L], DC-LB-66[L]
- dao_reinstatementpolicyconfirmation (1): DC-LB-46[H]
- dc-completecomputer-documentpolicy-transform-request.liquid (10): DC-BX-35[H], DC-BX-36[M], DC-BX-40[M], DC-BX-37[L], DC-BX-38[L], DC-BX-39[L], DC-BX-41[L], DC-BX-42[L], DC-BX-43[L], DC-BX-45[L]
- dc-completecomputer-email-transform-request.liquid (14): DC-BX-23[M], DC-BX-24[M], DC-BX-25[M], DC-BX-32[M], DC-BX-33[M], DC-BX-44[M], DC-BX-26[L], DC-BX-27[L], DC-BX-28[L], DC-BX-29[L], DC-BX-30[L], DC-BX-31[L], DC-BX-34[L], DC-BX-46[L]
- dc-completecomputer-mta-schedule-transform-request.liquid (14): DC-BX-70[H], DC-BX-79[H], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-76[M], DC-BX-81[M], DC-BX-82[M], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-78[L], DC-BX-83[L], DC-BX-92[L]
- dc-completecomputer-mtaquoteschedule-transform-request.liquid (12): DC-BX-79[H], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-80[M], DC-BX-82[M], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-78[L], DC-BX-83[L], DC-BX-92[L]
- dc-completecomputer-newbusiness-schedule-transform-request.liquid (14): DC-BX-70[H], DC-BX-79[H], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-76[M], DC-BX-81[M], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-78[L], DC-BX-83[L], DC-BX-84[L], DC-BX-92[L]
- dc-completecomputer-newbusinessquoteschedule-transform-request.liquid (13): DC-BX-79[H], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-76[M], DC-BX-80[M], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-78[L], DC-BX-83[L], DC-BX-84[L], DC-BX-92[L]
- dc-completecomputer-renewalinvitationschedule-transform-request.liquid (13): DC-BX-85[H], DC-BX-71[M], DC-BX-80[M], DC-BX-86[M], DC-BX-87[M], DC-BX-89[M], DC-BX-74[L], DC-BX-77[L], DC-BX-83[L], DC-BX-84[L], DC-BX-90[L], DC-BX-91[L], DC-BX-92[L]
- dc-completecomputer-renewalinvitationschedule-wodv-transform-request.liquid (12): DC-BX-79[H], DC-BX-71[M], DC-BX-73[M], DC-BX-80[M], DC-BX-86[M], DC-BX-87[M], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-83[L], DC-BX-84[L], DC-BX-92[L]
- dc-completecomputer-renewalschedule-wodv-transform-request.liquid (11): DC-BX-79[H], DC-BX-71[M], DC-BX-73[M], DC-BX-86[M], DC-BX-87[M], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-83[L], DC-BX-88[L], DC-BX-92[L]
- DeltaView-completecomputers-transform-response.liquid (6): DV-BX-01[H], DV-BX-02[H], DV-BX-03[M], DV-BX-04[M], DV-BX-05[M], DV-BX-06[L]
- documentpolicy (1): N13[H]
- documentType (1): N13[H]
- EnrichmentRequestLiquidTemplateId.liquid (1): PE-BX-07[L]
- envelope (1): N22[L]
- imarket-agentworkflow-account-transform-request.liquid (6): UAMC-BX-02[H], UAMC-BX-05[M], UAMC-BX-06[M], UAMC-BX-09[L], UAMC-BX-10[L], UAMC-BX-11[L]
- imarket-agentworkflow-partner-transform-request.liquid (4): UAMC-BX-02[H], UAMC-BX-03[M], UAMC-BX-04[M], UAMC-BX-06[M]
- importantpolicyupdate (1): DC-BX-65[L]
- lexisnexis-completecomputer-riskdata-construct-request.liquid (2): LN-02[H], LN-07[L]
- lexisnexis-completecomputer-riskdata-transform-request.liquid (2): LN-01[H], LN-12[L]
- lexisnexis-completecomputer-riskdata-transform-response.liquid (5): LN-02[H], LN-03[H], LN-04[H], LN-05[H], LN-15[H]
- lexisnexis-completecomputer-riskdata-transform-subject-B.liquid (3): LN-02[H], LN-06[M], LN-13[L]
- lexisnexis-completecomputer-riskdata-transform-subject-N.liquid (3): LN-02[H], LN-06[M], LN-13[L]
- lexisnexis-completecomputer-riskdata-transform-subject-P.liquid (3): LN-02[H], LN-06[M], LN-13[L]
- lexisnexis-completecomputer-riskdata-validate-request.liquid (4): LN-09[M], LN-10[L], LN-11[L], LN-14[L]
- lexisnexis-completedirectorsandofficers-riskdata-construct-request.liquid (2): LN-02[H], LN-07[L]
- lexisnexis-completedirectorsandofficers-riskdata-transform-request.liquid (2): LN-01[H], LN-12[L]
- lexisnexis-completedirectorsandofficers-riskdata-transform-response.liquid (5): LN-02[H], LN-03[H], LN-04[H], LN-05[H], LN-15[H]
- lexisnexis-completedirectorsandofficers-riskdata-transform-subject-B.liquid (3): LN-02[H], LN-06[M], LN-13[L]
- lexisnexis-completedirectorsandofficers-riskdata-transform-subject-N.liquid (3): LN-02[H], LN-06[M], LN-13[L]
- lexisnexis-completedirectorsandofficers-riskdata-transform-subject-P.liquid (3): LN-02[H], LN-06[M], LN-13[L]
- lexisnexis-completedirectorsandofficers-riskdata-validate-request.liquid (4): LN-09[M], LN-10[L], LN-11[L], LN-14[L]
- mdm-completecomputer-createcustomer-request.liquid (4): MDM-01[H], MDM-02[M], MDM-03[L], MDM-04[L]
- mdm-completedirectorsandofficers-createcustomer-request.liquid (4): MDM-01[H], MDM-02[M], MDM-03[L], MDM-04[L]
- mta (1): N14[L]
- mta-conf (1): N5[H]
- mta-confirmation (3): DC-BX-66[M], DC-BX-68[M], DC-BX-69[M]
- mtapolicyconfirmation (5): DC-LB-47[H], DC-LB-48[M], DC-LB-50[M], DC-LB-51[M], DC-LB-53[L]
- mtaq-conf (1): N5[H]
- mtaquoteconfirmation (7): DC-LB-47[H], DC-BX-66[M], DC-BX-68[M], DC-LB-48[M], DC-LB-50[M], DC-LB-51[M], DC-LB-53[L]
- nb-conf (1): N5[H]
- nbq-conf (1): N5[H]
- newbusiness-confirmation (3): DC-BX-66[M], DC-BX-67[M], DC-BX-68[M]
- newbusinesspolicyconfirmation (5): DC-LB-47[H], DC-LB-48[M], DC-LB-50[M], DC-LB-51[M], DC-LB-53[L]
- newbusinessquoteconfirmation (8): DC-LB-47[H], DC-BX-66[M], DC-BX-67[M], DC-BX-68[M], DC-LB-48[M], DC-LB-50[M], DC-LB-51[M], DC-LB-53[L]
- paycol-cc-retrievepaymentdetails-transform-request.liquid (1): PAY-BX-05[M]
- paycol-cc-retrievepaymentdetails-transform-response.liquid (5): PAY-BX-01[B], PAY-BX-02[H], PAY-BX-03[M], PAY-BX-04[M], PAY-BX-05[M]
- pricingenrichment-completecomputer-postcode-transform-request.liquid (3): PE-BX-03[M], PE-BX-04[M], PE-BX-05[L]
- pricingenrichment-completecomputer-postcode-transform-response.liquid (4): PE-BX-01[H], PE-BX-02[H], PE-BX-04[M], PE-BX-06[L]
- rdn (1): N5[H]
- reinst (1): N5[H]
- reinstatementconfirmation (2): DC-BX-66[M], DC-BX-68[M]
- reinstatementpolicyconfirmation (5): DC-LB-47[H], DC-LB-48[M], DC-LB-50[M], DC-LB-51[M], DC-LB-53[L]
- renewal (2): N7[M], N18[L]
- renewal-conf (1): N5[H]
- renewal-invite (1): N5[H]
- renewalconfirmation (2): DC-BX-66[M], DC-BX-68[M]
- renewaldetailsnotification (2): DC-BX-66[M], DC-BX-68[M]
- renewalinvite (2): DC-BX-66[M], DC-BX-68[M]
- rinv (3): N11[M], N19[M], N7[M]
- rinv-wodv (1): N7[M]
- salesforce-completecomputer-quote-transform-request.liquid (5): SF-06[H], SF-07[M], SF-09[M], SF-05[L], SF-08[L]
- salesforce-completedirectorsandofficers-quote-transform-request.liquid (5): SF-06[H], SF-07[M], SF-09[M], SF-05[L], SF-08[L]
- sparta-completecomputers-brokeraccount-transform-request.liquid (1): SPA-06[L]
- sparta-completecomputers-brokeraccount-transform-response.liquid (6): SPA-01[H], SPA-04[H], SPA-02[M], SPA-03[M], SPA-05[M], SPA-07[L]
- sparta-completedirectorsandofficers-brokeraccount-transform-request.liquid (1): SPA-06[L]
- sparta-completedirectorsandofficers-brokeraccount-transform-response.liquid (6): SPA-01[H], SPA-04[H], SPA-02[M], SPA-03[M], SPA-05[M], SPA-07[L]
- SubjectLine (1): N12[M]
- to/cc/bcc/from (1): N12[M]
- uamc-agent-transform-additionalContactType.liquid (1): UAMC-BX-12[L]
- uamc-agent-transform-request.liquid (3): UAMC-BX-02[H], UAMC-BX-07[M], UAMC-BX-09[L]
- uamc-agent-validate-request.liquid (1): UAMC-BX-01[H]
- uamc-agentgroup-account-transform-request.liquid (6): UAMC-BX-02[H], UAMC-BX-05[M], UAMC-BX-06[M], UAMC-BX-09[L], UAMC-BX-10[L], UAMC-BX-11[L]
- uamc-agentgroup-partner-transform-request.liquid (4): UAMC-BX-02[H], UAMC-BX-04[M], UAMC-BX-06[M], UAMC-BX-08[L]

## 3.4 By field / attribute / code token (derived)
- addr.addressType (1): LN-11[L]
- addr.FullAddress (1): LN-09[M]
- addressID (2): LN-06[M], LN-07[L]
- addressType (1): LN-11[L]
- AdjustmentValueType (1): RAD-LB-07[M]
- AgentCommission (1): RAD-BX-07[M]
- AgentGroupName (1): RAD-BX-06[M]
- AgreementCancellationDate (3): DC-BX-47[H], DC-BX-48[M], DC-BX-54[M]
- AgreementReferenceNumber (1): DC-LB-54[H]
- allDocumentIds (1): DC-BX-23[M]
- AllErrors (2): LN-04[H], LN-05[H]
- AnnualGrossPremium (1): DC-BX-67[M]
- AnnualIPT (1): N16[M]
- AnnualPremium (2): DC-BX-67[M], DC-BX-87[M]
- AnnualPremiumTax (1): N16[M]
- assignedValue (1): SPA-05[M]
- BlobName (1): DC-BX-34[L]
- BrokerContactName (1): SF-06[H]
- BuildingName (1): DC-LB-40[L]
- BusinessObjectId (2): DC-BX-24[M], DC-BX-25[M]
- businessObjectId (1): DC-BX-38[L]
- CancellationRefund (4): DC-BX-52[M], DC-BX-55[M], DC-LB-38[M], DC-LB-43[M]
- capstoneLimit (2): LN-03[H], LN-15[H]
- ChangesMadeToMembersBenefitsInPast12Months (1): DC-LB-57[M]
- ClaimClassCode (2): RAD-BX-12[M], RAD-LB-09[M]
- claimDocumentation (1): CH-BX-03[H]
- ClaimsHistory (1): DC-BX-57[M]
- ClaimSource (1): RAD-BX-26[H]
- ClassCode (2): RAD-BX-12[M], RAD-LB-09[M]
- classId (1): DC-BX-46[L]
- ClauseReference (2): DC-BX-72[M], N9[L]
- ClauseTitle (1): DC-BX-72[M]
- CommercialPremiumAdjustmentYN (2): RAD-LB-07[M], RAD-BX-10[L]
- CommissionDefault (1): RAD-BX-07[M]
- CommissionOverride (1): RAD-BX-07[M]
- CommissionRate (1): RAD-BX-05[M]
- CompeleteComputers (1): SF-05[L]
- CompeleteDirectorsAndOfficers (1): SF-05[L]
- CorrelationId (1): DC-BX-36[M]
- CostCategories (1): CH-BX-06[L]
- CountConvictions (1): DC-BX-71[M]
- CoverageWorkAreas (1): RAD-BX-13[M]
- createdFrom (1): DC-BX-26[L]
- CreateDocumentRequest (2): DC-BX-40[M], DC-LB-35[M]
- CreatedOn (1): ABS-P4[M]
- CurrentPolicyClauses (2): DC-BX-85[H], N11[M]
- CurrentPremisesClauses (1): DC-BX-85[H]
- CustomerAddressCity (2): DC-BX-49[L], DC-LB-40[L]
- CustomerAddressLine2 (1): DC-LB-40[L]
- dateOfBirth (1): LN-12[L]
- DateOfLoss (2): DC-BX-58[M], DC-BX-59[M]
- dateTime (5): DC-BX-59[M], DC-BX-60[M], DC-BX-82[M], DC-BX-77[L], N14[L]
- DayOneUpliftPercentage (1): DC-BX-76[M]
- deliveryMethod (1): DC-BX-44[M]
- DistributionChannel (1): RAD-BX-25[L]
- DocumentationType (1): CH-BX-07[L]
- documentChannel (1): DC-BX-42[L]
- DocumentCorrelationId (1): DC-BX-34[L]
- documentLink (2): DC-BX-28[L], DC-BX-46[L]
- DocumentMetaData (1): DC-BX-53[M]
- DocumentModel (1): DC-BX-53[M]
- DocumentName (1): DC-BX-36[M]
- DocumentRef (2): DC-BX-25[M], DC-BX-43[L]
- DocumentReferenceID (1): DC-BX-34[L]
- documentType (3): DC-LB-28[H], N13[H], DC-BX-45[L]
- EffectiveDate (3): DC-BX-54[M], DC-BX-66[M], DC-LB-48[M]
- EffectiveFromDate (1): DC-BX-60[M]
- EmailAddress (2): DC-BX-24[M], DC-BX-25[M]
- EmailAddressedTo (1): DC-BX-25[M]
- EmailRequired (5): DC-BX-30[L], DC-BX-34[L], DC-BX-42[L], DC-LB-27[L], DC-LB-34[L]
- endorsementItem (1): DC-LB-65[L]
- endorsementItem.variableValue (1): DC-LB-65[L]
- endorsementList (2): DC-BX-72[M], DC-BX-74[L]
- EnrichmentData (1): RAD-BX-11[M]
- enrichmentData (1): LN-15[H]
- EnrichmentID (1): RAD-BX-07[M]
- EPLRequired (1): DC-LB-65[L]
- errorCode (1): LN-14[L]
- errorMessage (1): LN-14[L]
- EventTimeStamp (2): DC-BX-47[H], N21[L]
- eventType (1): LN-09[M]
- ExcessAmend (1): RAD-BX-03[H]
- ExcessAmendYN (1): RAD-BX-03[H]
- ExcessValue (1): RAD-LB-04[M]
- ExpiringCorePrem (1): RAD-BX-09[H]
- externalAPIName (1): DC-BX-79[H]
- fileName (2): DC-BX-30[L], DC-BX-34[L]
- FileName (3): N13[H], DC-LB-26[L], N22[L]
- FirstName (2): DC-BX-68[M], DC-LB-50[M]
- FirstPremiumTax (1): N16[M]
- FloatingCoverages2345Excesses (1): RAD-BX-25[L]
- FullAddress (2): PE-BX-02[H], LN-09[M]
- GetEndorsements (1): DC-BX-79[H]
- GrossPremium (1): DC-BX-67[M]
- HasAmendmends (3): DC-BX-80[M], DC-LB-57[M], N15[L]
- HasBreach (2): DC-BX-76[M], DC-LB-62[L]
- HasClaims (2): DC-BX-80[M], N15[L]
- HasFloodHistory (1): DC-BX-80[M]
- HasInsured (1): DC-BX-76[M]
- iMarket (1): UAMC-BX-03[M]
- IN_ABS_MaterialDamageAnnualizedValue (1): ABS-P1[M]
- IN_AOMS_EmailLink_URL (1): DC-LB-46[H]
- IN_AOMS_EmailSubject (1): DC-BX-33[M]
- IN_AOMS_PolicyEffectiveDate (2): DC-BX-48[M], DC-BX-56[L]
- IN_AOMS_PostTown (1): DC-BX-49[L]
- IN_AOMS_RenewalDate (1): DC-BX-82[M]
- IN_AOMS_TotalReturnPremium (3): DC-BX-52[M], DC-LB-38[M], DC-LB-43[M]
- IN_AOMS_URL_Link_1 (1): DC-LB-46[H]
- IN_Radar_ClaimsHist_ClaimId (1): RAD-BX-26[H]
- IN_Radar_ClaimsHist_TotalClaimAmount (1): RAD-BX-26[H]
- IN_Radar_CommercialAdjustmentValue (1): RAD-BX-07[M]
- IN_Radar_Instanda (2): RAD-BX-12[M], RAD-LB-09[M]
- IN_Radar_InsurableEntityMonthsType (1): RAD-BX-15[M]
- IN_Radar_InsurableEntityValueTypeMonths (1): RAD-BX-15[M]
- IN_Radar_InsuredInterestID (2): RAD-BX-12[M], RAD-LB-09[M]
- IN_Radar_KeyName (1): RAD-LB-11[M]
- IN_Radar_PolicyPeriodId (1): RAD-BX-16[M]
- IN_Radar_QuoteSubId (1): RAD-BX-23[L]
- IN_Radar_RenewalAdjustmentValue (1): RAD-BX-10[L]
- installmentId (1): ABS-B18[L]
- InstallmentRef (1): ABS-B18[L]
- Instances.endorsementList.size (1): DC-BX-72[M]
- InsuredInterestID (2): RAD-BX-26[H], RAD-BX-12[M]
- InsuredLongName (3): ABS-P12[H], ABS-P4[M], N15[L]
- InsuredName (6): SF-06[H], DC-BX-24[M], DC-BX-33[M], DC-LB-18[M], DC-LB-29[M], MDM-02[M]
- isEmailSent (3): DC-BX-30[L], DC-BX-34[L], DC-LB-27[L]
- IsExtractNewEndorsements (1): DV-BX-05[M]
- isMatched (1): DV-BX-06[L]
- IsOperatingInHighRiskSector (1): DC-LB-57[M]
- IsReinstatement (1): ABS-P15[M]
- KeyName (1): RAD-BX-25[L]
- LastName (2): DC-BX-68[M], DC-LB-50[M]
- lossDateTime (1): CH-BX-01[H]
- LossDetails (1): RAD-BX-04[H]
- MasterSetId (1): RAD-BX-25[L]
- MasterSetRevision (1): RAD-BX-25[L]
- mimeType (2): DC-BX-39[L], DC-LB-34[L]
- minOccurs (1): DC-BX-69[M]
- MostRecentCCJDate (2): DC-BX-77[L], N14[L]
- msg.type (1): LN-05[H]
- MTACancellationReinstatement_COUNT (2): ABS-B12[H], ABS-P9[H]
- mtcEffectiveDate (3): ABS-P15[M], ABS-P4[M], ABS-P7[L]
- multiItem (1): DC-BX-79[H]
- multiItem.multiItem (1): DC-BX-79[H]
- multiItems (1): DC-BX-79[H]
- MultiLoc (1): RAD-BX-07[M]
- NumberOfBankruptcies (1): N15[L]
- OpaqueDataXMLBase64 (1): DC-BX-36[M]
- OrganisationName (1): DC-BX-69[M]
- OUT_ClaimsHist_ClaimAmount (1): RAD-BX-26[H]
- OUT_ClaimsHist_ClassCode (1): CH-BX-07[L]
- OUT_ClaimsHist_LossDate (1): RAD-BX-26[H]
- OUT_ClaimsHist_LossDateTime (1): RAD-BX-26[H]
- OUT_Radar_anyEntityWorkAreas (1): RAD-BX-09[H]
- OUT_Radar_API_Coverage (1): RAD-BX-05[M]
- OUT_Radar_API_PremisesCoverage (1): RAD-BX-05[M]
- OUT_Radar_FloatingEntityWorkAreas (1): RAD-BX-09[H]
- OUT_Radar_ModelVersion (1): RAD-BX-21[L]
- OUT_Radar_Premises_WorkAreas (1): RAD-BX-09[H]
- OUT_Radar_RnlTargetAdjRatio (1): RAD-BX-21[L]
- OUT_Radar_SubmissionId (1): RAD-BX-20[M]
- OUT_Radar_WorkAreas (1): RAD-BX-09[H]
- PackageId (1): DC-BX-34[L]
- parentrefCode (1): UAMC-BX-10[L]
- PolicyId (6): ABS-B12[H], ABS-P9[H], ABS-P17[M], ABS-B17[L], ABS-B21[L], ABS-P18[L]
- PolicyInceptionDateText (1): DC-BX-60[M]
- PolicyNumber (6): DC-LB-54[H], DC-BX-81[M], N7[M], ABS-P3[L], DC-BX-38[L], DC-BX-62[L]
- PolicyOverview (3): DC-BX-50[M], DC-LB-40[L], DC-LB-45[L]
- policyPeriod (2): RAD-BX-06[M], RAD-LB-06[M]
- PolicyWording (3): DC-BX-50[M], DC-LB-40[L], DC-LB-45[L]
- PostTown (3): DC-BX-70[H], DC-BX-49[L], DC-LB-40[L]
- Premises_IndexList (2): DC-BX-73[M], DC-BX-89[M]
- PremisesSubsidenceExcessAmendYN (1): RAD-BX-03[H]
- PremiumDetails (1): DC-BX-67[M]
- PremiumExcludingIPT (1): DC-BX-67[M]
- PremiumIncludingIPT (1): DC-BX-67[M]
- PreviousPolicyClauses (1): DC-BX-85[H]
- PreviousPremisesClauses (1): DC-BX-85[H]
- PrimaryTrade (2): SF-06[H], DC-LB-61[L]
- PrimaryTradeCode (1): RAD-LB-06[M]
- ProcessingBranch (2): DC-BX-81[M], DC-LB-67[L]
- ProductCode (1): RAD-BX-25[L]
- ProductName (3): DC-BX-34[L], DC-BX-37[L], DC-LB-33[L]
- QuoteRef (3): DC-LB-54[H], LN-09[M], DC-BX-34[L]
- QuoteSubID (1): RAD-BX-23[L]
- remove_first (2): ABS-B21[L], ABS-P18[L]
- RenewalDate (3): DC-BX-81[M], DC-BX-82[M], DC-LB-66[L]
- RenewalPremiumAdjustmentYN (1): RAD-BX-10[L]
- SalespersonEmail (2): SF-06[H], DC-BX-25[M]
- SalespersonName (2): DC-BX-68[M], DC-LB-50[M]
- SaleStage (3): SF-07[M], DC-BX-38[L], DC-LB-34[L]
- SmartComm (2): DC-BX-25[M], DC-BX-67[M]
- strategyOutput (1): LN-15[H]
- strategyOutput.outputs (1): LN-15[H]
- SubjectLine (1): DC-LB-18[M]
- subjectSuffix (1): DC-LB-25[L]
- SubmissionID (1): RAD-BX-20[M]
- SubmissionType (1): RAD-BX-25[L]
- SubsidiaryCompany (1): DC-BX-50[M]
- TechnicalPremiumAdjustmentYN (1): RAD-LB-07[M]
- term.count.suffix (2): ABS-B12[H], ABS-P9[H]
- ToDate (1): DC-BX-60[M]
- TotalAnnualPremium (2): DC-BX-67[M], DC-BX-87[M]
- TotalFirstPremium (2): DC-BX-67[M], DC-LB-49[M]
- TotalLastYearPremium (2): DC-BX-87[M], DC-BX-88[L]
- TotalReturnPremium (4): DC-BX-52[M], DC-BX-55[M], DC-LB-38[M], DC-LB-43[M]
- TradeCode (1): RAD-LB-06[M]
- transactionId (1): DC-BX-40[M]
- UatOnly (1): UAMC-BX-09[L]
- VariableValue (1): DC-BX-79[H]
- variableValue (2): DC-LB-65[L], N9[L]
- WasLitigationAgainstProposerDirectorOrPartner (1): DC-LB-64[L]
- WelfareLegislation (2): DC-BX-80[M], DC-LB-57[M]
- WorkAreas (1): RAD-BX-02[H]

## 3.5 Aliases and earlier IDs -> canonical finding
- N4 -> DC-BX-70
- N8 -> DC-BX-71
- N6 -> DC-BX-72
- N2 -> DC-BX-73
- N1 -> DC-BX-73
- N17 -> DC-BX-74
- CF-2 -> DC-BX-75
- N10 -> DC-BX-79
- Q46 -> DC-LB-54
- C2 -> DC-LB-54
- DMS2 -> DC-LB-56
- RR11 -> RAD-BX-01
- RO2 -> RAD-BX-01
- LATENT-1 -> RAD-BX-02
- RQ3 -> RAD-BX-04
- RO5 -> RAD-BX-04
- RO6 -> RAD-BX-07
- RQ8 -> RAD-BX-08
- RO7 -> RAD-BX-08
- PRE_7209 (re-scoped) -> RAD-BX-10
- PRC-02b -> RAD-BX-12
- RR2 -> RAD-BX-13
- RO4 -> RAD-BX-13
- PERF-01 -> RAD-BX-14
- PRC-01 -> RAD-BX-16
- RO8 -> RAD-BX-16
- PRC-07 -> RAD-BX-17
- May v2 "unified handler" -> RAD-BX-21
- PRC-05 -> RAD-BX-22
- cf. DC-BX-78 -> RAD-BX-24
- PERF-03 -> RAD-BX-25
- RN-008 -> RAD-BX-25
- RN-011 -> RAD-BX-25
- LATENT-1 -> RAD-LB-03
- N1 -> DC-BX-73 (duplicate, not counted)
- N2 -> DC-BX-73 (duplicate, not counted)
- N4 -> DC-BX-70 (duplicate, not counted)
- N6 -> DC-BX-72 (duplicate, not counted)
- N8 -> DC-BX-71 (duplicate, not counted)
- N10 -> DC-BX-79 (duplicate, not counted)
- N17 -> DC-BX-74 (duplicate, not counted)

## 3.6 By transaction (derived)
- NB (52) [part 1/3]: ABS-P9[H], DC-BX-70[H], DC-BX-79[H], DC-LB-46[H], DC-LB-47[H], DC-LB-54[H], DC-LB-55[H], N5[H], RAD-BX-02[H], RAD-BX-17[H], ABS-P15[M], ABS-P17[M], DC-BX-66[M], DC-BX-67[M], DC-BX-68[M], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-76[M], DC-BX-80[M]
- NB (52) [part 2/3]: DC-BX-81[M], DC-BX-89[M], DC-LB-48[M], DC-LB-49[M], DC-LB-50[M], DC-LB-51[M], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], N16[M], RAD-BX-12[M], RAD-BX-13[M], RAD-BX-16[M], RAD-LB-09[M], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-78[L], DC-BX-83[L]
- NB (52) [part 3/3]: DC-BX-84[L], DC-BX-92[L], DC-LB-52[L], DC-LB-53[L], DC-LB-61[L], DC-LB-63[L], DC-LB-66[L], N15[L], RAD-BX-10[L], RAD-BX-21[L], RAD-BX-22[L], RAD-BX-25[L]
- MTA (49) [part 1/3]: ABS-B12[H], ABS-P9[H], DC-BX-70[H], DC-BX-79[H], DC-LB-54[H], DC-LB-55[H], DC-LB-58[H], N5[H], RAD-BX-17[H], ABS-P15[M], DC-BX-66[M], DC-BX-68[M], DC-BX-69[M], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-76[M], DC-BX-80[M], DC-BX-81[M], DC-BX-82[M]
- MTA (49) [part 2/3]: DC-BX-89[M], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], N16[M], RAD-BX-12[M], RAD-BX-13[M], RAD-BX-16[M], RAD-LB-09[M], RAD-LB-11[M], DC-BX-45[L], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-78[L], DC-BX-83[L], DC-BX-92[L], DC-LB-61[L], DC-LB-62[L]
- MTA (49) [part 3/3]: DC-LB-63[L], DC-LB-64[L], DC-LB-65[L], DC-LB-67[L], N14[L], RAD-BX-10[L], RAD-BX-21[L], RAD-BX-22[L], RAD-BX-25[L]
- RENEWAL (60) [part 1/3]: ABS-B12[H], ABS-P9[H], DC-BX-79[H], DC-BX-85[H], N5[H], RAD-BX-01[H], RAD-BX-02[H], RAD-BX-03[H], RAD-BX-04[H], RAD-BX-09[H], RAD-BX-17[H], RAD-BX-26[H], ABS-P17[M], ABS-P4[M], DC-BX-66[M], DC-BX-68[M], DC-BX-71[M], DC-BX-73[M], DC-BX-80[M], DC-BX-82[M]
- RENEWAL (60) [part 2/3]: DC-BX-86[M], DC-BX-87[M], DC-BX-89[M], N16[M], N7[M], RAD-BX-05[M], RAD-BX-06[M], RAD-BX-07[M], RAD-BX-08[M], RAD-BX-11[M], RAD-BX-12[M], RAD-BX-13[M], RAD-BX-14[M], RAD-BX-15[M], RAD-BX-16[M], RAD-BX-18[M], RAD-BX-20[M], CH-BX-07[L], DC-BX-27[L], DC-BX-45[L]
- RENEWAL (60) [part 3/3]: DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-83[L], DC-BX-84[L], DC-BX-88[L], DC-BX-90[L], DC-BX-91[L], DC-BX-92[L], DC-LB-23[L], DC-LB-32[L], DC-LB-66[L], N18[L], RAD-BX-10[L], RAD-BX-19[L], RAD-BX-21[L], RAD-BX-22[L], RAD-BX-23[L], RAD-BX-24[L], RAD-BX-25[L]
- REINSTATEMENT (15): ABS-B12[H], ABS-P9[H], DC-LB-46[H], DC-LB-47[H], ABS-P15[M], ABS-P4[M], DC-BX-66[M], DC-BX-68[M], DC-LB-48[M], DC-LB-50[M], DC-LB-51[M], ABS-P7[L], DC-BX-27[L], DC-LB-23[L], DC-LB-53[L]
- CANCELLATION (21) [part 1/2]: ABS-B12[H], ABS-P9[H], DC-BX-47[H], DC-LB-36[H], DC-BX-48[M], DC-BX-50[M], DC-BX-52[M], DC-BX-53[M], DC-BX-54[M], DC-BX-55[M], DC-LB-37[M], DC-LB-38[M], DC-LB-39[M], DC-LB-42[M], DC-LB-43[M], DC-LB-44[M], DC-BX-49[L], DC-BX-56[L], DC-LB-40[L], DC-LB-41[L]
- CANCELLATION (21) [part 2/2]: DC-LB-45[L]
- QUOTE (61) [part 1/4]: ABS-P12[H], CH-BX-01[H], CH-BX-02[H], CH-BX-03[H], DC-BX-70[H], DC-BX-79[H], DC-LB-54[H], DC-LB-55[H], DC-LB-58[H], DV-BX-01[H], DV-BX-02[H], LN-02[H], MDM-01[H], PE-BX-02[H], RAD-BX-03[H], RAD-BX-04[H], RAD-LB-02[H], SF-06[H], SPA-01[H], SPA-04[H]
- QUOTE (61) [part 2/4]: ABS-B15[M], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-76[M], DC-BX-80[M], DC-BX-81[M], DC-BX-82[M], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], LN-09[M], PAY-BX-05[M], RAD-BX-07[M], RAD-BX-13[M], SF-07[M], SF-09[M], DC-BX-34[L], DC-BX-38[L]
- QUOTE (61) [part 3/4]: DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-78[L], DC-BX-83[L], DC-BX-84[L], DC-BX-91[L], DC-BX-92[L], DC-LB-52[L], DC-LB-61[L], DC-LB-62[L], DC-LB-63[L], DC-LB-64[L], DC-LB-65[L], DC-LB-66[L], RAD-BX-19[L], RAD-BX-23[L], RAD-LB-12[L], RAD-LB-13[L], SF-05[L]
- QUOTE (61) [part 4/4]: SF-08[L]
- CLAIMS (20): CH-BX-01[H], CH-BX-02[H], CH-BX-03[H], RAD-BX-26[H], RAD-LB-02[H], CH-BX-04[M], DC-BX-57[M], DC-BX-58[M], DC-BX-59[M], DC-BX-60[M], RAD-BX-07[M], RAD-BX-12[M], RAD-BX-16[M], RAD-LB-05[M], RAD-LB-09[M], CH-BX-06[L], CH-BX-07[L], DC-BX-61[L], DC-BX-62[L], DC-BX-65[L]
- PAYMENT (5): PAY-BX-01[B], PAY-BX-02[H], PAY-BX-03[M], PAY-BX-04[M], PAY-BX-05[M]
- BROKER_AGENT (30) [part 1/2]: PAY-BX-02[H], SF-06[H], SPA-01[H], SPA-04[H], UAMC-BX-01[H], UAMC-BX-02[H], ABS-P4[M], DC-BX-68[M], DC-LB-50[M], PAY-BX-03[M], RAD-BX-06[M], RAD-BX-07[M], SF-09[M], SPA-02[M], SPA-03[M], SPA-05[M], UAMC-BX-03[M], UAMC-BX-04[M], UAMC-BX-05[M], UAMC-BX-06[M]
- BROKER_AGENT (30) [part 2/2]: UAMC-BX-07[M], DC-BX-84[L], DC-LB-63[L], SPA-06[L], SPA-07[L], UAMC-BX-08[L], UAMC-BX-09[L], UAMC-BX-10[L], UAMC-BX-11[L], UAMC-BX-12[L]
- DOCUMENT_EMAIL (127) [part 1/7]: CH-BX-03[H], DC-BX-35[H], DC-BX-47[H], DC-BX-70[H], DC-BX-79[H], DC-BX-85[H], DC-LB-28[H], DC-LB-30[H], DC-LB-36[H], DC-LB-46[H], DC-LB-47[H], DC-LB-54[H], DC-LB-55[H], DC-LB-58[H], N13[H], N5[H], SPA-01[H], DC-BX-23[M], DC-BX-24[M], DC-BX-25[M]
- DOCUMENT_EMAIL (127) [part 2/7]: DC-BX-32[M], DC-BX-33[M], DC-BX-36[M], DC-BX-40[M], DC-BX-44[M], DC-BX-48[M], DC-BX-50[M], DC-BX-52[M], DC-BX-53[M], DC-BX-55[M], DC-BX-60[M], DC-BX-66[M], DC-BX-67[M], DC-BX-68[M], DC-BX-69[M], DC-BX-71[M], DC-BX-72[M], DC-BX-73[M], DC-BX-76[M], DC-BX-80[M]
- DOCUMENT_EMAIL (127) [part 3/7]: DC-BX-81[M], DC-BX-82[M], DC-BX-86[M], DC-BX-87[M], DC-BX-89[M], DC-LB-18[M], DC-LB-19[M], DC-LB-20[M], DC-LB-21[M], DC-LB-22[M], DC-LB-24[M], DC-LB-29[M], DC-LB-31[M], DC-LB-35[M], DC-LB-37[M], DC-LB-38[M], DC-LB-39[M], DC-LB-43[M], DC-LB-48[M], DC-LB-49[M]
- DOCUMENT_EMAIL (127) [part 4/7]: DC-LB-50[M], DC-LB-51[M], DC-LB-56[M], DC-LB-57[M], DC-LB-59[M], DC-LB-60[M], N11[M], N12[M], N16[M], N19[M], N20[M], N3[M], N7[M], RAD-BX-16[M], SF-09[M], CH-BX-07[L], DC-BX-26[L], DC-BX-27[L], DC-BX-28[L], DC-BX-29[L]
- DOCUMENT_EMAIL (127) [part 5/7]: DC-BX-30[L], DC-BX-31[L], DC-BX-34[L], DC-BX-37[L], DC-BX-38[L], DC-BX-39[L], DC-BX-41[L], DC-BX-42[L], DC-BX-43[L], DC-BX-45[L], DC-BX-46[L], DC-BX-49[L], DC-BX-56[L], DC-BX-74[L], DC-BX-75[L], DC-BX-77[L], DC-BX-78[L], DC-BX-83[L], DC-BX-84[L], DC-BX-88[L]
- DOCUMENT_EMAIL (127) [part 6/7]: DC-BX-90[L], DC-BX-91[L], DC-BX-92[L], DC-LB-23[L], DC-LB-25[L], DC-LB-26[L], DC-LB-27[L], DC-LB-32[L], DC-LB-33[L], DC-LB-34[L], DC-LB-40[L], DC-LB-41[L], DC-LB-52[L], DC-LB-53[L], DC-LB-61[L], DC-LB-62[L], DC-LB-63[L], DC-LB-64[L], DC-LB-65[L], DC-LB-66[L]
- DOCUMENT_EMAIL (127) [part 7/7]: DC-LB-67[L], N14[L], N15[L], N18[L], N21[L], N22[L], N9[L]

## 3.7 By severity and fix status
- Blocking (1): PAY-BX-01 (Every unpaid instalment response is invalid.)
- High (51) [part 1/5]: ABS-B12 (The reinstatement policy reference can break the ABS transac), ABS-B13 (The template reads only the Function App input shape.), ABS-B14 (The template depends on the filter naming setting.), ABS-P12 (Typed text can break the policy call.), ABS-P13 (The template reads only the Function App input shape.), ABS-P9 (The reinstatement policy ID can break the ABS transaction se), CH-BX-01 (A claim with no loss date breaks the response.), CH-BX-02 (A claim with no recovery breaks the response.), CH-BX-03 (Typed text can break the response.), DC-BX-35 (hh (12-hour) in date: yyyy-MM-ddThh:mm:ssZ.), DC-BX-47 (hh in EventTimeStamp (L15) and AgreementCancellationDate (L5), DC-BX-70 (Customer or premises city is not escaped.)
- High (51) [part 2/5]: DC-BX-79 (The templates read a different GetEndorsements shape from th), DC-BX-85 (The renewal invitation needs its clause arrays at the root, ), DC-LB-28 (No terminal else on the documentType chain.), DC-LB-30 (hh in the time field. Twin of DC-BX-35.), DC-LB-36 (hh in both dates. Twin of DC-BX-47.), DC-LB-46 (Url reads IN_AOMS_EmailLink_URL in 4 of 5 LB email bodies.), DC-LB-47 (is not escaped. Twin of DC-BX-N5.), DC-LB-54 (The LB policy schedules print the quote reference where the ), DC-LB-55 (The LB templates depend on a syntax level the host may not r), DC-LB-58 (Customer city is not escaped in the MTA policy schedule.), DV-BX-01 (Clause text and previous premises data can break the respons), DV-BX-02 (Removed premises are valid only at level 22.)
- High (51) [part 3/5]: LN-01 (An ampersand breaks the XML request.), LN-02 (A quote breaks the JSON.), LN-03 (A response with no capstones is invalid.), LN-04 (Information messages are reported as errors.), LN-05 (A single message is read as a list.), LN-15 (A reply with one capstone is sent as single characters.), MDM-01 (Typed text can break the customer request.), N13 (if/elsif chains on FileName with no else.), N5 (No escape. A URL with a query string (?a=1&b=2) produces ill), PAY-BX-02 (A response with neither payment type is invalid.), PE-BX-01 (The enrichment response is valid only at level 22.), PE-BX-02 (An address with a quote breaks the response.)
- High (51) [part 4/5]: RAD-BX-01 (The JSON is only valid if the engine trims all whitespace ar), RAD-BX-02 (The request depends on a hidden host step that decodes base6), RAD-BX-03 (Amended premises excesses are never sent to Radar.), RAD-BX-04 (Typed text can break the request.), RAD-BX-09 (Floating and location work areas can never be sent.), RAD-BX-17 (The NB/MTA response writes no commas between work areas.), RAD-BX-26 (Claims History amounts and dates do not reach Radar.), RAD-LB-01 (The JSON is only valid if the engine trims all whitespace ar), RAD-LB-02 (Typed text can break the request.), RAD-LB-03 (The request depends on the same hidden base64 decode step.), SF-06 (Typed text can break the quote request.), SPA-01 (Broker identifiers are written as raw numbers.)
- High (51) [part 5/5]: SPA-04 (Typed text can break the broker response.), UAMC-BX-01 (Every agent validation error is invalid JSON.), UAMC-BX-02 (Typed text can break agent and agency requests.)
- Example fix, not deployed (74) [part 1/4]: PAY-BX-01[B], ABS-B12[H], ABS-B13[H], ABS-P12[H], ABS-P9[H], CH-BX-01[H], CH-BX-02[H], CH-BX-03[H], DC-BX-35[H], DC-BX-47[H], DC-BX-70[H], DC-LB-28[H], DC-LB-30[H], DC-LB-36[H], DC-LB-47[H], DC-LB-55[H], DC-LB-58[H], DV-BX-01[H], DV-BX-02[H], LN-01[H]
- Example fix, not deployed (74) [part 2/4]: LN-02[H], LN-03[H], LN-04[H], LN-05[H], LN-15[H], MDM-01[H], PAY-BX-02[H], PE-BX-01[H], PE-BX-02[H], RAD-BX-26[H], SF-06[H], SPA-01[H], SPA-04[H], UAMC-BX-01[H], UAMC-BX-02[H], ABS-B15[M], ABS-B20[M], ABS-B6[M], ABS-P1[M], ABS-P14[M]
- Example fix, not deployed (74) [part 3/4]: CH-BX-04[M], DC-BX-23[M], DC-BX-48[M], DC-BX-54[M], DC-BX-57[M], DC-BX-66[M], DC-BX-69[M], DC-BX-76[M], DC-BX-80[M], DC-BX-86[M], DC-BX-87[M], DC-LB-18[M], DC-LB-19[M], DC-LB-29[M], DC-LB-37[M], DC-LB-42[M], DC-LB-48[M], DC-LB-56[M], DC-LB-57[M], DV-BX-03[M]
- Example fix, not deployed (74) [part 4/4]: LN-06[M], PAY-BX-05[M], SF-07[M], SPA-02[M], ABS-B16[L], ABS-B17[L], ABS-B5/B7[L], DC-BX-62[L], DC-BX-77[L], DC-BX-88[L], DC-LB-26[L], DC-LB-41[L], DC-LB-53[L], DC-LB-62[L]
- Fix described, no example (89) [part 1/5]: DC-LB-54[H], N13[H], N5[H], RAD-BX-01[H], RAD-BX-03[H], RAD-BX-04[H], RAD-BX-17[H], RAD-LB-01[H], RAD-LB-02[H], ABS-P15[M], ABS-P4[M], ABS-P5[M], DC-BX-24[M], DC-BX-36[M], DC-BX-58[M], DC-BX-60[M], DC-BX-71[M], DC-BX-72[M], DC-LB-20[M], DC-LB-31[M]
- Fix described, no example (89) [part 2/5]: DC-LB-59[M], DC-LB-60[M], DV-BX-04[M], LN-09[M], MDM-02[M], N11[M], N12[M], N16[M], N19[M], N20[M], N3[M], N7[M], PAY-BX-04[M], PE-BX-03[M], PE-BX-04[M], RAD-BX-05[M], RAD-BX-06[M], RAD-BX-07[M], RAD-BX-08[M], RAD-BX-11[M]
- Fix described, no example (89) [part 3/5]: RAD-BX-12[M], RAD-BX-13[M], RAD-BX-14[M], RAD-BX-15[M], RAD-BX-18[M], RAD-LB-04[M], RAD-LB-05[M], RAD-LB-06[M], RAD-LB-08[M], RAD-LB-09[M], RAD-LB-10[M], SPA-03[M], SPA-05[M], UAMC-BX-03[M], UAMC-BX-05[M], UAMC-BX-07[M], ABS-B23[L], ABS-P3[L], DC-BX-31[L], DC-BX-41[L]
- Fix described, no example (89) [part 4/5]: DC-BX-43[L], DC-BX-74[L], DC-BX-83[L], DC-BX-92[L], DC-LB-27[L], DC-LB-34[L], DC-LB-65[L], DV-BX-06[L], LN-07[L], LN-10[L], LN-13[L], N14[L], N15[L], N18[L], N21[L], N22[L], N9[L], PE-BX-05[L], PE-BX-07[L], RAD-BX-19[L]
- Fix described, no example (89) [part 5/5]: RAD-BX-24[L], RAD-BX-25[L], RAD-LB-13[L], SF-05[L], SF-08[L], SPA-06[L], SPA-07[L], UAMC-BX-08[L], UAMC-BX-12[L]
- Recommended action (owner confirmation or host test first) (76) [part 1/4]: ABS-B14[H], ABS-P13[H], DC-BX-79[H], DC-BX-85[H], DC-LB-46[H], RAD-BX-02[H], RAD-BX-09[H], RAD-LB-03[H], ABS-P17[M], DC-BX-25[M], DC-BX-40[M], DC-BX-59[M], DC-BX-67[M], DC-BX-68[M], DC-BX-73[M], DC-BX-81[M], DC-BX-82[M], DC-BX-89[M], DC-LB-21[M], DC-LB-22[M]
- Recommended action (owner confirmation or host test first) (76) [part 2/4]: DC-LB-35[M], DC-LB-49[M], DC-LB-50[M], DV-BX-05[M], PAY-BX-03[M], RAD-BX-16[M], RAD-BX-20[M], RAD-LB-07[M], RAD-LB-11[M], SF-09[M], UAMC-BX-04[M], UAMC-BX-06[M], ABS-B18[L], ABS-B19[L], ABS-B21[L], ABS-P18[L], ABS-P6[L], ABS-P7[L], CH-BX-06[L], CH-BX-07[L]
- Recommended action (owner confirmation or host test first) (76) [part 3/4]: DC-BX-29[L], DC-BX-34[L], DC-BX-37[L], DC-BX-38[L], DC-BX-39[L], DC-BX-42[L], DC-BX-45[L], DC-BX-61[L], DC-BX-65[L], DC-BX-75[L], DC-BX-78[L], DC-BX-84[L], DC-BX-90[L], DC-BX-91[L], DC-LB-33[L], DC-LB-40[L], DC-LB-45[L], DC-LB-61[L], DC-LB-63[L], DC-LB-64[L]
- Recommended action (owner confirmation or host test first) (76) [part 4/4]: DC-LB-66[L], DC-LB-67[L], LN-11[L], LN-12[L], LN-14[L], MDM-03[L], MDM-04[L], PE-BX-06[L], RAD-BX-10[L], RAD-BX-21[L], RAD-BX-22[L], RAD-BX-23[L], RAD-LB-12[L], UAMC-BX-09[L], UAMC-BX-10[L], UAMC-BX-11[L]
- Closed / accepted by owner (21) [part 1/2]: DC-BX-32[M], DC-BX-33[M], DC-BX-44[M], DC-BX-50[M], DC-BX-52[M], DC-BX-53[M], DC-BX-55[M], DC-LB-24[M], DC-LB-38[M], DC-LB-43[M], DC-BX-26[L], DC-BX-27[L], DC-BX-28[L], DC-BX-30[L], DC-BX-46[L], DC-BX-49[L], DC-BX-56[L], DC-LB-23[L], DC-LB-25[L], DC-LB-32[L]
- Closed / accepted by owner (21) [part 2/2]: DC-LB-52[L]
- Open (no fix position) (3): DC-LB-39[M], DC-LB-44[M], DC-LB-51[M]
# 6. CROSS-PRODUCT COMPARISON ITEMS (not defects; never counted as findings)
- 33 items. R15 (work system) holds 9 more for Radar requests, not reconciled.
- DC-X-01 | area: Policy schedules | class: DRIFT | severity: High | policy identifier on policy schedules | detail: policy identifier on policy schedules
- DC-X-02 | area: Policy schedules | class: DRIFT | severity: High | value-element layout | detail: value-element layout
- DC-X-03 | area: Policy schedules | class: SHARED-ISSUE | severity: Medium | Yes / No defaults | detail: `Yes`/`No` defaults
- DC-X-04 | area: Policy schedules | class: ONE-SIDED-FIX | severity: High | customer or premises PostTown escape | detail: customer or premises `PostTown` escape
- DC-X-05 | area: Policy schedules | class: ONE-SIDED-FIX | severity: Medium | defaults the quote already has | detail: defaults the quote already has
- DC-X-06 | area: Policy schedules | class: EXPECTED | severity: — | excess amount handling | detail: excess amount handling
- DC-X-07 | area: Policy schedules | class: SHARED-ISSUE | severity: Medium | convictions loop | detail: convictions loop
- DC-X-08 | area: Policy schedules | class: SHARED-ISSUE | severity: Medium | clause validation | detail: clause validation
- DC-X-09 | area: Policy schedules | class: EXPECTED | severity: — | premises and index model | detail: premises and index model
- DC-X-10 | area: Policy schedules | class: EXPECTED | severity: — | GetEndorsements input | detail: GetEndorsements input
- DC-X-11 | area: Policy schedules | class: DRIFT | severity: Low | broker number and name | detail: broker number and name
- DC-X-12 | area: Policy schedules | class: DRIFT | severity: Low | MTA quote reference elements | detail: MTA quote reference elements
- DC-X-13 | area: Policy schedules | class: ONE-SIDED-FIX | severity: Medium | header element order | detail: header element order
- DC-X-14 | area: Policy schedules | class: DRIFT | severity: Low | gate case handling | detail: gate case handling
- DC-X-15 | area: Policy schedules | class: DRIFT | severity: Medium | wall construction percentage source | detail: wall construction percentage source
- RAD-X-01 | area: Pricing (Radar) | class: ONE-SIDED-FIX | severity: Medium | Agent: LB reads the field that exists; BX does not. | detail: Agent: LB reads the field that exists; BX does not. BX policyPeriod.Agent (absent, RAD-BX-06); LB policyPeriod.AgentGroupName (populated).
- RAD-X-02 | area: Pricing (Radar) | class: ONE-SIDED-FIX | severity: Medium | Commission rate: sent by LB, never by BX. | detail: Commission rate: sent by LB, never by BX. BX gates on OUT_Radar_<Cover>CR (absent, RAD-BX-05); LB reads OUT_Radar_<Cover>CommissionRate (present).
- RAD-X-03 | area: Pricing (Radar) | class: DRIFT | severity: Low | TransactionSequence: number in BX, string in LB. | detail: TransactionSequence: number in BX, string in LB. BX 1; LB "1". The hand-over example uses a number.
- RAD-X-04 | area: Pricing (Radar) | class: ONE-SIDED-FIX | severity: Low | Root fields: LB and the BX renewal request follow RN-008/RN-011; the BX NB/MTA request does not. | detail: Root fields: LB and the BX renewal request follow RN-008/RN-011; the BX NB/MTA request does not. LB and BX renewal read IN_Radar_KeyName, PolicyNumberPrefix, CreatedFrom and IN_Radar_DistributionChannel. The BX NB/MTA request hardcodes smc_uk and BX and omits the other two.
- RAD-X-05 | area: Pricing (Radar) | class: DRIFT | severity: Low | Master-set fields: BX only. | detail: Master-set fields: BX only. BX sends MasterSetId/MasterSetRevision as the literal "string" and (NB/MTA request) the per-period RadarMasterSetID/Revision; LB sends none.
- RAD-X-06 | area: Pricing (Radar) | class: DRIFT | severity: Medium | Excess value: string in BX, number in LB. | detail: Excess value: string in BX, number in LB. BX "ExcessValue": "250"; LB "ExcessValue": 5000 (after stripping £ and commas). One API, two types.
- RAD-X-07 | area: Pricing (Radar) | class: DRIFT | severity: Medium | Claims: three different shapes. | detail: Claims: three different shapes. BX renewal merges Claims History API claims into the current period (RN-003) and sends ClassCode on those only; LB sends ClassCode on declared claims and has no Claims History API merge; the BX NB/MTA request has neither.
- RAD-X-08 | area: Pricing (Radar) | class: SHARED-ISSUE | severity: High | Shared defects: same code, same fault. | detail: Shared defects: same code, same fault. Trailing-comma marker (RAD-BX-01/LB-01), no JSON escaping (BX-04/LB-02), base64 dependency (BX-02/LB-03), raw numerics (BX-07/LB-05), capstone gate (BX-11/LB-08), claims IDs (BX-12/LB-09), bare .size (BX-14/LB-10). Matching code is not proof of good code.
- RAD-X-09 | area: Pricing (Radar) | class: ONE-SIDED-FIX | severity: High | Work-area separators: LB and the BX renewal response have them, the BX NB/MTA response does not. | detail: Work-area separators: LB and the BX renewal response have them, the BX NB/MTA response does not. RAD-BX-17.
- RAD-X-10 | area: Pricing (Radar) | class: DRIFT | severity: Medium | Renewal target ratio: number in BX, string in LB. | detail: Renewal target ratio: number in BX, string in LB. BX writes 0 / 1.01749331; LB writes "0" / "1.01749331". The stored payload values match (BX 0.0, LB '0'), so the difference reaches Instanda. May item PRC-06.
- RAD-X-11 | area: Pricing (Radar) | class: DRIFT | severity: Medium | Submission ID: different key names; the BX value is not stored. | detail: Submission ID: different key names; the BX value is not stored. RAD-BX-20.
- RAD-X-12 | area: Pricing (Radar) | class: DRIFT | severity: Low | Floating work areas: BX returns them, LB drops them. | detail: Floating work areas: BX returns them, LB drops them. BX writes FloatingEntity_WorkAreas; LB has no equivalent. Radar returned floating notes for BX in the reverse-engineered sample (ExpiringCorePrem); unknown for LB.
- RAD-X-13 | area: Pricing (Radar) | class: SHARED-ISSUE | severity: Medium | Shared response defects. | detail: Shared response defects. Raw numerics (RAD-BX-18/LB-05), quote sub-ID source (BX-23/LB-12).
- ABS-P1 | area: ABS policy | class: ONE-SIDED-FIX | severity: — | D&O is better than the baseline here. | detail: BX: Not validated | LB: Equivalent validated | D&O is better than the baseline here.
- ABS-P2 | area: ABS policy | class: DRIFT | severity: — | Header wording only. | detail: BX: "ABS CompleteComputer Policy Transform" | LB: "ABS DirectorsandOfficers Policy Event Transform" | Header wording only.
- SF-1 | area: MDM & Salesforce | class: DRIFT | severity: — | Carried in. Each template matches its own payload (real samples). In CC the two dates can never differ. Decision needed: adopt the split in CC, or record as a p | detail: BX: Entered and amended dates both read `IN_Salesforce_QuoteDate` (lines 67–68) | LB: `IN_Salesforce_QuoteEnteredDate` and `IN_Salesforce_QuoteAmendedDate`, both validated | Carried in. Each template matches its own payload (real samples). In CC the two dates can never differ. Decision needed: adopt the split in CC, or record as a product exception (SF-4).
- SF-2 | area: MDM & Salesforce | class: DRIFT | severity: — | Carried in. Same version, date and description, but three lines of logic differ. One file changed without a version change. | detail: BX: 1.1.0.0, 2026-07-22 | LB: 1.1.0.0, 2026-07-22 | Carried in. Same version, date and description, but three lines of logic differ. One file changed without a version change.
- LN-X-01 | area: LexisNexis | class: DRIFT | severity: — | With no address list BX returns an error and LB passes. LB has no locations (D20), so the difference may be intended, but the version does not show it. Confirm. | detail: BX: validate-request 1.2.0.0 (2026-10-15) checks that `address` is present (lines 82–84) | LB: The check is absent; same version, date and description | With no address list BX returns an error and LB passes. LB has no locations (D20), so the difference may be intended, but the version does not show it. Confirm.

# 7. RECOMMENDED ACTIONS (owner confirmations and host tests; open unless stated in the source report)
- 79 owner confirmations, 17 host tests listed (the report catalogue counts 16 host tests: W3 also lists HT-5 (v12), carried in from the programme reference v12, which the catalogue does not count). IDs HT-<report>-<n> and W2A-Q<n> are assigned by this file (the reports number them by position); other IDs are the reports' own.
- W2A-Q1 | report: W2a | type: owner confirmation | owner: Product (field confirmation) | Does `IN_AOMS_EmailLink_URL` exist and get populated for D&O, or should LB read `IN_AOMS_URL_Link_1` like BX? | settles/affects: DC-LB-46 | resolved_ids: DC-LB-46
- W2A-Q2 | report: W2a | type: owner confirmation | owner: Product (field confirmation) | Does a broker last-name attribute exist, and what is it called? If not, should `FirstName` carry the full `SalespersonName`? | settles/affects: DC-BX-68, DC-LB-50 | resolved_ids: DC-BX-68, DC-LB-50
- W2A-Q3 | report: W2a | type: owner confirmation | owner: Middleware / integration | Is the Function App server on UTC? (Believed yes; confirmation pending.) Run the host tests in the appendix | settles/affects: DC-BX-35, 47, 65; DC-BX-26, 57; N12 | resolved_ids: DC-BX-35, DC-BX-47, DC-BX-65, DC-BX-26, DC-BX-57, N12
- W2A-Q4 | report: W2a | type: owner confirmation | owner: Middleware / integration | Which DotLiquid version and syntax compatibility level does the Function App use? Run the added host test: a double-backslash replace prints two backslashes at DotLiquid20 and one at 2.1 or later. | settles/affects: DC-BX-N12, DC-LB-18, 29 | resolved_ids: DC-LB-18, DC-LB-29
- W2A-Q5 | report: W2a | type: owner confirmation | owner: Developer / BA | Which escape pattern for backslashes, tabs and carriage returns in the insured name: the regex replace (default level only), split and join (all levels), or cleaning the value upstream? | settles/affects: DC-BX-N12, DC-LB-18, 29 | resolved_ids: DC-LB-18, DC-LB-29
- W2A-Q6 | report: W2a | type: owner confirmation | owner: BA | On an unrouted file name, should the request carry an empty value (as proposed) or an error object? | settles/affects: DC-BX-N13, DC-LB-28 | resolved_ids: DC-LB-28
- W2A-Q7 | report: W2a | type: owner confirmation | owner: BA | Should templates validate key fields before emitting rather than send defaults with Status success? | settles/affects: DC-BX-24, 36, N7 and LB twins | resolved_ids: DC-BX-24, DC-BX-36, N7
- W2A-Q8 | report: W2a | type: owner confirmation | owner: BA | ProductName lower-casing intended? SaleStage quote value 'Quote' or 'Quoted'? EmailRequired True for every document? mimeType '1' right for important policy update? Can Instanda send blank trades? | settles/affects: DC-BX-37, 38, 42, 39, 61 | resolved_ids: DC-BX-37, DC-BX-38, DC-BX-42, DC-BX-39, DC-BX-61
- W2A-Q9 | report: W2a | type: owner confirmation | owner: BA | Reinstatement: use the organisation format before go-live? Does D&O need claims experience or important policy update documents? Classification IDs right for D&O? | settles/affects: R1_X12, DC-LB-32, 22 | resolved_ids: DC-LB-32, DC-LB-22
- W2A-Q10 | report: W2a | type: owner confirmation | owner: Schema / D&C (flag) | NB email bodies emit `TotalFirstPremium`; the XSDs offer `TotalAnnualPremium`. Document codes CRIMPUP, CRREINE, LFSAD and unused adjustment codes. DateOfLoss `xs:dateTime` against dd-MM-yyyy. Supply the CISL CreateDocumentRequest contract | settles/affects: DC-BX-67, 45, 59, 40; LB twins | resolved_ids: DC-BX-67, DC-BX-45, DC-BX-59, DC-BX-40
- W2A-Q11 | report: W2a | type: owner confirmation | owner: Mapping notes (flagged, not chased) | Refund source (`CancellationRefund` against `IN_AOMS_TotalReturnPremium`); premium source (`GrossPremium` against `AnnualGrossPremium`) | settles/affects: DC-BX-52, 55, 67, DC-LB-38, 43, 49 | resolved_ids: DC-BX-52, DC-BX-55, DC-BX-67, DC-LB-38, DC-LB-43, DC-LB-49
- SQ-1 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Which XSD copies and which example outputs are current? The Confluence XSDs carry no file version (all say "Version 1.0 on 26/03/2024"). Of the six BX examples checked, two validate against their DT XSD (NB quote, renewal invitation) and four do not (MTA policy, MTA quote, NB policy, renewal schedule). All three D&O examples validate. Error counts are lower bounds: libxml2 stops at the first error in a content model. | settles/affects: XSD validation of the examples all
- SQ-2 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Element order in PolicySchedule. The XSD puts PolicyNumber, ProcessingBranch and RenewalDate after the premium elements. The BX MTA policy and NB policy templates, the MTA quote example and the NB policy example put them before; the MTA policy example and the MTA quote template follow the XSD. The LB MTA policy template writes an empty ProcessingBranch early. Does the consumer need the XSD order? | settles/affects: XSD, templates, examples DC-BX-81, DC-LB-67 | resolved_ids: DC-BX-81, DC-LB-67
- SQ-3 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | IndemnityPeriod and IndemnityPeriodMonths type. The XSD says xs:decimal. The sources hold text such as "6 months" and "12 months". The MTA quote example carries 6 months; both NB examples carry numbers (12, 10). Which is right, and should the template convert the label to a number? | settles/affects: XSD, payloads, examples —
- SQ-4 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Address element order. FullUnstructuredAddressLine is written before County and Country, which the XSD sequence does not allow. Both MTA examples have the same order. | settles/affects: XSD, examples —
- SQ-5 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Clause structure. The agreed MTA policy example writes clause elements flat under PolicyClause and PremiseClause. The XSD and the templates use ClauseDetails and PremisesDetails wrappers. Which does the consumer read? | settles/affects: XSD, example —
- SQ-6 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Envelope. The XSDs root at DocumentModel; the templates write Response then ScheduleDocumentModel. The BX NB policy example adds an InformationAssetType attribute and a DocumentFulfilmentType element the XSD lacks. What is the agreed envelope? | settles/affects: XSD, examples, templates —
- SQ-7 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Clauses under Terrorism. The BX templates write every policy and premises clause a second time under Terrorism (the XSD allows it). Should Terrorism hold every clause or only terrorism ones? | settles/affects: templates, XSD, example DC-BX-75 | resolved_ids: DC-BX-75
- SQ-8 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Previous clauses. The MTA GetEndorsements response also returns PreviousPolicyClauses and PreviousPremisesClauses, which no template reads. Should an MTA schedule show them? | settles/affects: real MTA response —
- SQ-9 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Clause wording as HTML in CDATA. Entities such as &#39; stay literal inside CDATA. Is the wording rendered as HTML? | settles/affects: real responses —
- SQ-10 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Dates with surrounding spaces (MostRecentCCJDate): does the consumer trim them? libxml2 rejects the padded value. | settles/affects: XSD validation DC-BX-77 | resolved_ids: DC-BX-77
- SQ-11 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Quote and policy differences. The BX MTA quote omits ProductCode and ProcessingBranch and adds AgreementReferenceNumber; the NB quote has AgreementReferenceNumber and no PolicyNumber (as the Quote XSD intends). Are these intended? | settles/affects: same-payload diffs —
- SQ-12 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | RenewalDate at MTA-quote stage. The element is mandatory but empty in the Referred payload (present at Bind). Is the date available when the MTA quote document is produced? | settles/affects: Referred and Bind payloads DC-BX-82 | resolved_ids: DC-BX-82
- SQ-13 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | TotalLastYearPremium position. The XSD and the valid invitation example put it after TotalAnnualPremium; both renewal templates put it before AnnualPremium. Confirm the XSD order is the one the consumer needs (the template fix is already proposed). | settles/affects: XSD, example, templates DC-BX-87 | resolved_ids: DC-BX-87
- SQ-14 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Renewal schedule example. Doc_Renewal_Schedule.xml fails the shared renewal XSD: PremiumAmount is unexpected, RenewalDate sits right after EffectiveFromDate, and Excess holds plain amounts where the XSD requires PreviousInformation and UpdatedInformation. One XSD serves both the invitation and the schedule. Which structure is right for the renewal schedule? | settles/affects: XSD validation of the example and of the `-wodv` render —
- SQ-15 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | ClauseStatus on the renewal schedule. The DeltaView invitation prints Current, Added and Removed per clause; the without-DeltaView invitation prints Current for every clause (the value is fixed in the template, no previous-term comparison); the renewal schedule prints no status. Which does each document need? | settles/affects: template difference DC-BX-90 | resolved_ids: DC-BX-90
- SQ-16 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Clause title and code characters. Can a clause library title or code contain & or <? Premises-level titles in the invitation are not escaped. | settles/affects: rendered test DC-BX-86 | resolved_ids: DC-BX-86
- SQ-17 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | QuoteReferenceNumber in the MTA quote. The LB MTA quote writes both AgreementReferenceNumber and QuoteReferenceNumber; the MTA XSD does not define QuoteReferenceNumber (the Quote XSD does). The BX MTA quote writes AgreementReferenceNumber only. Which does the MTA quote contract want? | settles/affects: XSD, templates DC-X-12
- SQ-18 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Policy identifier on the D&O policy schedules. The agreed D&O MTA and NB policy examples carry AgreementReferenceNumber and no PolicyNumber. The deployed LB templates (1.0.0.1) put the quote reference in AgreementReferenceNumber; the earlier 1.0.0.5 MTA fix put the policy number there; the BX policy schedules write PolicyNumber. Which identifier belongs in which element on a policy schedule? | settles/affects: examples, templates, payload DC-LB-54 | resolved_ids: DC-LB-54
- SQ-19 | report: W2b | type: owner confirmation (schema question) | owner: Docs & Comms contract owner | Which XSD set do the LB templates use? Working reading: the _DT set, as for BX (the LB templates and the D&O examples write HasAmountAssociated, which only the DT XSDs define). Confirm, or supply a separate D&O XSD. | settles/affects: templates, examples programme reference v10 §17.5
- CQ-1 | report: W3 | type: owner confirmation | owner: Integration / Pricing | Which BX request and response templates run for NB and MTA? Is CompleteComputersRequest 1.0.0.3 / CompleteComputersResponse 1.0.0.0 still deployed? | settles/affects: RAD-BX-21, RAD-BX-17 | resolved_ids: RAD-BX-21, RAD-BX-17
- CQ-2 | report: W3 | type: owner confirmation | owner: Pricing (Radar) | Does Radar use CommissionRate in the request? | settles/affects: RAD-BX-05 | resolved_ids: RAD-BX-05
- CQ-3 | report: W3 | type: owner confirmation | owner: Pricing (Radar) | Expected JSON types: ExcessValue, TransactionSequence, CoverageRatingNoteValue (sent as strings in requests), renewal target ratio. | settles/affects: RAD-X-03, RAD-X-06, RAD-X-10 | resolved_ids: RAD-X-03, RAD-X-06, RAD-X-10
- CQ-4 | report: W3 | type: owner confirmation | owner: Pricing (Radar) | Claims key: ClaimClassCode (hand-over AC7) or ClassCode (templates)? Source of InsuredInterestID for declared claims: the payload attribute IN_Radar_Instanda (empty on all samples) or IN_Radar_InsuredInterestID (hand-over AC5)? | settles/affects: RAD-BX-12, RAD-LB-09 | resolved_ids: RAD-BX-12, RAD-LB-09
- CQ-5 | report: W3 | type: owner confirmation | owner: Pricing (Radar) | Is "string" accepted for MasterSetId/MasterSetRevision? Should LB send them? | settles/affects: RAD-X-05 | resolved_ids: RAD-X-05
- CQ-6 | report: W3 | type: owner confirmation | owner: Instanda config / Pricing | Which attributes carry the renewal and commercial adjustment flags on a renewal payload? Is -100 a "no adjustment" value? | settles/affects: RAD-BX-10 | resolved_ids: RAD-BX-10
- CQ-7 | report: W3 | type: owner confirmation | owner: Instanda config | Names of the floating and location work-area attributes the request should read. | settles/affects: RAD-BX-09 | resolved_ids: RAD-BX-09
- CQ-8 | report: W3 | type: owner confirmation | owner: Instanda config / Pricing | Why does the LB MTA MF78Z3 carry IN_Radar_KeyName = smc_uk? | settles/affects: RAD-LB-11 | resolved_ids: RAD-LB-11
- CQ-9 | report: W3 | type: owner confirmation | owner: Pricing (Radar) / BA | Does LB support premium adjustments? | settles/affects: RAD-LB-07 | resolved_ids: RAD-LB-07
- CQ-10 | report: W3 | type: owner confirmation | owner: BA | Does RN-003 (Claims History API merge) apply to LB and to BX NB/MTA? | settles/affects: RAD-X-07 | resolved_ids: RAD-X-07
- CQ-11 | report: W3 | type: owner confirmation | owner: Integration | Where should QuoteSubID come from in the response? | settles/affects: RAD-BX-23, RAD-LB-12 | resolved_ids: RAD-BX-23, RAD-LB-12
- CQ-12 | report: W3 | type: owner confirmation | owner: Pricing (Radar) | Were the ERisks and BI questions removed from the renewal request on purpose? | settles/affects: RAD-BX-22 | resolved_ids: RAD-BX-22
- CQ-13 | report: W3 | type: owner confirmation | owner: Pricing (Radar) | Does LB need the floating-entity work areas from the response? | settles/affects: RAD-X-12 | resolved_ids: RAD-X-12
- CQ-14 | report: W3 | type: owner confirmation | owner: Integration (Function App) | Document the pre-render steps: base64 decode (fields, target shape), policyPeriods assembly and order, who sets IN_Radar_PolicyPeriodId, requestTimestamp. | settles/affects: RAD-BX-02, RAD-LB-03, RAD-BX-16 | resolved_ids: RAD-BX-02, RAD-LB-03, RAD-BX-16
- HT-W3-1 | report: W3 | type: host test | owner: Function App owner | Render A,{%- if true -%}⏎ ##M## and check the output is A,##M##. | settles/affects: RAD-BX-01, RAD-LB-01 (and DC-LB-55) | resolved_ids: RAD-BX-01, RAD-LB-01, DC-LB-55
- HT-W3-2 | report: W3 | type: host test | owner: Function App owner | Log one request input after the pre-render step: are …WorkAreas arrays and OUT_PE_PerilDataString an object? | settles/affects: RAD-BX-02, RAD-LB-03, RAD-BX-08 | resolved_ids: RAD-BX-02, RAD-LB-03, RAD-BX-08
- HT-W3-3 | report: W3 | type: host test | owner: Function App owner | {% for i in obj %}{{ i.Key }}|{{ i.key }};{% endfor %} on a decoded object. | settles/affects: RAD-BX-08 | resolved_ids: RAD-BX-08
- HT-W3-4 | report: W3 | type: host test | owner: Function App owner | {% for e in list %}{% if e == 1 %}{% continue %}{% endif %}{{ e }}{% endfor %}. | settles/affects: RAD-BX-25 (April report claim) | resolved_ids: RAD-BX-25
- HT-W3-5 | report: W3 | type: host test | owner: Function App owner | {% if empty_array | size > 0 %}T{% else %}F{% endif %}. | settles/affects: RAD-BX-13 | resolved_ids: RAD-BX-13
- HT-5 (v12) | report: W3 | type: host test | owner: Function App owner | Bare .size on an absent array. | settles/affects: RAD-BX-14, RAD-LB-10 | resolved_ids: RAD-BX-14, RAD-LB-10
- BQ-1 | report: ABS-B | type: owner confirmation | owner: CoE team | Critical – compliance gap. Which DotLiquid syntax level does the host run: the Function App host now, and the Logic Apps host before 01.11.2026? No confirmation is held. It decides whether reinstatement references were or are sent to ABS out of sequence. | settles/affects: ABS-B12, B21 | resolved_ids: ABS-B12, ABS-B21
- BQ-6 | report: ABS-B | type: owner confirmation | owner: Integration | Filter naming and input shape on the host? | settles/affects: ABS-B13, B14 | resolved_ids: ABS-B13, ABS-B14
- BQ-2 | report: ABS-B | type: owner confirmation | owner: Middleware | Has a reinstatement booking been sent on 1.0.0.3? What reference did ABS receive? | settles/affects: ABS-B12 | resolved_ids: ABS-B12
- BQ-3 | report: ABS-B | type: owner confirmation | owner: ABS | Is the missing D&O trailer accepted? Are rates fractions or percentages? Should installmentId follow InstallmentRef? | settles/affects: ABS-B1, B18, B19
- BQ-4 | report: ABS-B | type: owner confirmation | owner: Instanda | Is PolicyId always ".n.n.nnn"? What does RENEWAL_COUNT hold on the first D&O renewal (CC answered: 1.0 gives .2.0.001 on FP7UWU)? | settles/affects: ABS-B21, ABS-B22 | resolved_ids: ABS-B21
- BQ-5 | report: ABS-B | type: owner confirmation | owner: BA | Is the separate terrorism commission rate intended (CC)? | settles/affects: Drift
- BQ-7 | report: ABS-B | type: owner confirmation | owner: ABS | How is an out-of-sequence transaction handled: rejected, or held with later transactions queued behind it? | settles/affects: ABS-B12 | resolved_ids: ABS-B12
- PQ-1 | report: ABS-P | type: owner confirmation | owner: CoE team | Critical – compliance gap. Which DotLiquid syntax level does the host run: the Function App host now, and the Logic Apps host before 01.11.2026? No confirmation is held. It decides whether reinstatement policy IDs were or are sent to ABS out of sequence. | settles/affects: ABS-P9, ABS-P18 | resolved_ids: ABS-P9, ABS-P18
- PQ-2 | report: ABS-P | type: owner confirmation | owner: Integration | Must Logic Apps still be able to call this template? | settles/affects: ABS-P13 | resolved_ids: ABS-P13
- PQ-3 | report: ABS-P | type: owner confirmation | owner: ABS | Is one fixed message id accepted? Are both date formats accepted? | settles/affects: ABS-P6, ABS-P7 | resolved_ids: ABS-P6, ABS-P7
- PQ-4 | report: ABS-P | type: owner confirmation | owner: Instanda | What does RENEWAL_COUNT hold on the first D&O renewal? | settles/affects: ABS-P17 | resolved_ids: ABS-P17
- PQ-5 | report: ABS-P | type: owner confirmation | owner: Instanda | Can the reinstatement count be sent as a number (the ABS input schema types it as one)? What does it hold when a reinstatement is sent: does it already include the cancellation? Is IsReinstatement always a boolean? Does PolicyId always start with a full stop? | settles/affects: ABS-P9, ABS-P15, ABS-P18 | resolved_ids: ABS-P9, ABS-P15, ABS-P18
- PQ-6 | report: ABS-P | type: owner confirmation | owner: ABS | How is an out-of-sequence transaction handled: rejected, or held with later transactions queued behind it? Is .1.01.001 read as .1.1.001? | settles/affects: ABS-P9 | resolved_ids: ABS-P9
- AQ-1 | report: W1-A | type: owner confirmation | owner: Salesforce | Which sale stages are sent, and what Stage__c should Referred, Expired and others have? | settles/affects: SF-07 | resolved_ids: SF-07
- AQ-2 | report: W1-A | type: owner confirmation | owner: Sparta / Instanda | Are account, agent, group, branch and partner identifiers numbers or text? Can they have leading zeros or letters? | settles/affects: SPA-01 | resolved_ids: SPA-01
- AQ-3 | report: W1-A | type: owner confirmation | owner: Integration | What does the Function App pass to each template: content, root names, body, input? | settles/affects: SF-09, SPA-02 | resolved_ids: SF-09, SPA-02
- AQ-4 | report: W1-A | type: owner confirmation | owner: Sparta | Is the order broker then partner guaranteed, and are both always returned? | settles/affects: SPA-03 | resolved_ids: SPA-03
- AQ-5 | report: W1-A | type: owner confirmation | owner: MDM | Is the fixed validity start date intended? Are blank address lines accepted? | settles/affects: MDM-03, MDM-04 | resolved_ids: MDM-03, MDM-04
- AQ-6 | report: W1-A | type: owner confirmation | owner: Salesforce / Instanda | Adopt the separate entered and amended dates in CC? | settles/affects: SF-1 | resolved_ids: SF-1
- LQ-1 | report: W1-L | type: owner confirmation | owner: Integration | When the LexisNexis XML reply is converted to JSON, does a single repeated element (one message, one capstone) become a one-item list, or a single object or string? | settles/affects: LN-05, LN-15 | resolved_ids: LN-05, LN-15
- LQ-2 | report: W1-L | type: owner confirmation | owner: LexisNexis | Which message types exist besides W and E? | settles/affects: LN-04 | resolved_ids: LN-04
- LQ-3 | report: W1-L | type: owner confirmation | owner: LexisNexis | Can a reply have no capstones, or exactly one? Is five the most it returns, or is five the capstoneLimit? | settles/affects: LN-03, LN-15 | resolved_ids: LN-03, LN-15
- LQ-4 | report: W1-L | type: owner confirmation | owner: Instanda / LexisNexis | Is the missing address check in D&O intended? | settles/affects: LN-X-01 | resolved_ids: LN-X-01
- LQ-5 | report: W1-L | type: owner confirmation | owner: LexisNexis | Are an empty dateOfBirth and a numeric or text addressID accepted? | settles/affects: LN-07, LN-12 | resolved_ids: LN-07, LN-12
- LQ-6 | report: W1-L | type: owner confirmation | owner: Integration | Which address types are valid, and should the template force type C? | settles/affects: LN-11 | resolved_ids: LN-11
- LQ-7 | report: W1-L | type: owner confirmation | owner: Integration | How does the Function App decide that LexisNexis validation failed: errorCode, a non-empty errorMessage list, or any output? Is capstoneLimit always supplied? | settles/affects: LN-14, LN-03 | resolved_ids: LN-14, LN-03
- LQ-8 | report: W1-L | type: owner confirmation | owner: Integration | Do the subject templates always receive the construct request output (which adds the addressIDs), never the raw Instanda input? | settles/affects: LN-06 | resolved_ids: LN-06
- LQ-9 | report: W1-L | type: owner confirmation | owner: LexisNexis | Which address line should carry town, county and country? The sample request puts town in line 4 and county in line 5; the templates put city in line 3 and the country ("GB") in line 5. Mapping only (D13), no defect raised. | settles/affects: –
- WQ-1 | report: W4 | type: owner confirmation | owner: Integration | Is any JSON reader in the chain tolerant of a trailing comma? | settles/affects: UAMC-BX-01 | resolved_ids: UAMC-BX-01
- WQ-2 | report: W4 | type: owner confirmation | owner: Paycol | Is a single broker transaction an object or a list? Are dates text? | settles/affects: PAY-BX-03, PAY-BX-04 | resolved_ids: PAY-BX-03, PAY-BX-04
- WQ-3 | report: W4 | type: owner confirmation | owner: Instanda / Pricing | RD-49: Radar reads the IN_Radar_ claim attributes. Do IN_Radar_ loss date, loss cause and class code exist, or are they planned? Is IN_Radar_ClaimsHist_TotalClaimAmount total incurred, or paid plus outstanding (equal on FP7UWU)? Should declared claims also move to IN_Radar_ for amount and cause? Do payloads without IN_Radar_ claim attributes (X3TPXB, BX30087695) still occur? | settles/affects: RAD-BX-26, CH-BX-07 | resolved_ids: RAD-BX-26, CH-BX-07
- WQ-4 | report: W4 | type: owner confirmation | owner: Claims | Can recoveries and loss date be absent? Should CostCategories and Movements be mapped? | settles/affects: CH-BX-01, CH-BX-02, CH-BX-06 | resolved_ids: CH-BX-01, CH-BX-02, CH-BX-06
- WQ-5 | report: W4 | type: owner confirmation | owner: Pricing Enrichment | What is postcodeRegion? Are postcodes always upper case with a space? | settles/affects: PE-BX-04, PE-BX-06 | resolved_ids: PE-BX-04, PE-BX-06
- WQ-6 | report: W4 | type: owner confirmation | owner: UAMC | Is county the right field for country? Which spelling of parentRefCode is read? Are placeholder addresses accepted? Does iMarket need sole traders? | settles/affects: UAMC-BX-03, 04, 06, 10 | resolved_ids: UAMC-BX-03, UAMC-BX-04, UAMC-BX-06, UAMC-BX-10
- WQ-7 | report: W4 | type: owner confirmation | owner: Integration | Is IsExtractNewEndorsements a boolean? Which DotLiquid level does the host run? | settles/affects: DV-BX-02, DV-BX-05, PE-BX-01 | resolved_ids: DV-BX-02, DV-BX-05, PE-BX-01
- HT-ABS-B-1 | report: ABS-B | type: host test | owner: Function App owner | {{ "1" | plus: 1 }} (2 or 11) | settles/affects: ABS-B12 and ABS-P9 | resolved_ids: ABS-B12, ABS-P9
- HT-ABS-B-2 | report: ABS-B | type: host test | owner: Function App owner | {{ "AbC" | downcase }} (abc) | settles/affects: ABS-B14 | resolved_ids: ABS-B14
- HT-ABS-P-1 | report: ABS-P | type: host test | owner: Function App owner | {{ "1" | plus: 1 }} (2 or 11) | settles/affects: ABS-P9 and ABS-B12 | resolved_ids: ABS-P9, ABS-B12
- HT-W1-A-1 | report: W1-A | type: host test | owner: Function App owner | Log one input for each template | settles/affects: SF-09, SPA-02 | resolved_ids: SF-09, SPA-02
- HT-W1-A-2 | report: W1-A | type: host test | owner: Function App owner | {{ 'A"B' | split: '\' | join: '\\' | replace: '"', '\"' }} | settles/affects: MDM-01, SF-06, SPA-04 (example fix on the host) | resolved_ids: MDM-01, SF-06, SPA-04
- HT-W1-L-1 | report: W1-L | type: host test | owner: Function App owner | {% if 1 == 2 %}a{% else if 1 == 3 %}b{% endif %} (b on this engine) | settles/affects: LN-04 | resolved_ids: LN-04
- HT-W1-L-2 | report: W1-L | type: host test | owner: Function App owner | {{ obj.size }} on an object with three fields | settles/affects: LN-05 | resolved_ids: LN-05
- HT-W1-L-3 | report: W1-L | type: host test | owner: Function App owner | {% for x in "ABC" %}[{{ x }}]{% endfor %} ([A][B][C] on this engine), plus one real reply with a single capstone through the host conversion | settles/affects: LN-15 | resolved_ids: LN-15
- HT-W4-1 | report: W4 | type: host test | owner: Function App owner | {% if a != null and if b != null %}x{% endif %} | settles/affects: PAY-BX-01 | resolved_ids: PAY-BX-01
- HT-W4-2 | report: W4 | type: host test | owner: Function App owner | Render A,{%- if true -%}⏎ ##M## and check the output is A,##M## (HT-W3-1) | settles/affects: DV-BX-02, PE-BX-01 | resolved_ids: DV-BX-02, PE-BX-01
- HT-W4-3 | report: W4 | type: host test | owner: Function App owner | One DeltaView call with a removed premises | settles/affects: DV-BX-02 | resolved_ids: DV-BX-02

# 8. EXAMPLE FIXES REGISTER (illustrative; a better fix may be used if it resolves the issue)
- F1 (Radar W3) | findings: RAD-BX-01, RAD-LB-01, RAD-BX-19 | change: Replace capture-and-marker with a separator variable: {% assign sep = "" %} … {{ sep }}{ … }{% assign sep = "," %}. Works at every syntax level and with zero items. | risk: Whitespace only for valid outputs; fixes invalid output at level 20. | target: all six (LB response not needed)
- F2 (Radar W3) | findings: RAD-BX-04, RAD-LB-02 | change: JSON-escape free text with a level-independent chain: | split: '\' | join: '\\' | replace: '"', '\"' | strip_newlines (Programme Reference v12 §13.1). Same developer/BA decision as W2a D1; tabs need an extra step. | risk: None for normal text; a backslash or quote is now sent escaped. | target: all four requests
- F3 (Radar W3) | findings: RAD-BX-07, RAD-BX-18, RAD-LB-04, RAD-LB-05 | change: | default: 0 on every numeric emit (or validate and return an error object, BA choice). Excess: | default: '0' before the strip. | risk: Values change only when the source is missing (invalid output becomes 0). | target: all six
- F4 (Radar W3) | findings: RAD-BX-03 | change: Gate on premise.Premises<Peril>ExcessAmendYN == "Yes" (five sites per template). | risk: Values change: Radar receives amended excesses, so prices can change. Pricing sign-off first. | target: BX request, BX renewal request
- F5 (Radar W3) | findings: RAD-BX-05 | change: Read OUT_Radar_API_Coverage<n>_CommissionRate (floating, n = 1–6) and OUT_Radar_API_PremisesCoverage<n>_CommissionRate (premises, n = 1, 6). | risk: Structure changes: CommissionRate added. Pricing to confirm it is wanted (CQ-2). | target: BX request, BX renewal request
- F6 (Radar W3) | findings: RAD-BX-06 | change: "Agent": "{{ policyPeriod.AgentGroupName }}" (as LB). | risk: Values change: Agent populated. | target: BX request, BX renewal request
- F7 (Radar W3) | findings: RAD-BX-08 | change: {% if item.Key != "DT_EngFin_Postcode_FileKey" %}. | risk: Structure changes: one enrichment row per premise removed. | target: BX request, BX renewal request
- F8 (Radar W3) | findings: RAD-BX-09 | change: Gate on OUT_Radar_WorkAreas and premise.OUT_Radar_Premises_WorkAreas once Instanda confirms (CQ-7). | risk: Structure changes when the arrays are populated. | target: BX request, BX renewal request
- F9 (Radar W3) | findings: RAD-BX-13, RAD-BX-14, RAD-LB-10 | change: {% assign n = x | size %}{% if n > 0 %}. | risk: Renewal request: empty work-area arrays no longer sent (behaviour change). | target: BX request, BX renewal request, LB request
- F10 (Radar W3) | findings: RAD-BX-11, RAD-LB-08, RAD-BX-24 | change: Test != blank instead of != '' / != "n/a" only. | risk: Structure changes: empty capstones and blank trades omitted. | target: all four requests
- F11 (Radar W3) | findings: RAD-BX-12, RAD-LB-09 | change: Declared claims: {{ claim.IN_Radar_Instanda | default: "-1" }} (the attribute the payload carries; default also fires on an empty value on this engine). Claims History API loop: keep IN_Radar_InsuredInterestID per AC5–AC6. Key ClaimClassCode if Radar confirms (CQ-4). | risk: Values change; key name may change. | target: all four requests
- F12 (Radar W3) | findings: RAD-BX-15 | change: IN_Radar_InsurableEntityValueTypeMonths. | risk: Values change: "" becomes "Months". | target: BX renewal request
- F13 (Radar W3) | findings: RAD-BX-16 | change: Add an else branch (treat as current), or have the host always set the period ID; owner decision. | risk: Values change only when the ID is unexpected. | target: BX renewal request
- F14 (Radar W3) | findings: RAD-BX-17 | change: Add {%- if forloop.last == false -%},{%- endif -%} to the four loops (as the renewal response), or retire 1.0.0.0. | risk: None for 0–1 items; valid output for 2+. | target: BX response
- F15 (Radar W3) | findings: RAD-BX-20, RAD-X-10, RAD-X-11 | change: Align response key names and types across products after Instanda confirms the attributes. | risk: Values / key names change. | target: BX renewal response, LB response
- F16 (Radar W3) | findings: RAD-BX-21, RAD-BX-25, RAD-LB-13 | change: Decide the live BX templates; sync or retire the stale pair; apply RN-008/RN-011 to any request kept; header hygiene. | risk: Depends on decision. | target: BX request, BX response, LB response
- F17 (Radar W3) | findings: RAD-BX-02, RAD-LB-03 | change: No template change: document the decode step in the integration runbook and add it to the host tests (HT-W3-2). Optional guard: skip when the value is a string. | risk: None. | target: host / runbook
- F18 (Radar W3) | findings: RAD-LB-06 | change: Gate on policyPeriod.PrimaryTradeCode == "B566 28B" (confirm the trade code with BA). | risk: Values change: flats question sent for that trade. | target: LB request
- W2b proposed next version: dc-completecomputer-mta-schedule-transform-request.liquid -> dc-completecomputer-mta-schedule-transform-request_PROPOSED_1_5_0_1.liquid (v1.5.0.1); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dc-completecomputer-mtaquoteschedule-transform-request.liquid -> dc-completecomputer-mtaquoteschedule-transform-request_PROPOSED_1_5_0_1.liquid (v1.5.0.1); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dc-completecomputer-newbusiness-schedule-transform-request.liquid -> dc-completecomputer-newbusiness-schedule-transform-request_PROPOSED_1_5_0_1.liquid (v1.5.0.1); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dc-completecomputer-newbusinessquoteschedule-transform-request.liquid -> dc-completecomputer-newbusinessquoteschedule-transform-request_PROPOSED_1_5_0_1.liquid (v1.5.0.1); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dc-completecomputer-renewalinvitationschedule-transform-request.liquid -> dc-completecomputer-renewalinvitationschedule-transform-request_PROPOSED_1_5_0_1.liquid (v1.5.0.1); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dc-completecomputer-renewalschedule-wodv-transform-request.liquid -> dc-completecomputer-renewalschedule-wodv-transform-request_PROPOSED_1_0_0_1.liquid (v1.0.0.1); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dc-completecomputer-renewalinvitationschedule-wodv-transform-request.liquid -> dc-completecomputer-renewalinvitationschedule-wodv-transform-request_PROPOSED_1_1_0_1.liquid (v1.1.0.1); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dao_mtapolicyschedule-transform-request.liquid -> dao_mtapolicyschedule-transform-request_PROPOSED_1_0_0_2.liquid (v1.0.0.2); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dao_mtaquoteschedule-transform-request.liquid -> dao_mtaquoteschedule-transform-request_PROPOSED_1_0_0_2.liquid (v1.0.0.2); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dao_newbusinesspolicyschedule-transform-request.liquid -> dao_newbusinesspolicyschedule-transform-request_PROPOSED_1_0_0_2.liquid (v1.0.0.2); findings whose fix_ref names an F-code are applied in these files
- W2b proposed next version: dao_newbusinessquoteschedule-transform-request.liquid -> dao_newbusinessquoteschedule-transform-request_PROPOSED_1_0_0_2.liquid (v1.0.0.2); findings whose fix_ref names an F-code are applied in these files
- All other findings carry their example fix in the `fix` field of their record (section 4).

# 9. LEGACY DEFECTS RAISED IN MAY 2026 (re-checked against the current templates; may already exist in Jira under these IDs)

## 9.1 Radar BX legacy defects (Radar-BX_legacy-defect-status_v1.2_071226)
- Legacy ID: PRE_7209 | Source: Pricing v2 | Defect (as raised): Renewal adjustment gate reads the wrong attribute (`RenewalPremiumAdjustmentYN`; May report: the source carries `IN_Radar_RenewalPremiumAdjustmentYN`) | Severity then: High | Layer: 1 | Status now: UNCHANGED, VALIDATE | Evidence in the current release: `CompleteComputersRenewalRequest` 1.0.0.4 lines 94 and 110 still read `RenewalPremiumAdjustmentYN` (the May fix was not applied). None of the five current BX payloads carries `IN_Radar_RenewalPremiumAdjustmentYN`. NB VDS9FP and MTA GH9YLS carry the unprefixed flag (`"No"`). The renewal payloads (Z8HG6S, ZYFB53, XD3EAL) carry neither. The May evidence payload (MTATES) is not in the repo, so the defect can be neither reproduced nor ruled out. | W3 link: RAD-BX-10 | Next action (owner): Instanda configuration: which attribute holds the renewal adjustment flag today? Supply a renewal with a renewal adjustment applied (UAT T-10).
- Legacy ID: PRC-02b | Source: Pricing v2 | Defect (as raised): `InsuredInterestID` has no `default: "-1"` on the two declared-claims loops (renewal) | Severity then: High | Layer: 1 | Status now: RESOLVED, RESIDUAL | Evidence in the current release: `CompleteComputersRenewalRequest` 1.0.0.4 lines 715 and 729 now read `claim.Instanda | default: "-1"`, as the May report specified. Residual: `Instanda` is on no payload. The declared claims carry `IN_Radar_Instanda` (empty on all six sample claims), so `"-1"` is always sent. `CompleteComputersRequest` 1.0.0.3 line 700 still has no default and sends `""`. | W3 link: RAD-BX-12 | Next action (owner): Fix F11 (prefix and default); Pricing to answer CQ-4 (source and key name).
- Legacy ID: PRC-07 | Source: Pricing v2 | Defect (as raised): Response: no comma between work-area items (invalid JSON when a list has 2+ items) | Severity then: Critical | Layer: 1 | Status now: PARTLY RESOLVED | Evidence in the current release: `CompleteComputersRenewalResponse` 1.0.0.3: separators added to all four work-area loops (lines 40, 51, 77, 88); a response with 2 notes per list renders valid (case BXS-03, proven locally). `CompleteComputersResponse` 1.0.0.0 (lines 30, 41, 67, 78) still has none and renders invalid on the same case. The May report counted five loops; there are four. | W3 link: RAD-BX-17 | Next action (owner): Integration: which BX response template is live for NB/MTA (CQ-1). If 1.0.0.0 is live, apply F14 or retire it.
- Legacy ID: PERF-01 / D1 | Source: Pricing v2, Lineage | Defect (as raised): Bare `.size` on possibly-null arrays (fatal under Logic Apps) | Severity then: Critical | Layer: 4 | Status now: CHANGED, NOT EFFECTIVE | Evidence in the current release: `CompleteComputersRenewalRequest` 1.0.0.4: bare `.size` 15 → 0 (legacy 1.0.0.0 → current); replaced by `{% if x | size > 0 %}` as the May report recommended. DotLiquid ignores filters inside a condition, so the test is only "is `x` truthy" and an empty array passes: the real renewal Z8HG6S now sends seven empty `CoverageWorkAreas` arrays (proven locally). The claims block, which assigns the size first, works. `CompleteComputersRequest` 1.0.0.3: 11 bare `.size` unchanged. The local engine does not crash on a bare `.size` of an absent array; host behaviour is host test HT-5. | W3 link: RAD-BX-13, RAD-BX-14 | Next action (owner): Fix F9: assign the size, then test the number (proven locally). Run HT-5 for the severity on the Function App.
- Legacy ID: PRC-01 / D6 | Source: Pricing v2, Lineage | Defect (as raised): Claims gate mixes `and`/`or` without parentheses (precedence) | Severity then: Medium (latent) | Layer: 1 | Status now: RESOLVED, RESIDUAL | Evidence in the current release: `CompleteComputersRenewalRequest` 1.0.0.4 lines 690–734: rewritten as nested `if`s with sizes assigned first, as the May report recommended; the precedence bug is gone (no mixed `and`/`or` left in any BX Radar file). Residual: there is no `else`, so a period ID other than exactly `"current"` or `"previous"` still drops all claims (case BXR-11, proven locally). The May fix had the same gap. | W3 link: RAD-BX-16 | Next action (owner): Owner decision (F13): treat an unexpected period ID as current, or have the host always set it.
- Legacy ID: PRC-06 | Source: Pricing v2 | Defect (as raised): Response `OUT_Radar_RnlTargetAdjRatio` is a string in one branch and a number in the other | Severity then: Medium | Layer: 1 | Status now: RESOLVED, RESIDUAL | Evidence in the current release: `CompleteComputersRenewalResponse` 1.0.0.3 line 18: both branches now write a number. The template also now reads `RadarMetrics[0]` (1.0.0.0 read `RadarMetrics` without an index). Residual: no `default`, so a null value from Radar gives invalid output. The LB response writes the same field as a string (cross-product drift). | W3 link: RAD-BX-18, RAD-X-10 | Next action (owner): F3 default; align the type across products after Pricing answers CQ-3.
- Legacy ID: PRC-05 | Source: Pricing v2 | Defect (as raised): Two E-Risks questions dropped from the renewal request "without replacement" | Severity then: Medium | Layer: 5 | Status now: UNCHANGED, VALIDATE | Evidence in the current release: The May report is partly inaccurate here. `CompleteComputersRenewalRequest` 1.0.0.4 still sends both E-Risks sums insured, as insurable entities on the E-Risks cover (lines 328, 333), and the legacy 1.0.0.0 did the same (lines 329, 334). What is missing is the duplicate question form, which `CompleteComputersRequest` 1.0.0.3 still sends (lines 167–172) as well as the insurable entities (lines 335, 340). W3 found the BI questions missing in the same way. | W3 link: RAD-BX-22 | Next action (owner): Pricing: does Radar need the question form as well as the insurable entities? (decision owed since May)
- Legacy ID: PRE_7200 | Source: Pricing v2 | Defect (as raised): Day-one uplift sent in different formats for current and previous period (upstream mutation) | Severity then: High | Layer: 2 | Status now: CHANGED, RE-CHECK | Evidence in the current release: Both BX request templates now read `IN_Radar_DayOneUplift` for every period (`CompleteComputersRequest` 1.0.0.3 lines 183, 506; header: "Implemented mapping for IN_Radar_DayOneUpliftLabel as per the mapping sheet"; `CompleteComputersRenewalRequest` 1.0.0.4 lines 176, 505). The 1.0.0.0 templates read `DayOneUplift`. Payloads hold `DayOneUplift` `"15%"`, `IN_Radar_DayOneUplift` 15.0 and `DayOneUpliftPercentage` 0.15. Every BX render checked (NB, MTA, renewal quote, renewal bind pair) sends `"15"` for both periods, so the template can no longer send different formats per period. Not verified: whether the upstream mutation still exists on the Function App, and whether `"15"` is the form Pricing wants. | W3 link: — | Next action (owner): Pricing: confirm the representation (May question 2). Integration: capture one two-period request on the Function App.
- Legacy ID: PRC-04 | Source: Pricing v2 | Defect (as raised): Customer postcode truncated to the area (e.g. "SW") on the current period (upstream mutation) | Severity then: High | Layer: 2 | Status now: NOT VERIFIABLE (HOST) | Evidence in the current release: The template is unchanged: both BX request templates send `CustomerAddressPostcode` for every period. All current renders send the full postcode on both periods (ME14 1JP, SE1 8QH). The May finding was a Logic Apps step; the host moved to Function Apps on 2026-11-01, so whether the step was carried over is unknown. | W3 link: — | Next action (owner): Integration: capture a two-period request on the Function App (UAT T-18 / T-19) and compare the current-period postcode with the payload.
- Legacy ID: INT-NEW-1 | Source: Pricing v2 | Defect (as raised): Per-premise premium, commission and work areas missing on the current period for resubmission, NB with 2+ premises and no-change MTA | Severity then: High | Layer: 2 | Status now: NOT VERIFIABLE (HOST) | Evidence in the current release: The template still emits these fields only when the stored value is present. On the current samples the per-premise values are stored and are sent. The defect is in how the host builds the premises before rendering; no resubmission or no-change MTA sample is available. | W3 link: — | Next action (owner): Integration: capture a request for a resubmitted quote and a no-change MTA on the Function App.
- Legacy ID: INT-NEW-2 | Source: Pricing v2 | Defect (as raised): Previous-period lookup by `RootQuoteRef` returns the original NB, not the preceding policy state | Severity then: Medium | Layer: 2 | Status now: NOT VERIFIABLE (HOST) | Evidence in the current release: Payload observation only. MTA GH9YLS has `RootQuoteRef` = VDS9FP, which is both the original NB and the preceding state, so it does not separate the two. Renewal bind ZYFB53 has `RootQuoteRef` = XD3EAL (the previous term), and XD3EAL has UWD3LTA. Inference, not proof: on renewal, `RootQuoteRef` appears to point at the previous term rather than the first NB. | W3 link: — | Next action (owner): Integration: confirm how the Function App selects the previous period. Pricing: confirm which predecessor it wants (May question 3).
- Legacy ID: LATENT-1 | Source: Pricing v2 | Defect (as raised): Hidden, undocumented base64-decode step that every work-area block depends on | Severity then: Medium | Layer: 3 | Status now: STILL PRESENT | Evidence in the current release: Current payloads still store the work areas and peril data as base64 text. Without the decode the NB request sends around 200 empty work-area objects per cover (proven locally). The step now belongs to the Function App, and it is still not documented. | W3 link: RAD-BX-02, RAD-LB-03 | Next action (owner): Integration: runbook entry and host test HT-W3-2 (F17).
- Legacy ID: AUDIT-1 | Source: Pricing v2 | Defect (as raised): Recommendation: check every gate attribute against a real payload | Severity then: Medium | Layer: 3 | Status now: ACTIONED | Evidence in the current release: Done in the W3 audit across all BX and LB Radar templates. It found six more gates or reads on attributes that no payload carries, including the High amended-excess defect. | W3 link: RAD-BX-03, -05, -06, -09, -15, RAD-LB-06 | Next action (owner): None; the findings carry their own actions.
- Legacy ID: PERF-02 / D2 | Source: Pricing v2, Lineage | Defect (as raised): No `{% break %}` anywhere (unbounded loops) | Severity then: Low | Layer: 4 | Status now: STILL PRESENT | Evidence in the current release: 0 `break` in all four current BX Radar files (16 loops in the renewal request, 14 in the NB/MTA request). | W3 link: Performance round | Next action (owner): Deferred to the performance round (decision D16).
- Legacy ID: PERF-03 | Source: Pricing v2, Lineage | Defect (as raised): Non-UTF-8 character in the header comment | Severity then: Low | Layer: 4 | Status now: RESOLVED | Evidence in the current release: Legacy 1.0.0.0 request and response contain byte 0x96 in the header. All four current BX Radar files are valid UTF-8. (The renewal request now starts with a UTF-8 byte-order mark; .NET normally strips it when reading the file. Hygiene only.) | W3 link: — | Next action (owner): None.
- Legacy ID: D3 | Source: Lineage | Defect (as raised): Peril data iterated as a string; `item.key` and `item.Key` used inconsistently | Severity then: — (latent) | Layer: 1 | Status now: STILL PRESENT | Evidence in the current release: `CompleteComputersRequest` 1.0.0.3 line 486 and `CompleteComputersRenewalRequest` 1.0.0.4 line 485 still test `item.key`. DotLiquid exposes `Key`, not `key`, so the postcode file key is sent as an extra enrichment row on every premise (proven locally on decoded data). Iterating the string depends on the host decode (LATENT-1). | W3 link: RAD-BX-08 | Next action (owner): Fix F7 (`item.Key`); HT-W3-3.
- Legacy ID: D4 | Source: Lineage | Defect (as raised): No defaults on numbers written unquoted (e.g. `ClaimAmount`) | Severity then: — | Layer: 1 | Status now: PARTLY RESOLVED | Evidence in the current release: `CompleteComputersRenewalRequest` 1.0.0.4: `default` uses 5 → 7. The claims-history `ClaimAmount` has one, but 27 unquoted numeric sites still have none, including the declared-claims `ClaimAmount` (lines 712, 726). `CompleteComputersRequest` 1.0.0.3: 0 defaults on 25 numeric sites. A missing value still gives invalid JSON (proven locally). | W3 link: RAD-BX-07 | Next action (owner): Fix F3 (default every unquoted number).
- Legacy ID: D5 | Source: Lineage | Defect (as raised): Commas managed by hand in every array | Severity then: — (design) | Layer: 1 | Status now: STILL PRESENT | Evidence in the current release: Still the pattern in every BX Radar file. The concrete failures it caused are tracked separately: missing separators (PRC-07 / RAD-BX-17), and the trailing-comma marker that fails at syntax level 20 or with zero items (RAD-BX-01, RAD-BX-19). | W3 link: RAD-BX-01, -17, -19 | Next action (owner): Fix F1 (separator variable), which works at every syntax level.
- Legacy ID: Lineage: governance | Source: Lineage | Defect (as raised): NB/MTA request had no versioned header | Severity then: — | Layer: 5 | Status now: RESOLVED | Evidence in the current release: All four current BX Radar files carry a versioned header (`CompleteComputersRequest` 1.0.0.3, 2026-06-04; `CompleteComputersRenewalRequest` 1.0.0.4, 2026-06-18; `CompleteComputersRenewalResponse` 1.0.0.3, 2026-07-31; `CompleteComputersResponse` 1.0.0.0, 2026-04-09). | W3 link: — | Next action (owner): None.
- W3 carried-in PRE_7209 | source: May v2 | topic: Renewal adjustment gate typo | outcome: Re-scoped → RAD-BX-10: unprefixed field exists on NB/MTA payloads; flags absent on renewal payloads. | status: VALIDATE
- W3 carried-in PRE_7200, PRC-04 | source: May v2 | topic: Current-period value mutation upstream (Layer 2) | outcome: Not testable without a production input/output pair. Carried unchanged. | status: carried-in
- W3 carried-in PRC-01 | source: May v2 | topic: Claims precedence / other period IDs | outcome: Confirmed → RAD-BX-16. | status: VALIDATE
- W3 carried-in PRC-02b | source: May v2 | topic: InsuredInterestID default | outcome: Partly fixed in renewal 1.0.0.4 (API loop); declared loops always "-1" → RAD-BX-12. | status: open
- W3 carried-in PRC-05 | source: May v2 | topic: ERisks questions removed | outcome: Still present → RAD-BX-22. | status: VALIDATE
- W3 carried-in PRC-06 | source: May v2 | topic: Target ratio type | outcome: Confirmed cross-product → RAD-X-10. | status: open
- W3 carried-in PRC-07 | source: May v2 / April | topic: Response work-area commas | outcome: Fixed in renewal response 1.0.0.3 and LB; still in BX response 1.0.0.0 → RAD-BX-17. | status: open
- W3 carried-in PERF-01 | source: May v2 | topic: Bare .size | outcome: NB/MTA request 11 sites (RAD-BX-14); LB 7 (RAD-LB-10); renewal replaced with an ineffective form (RAD-BX-13). | status: open
- W3 carried-in PERF-02 | source: May v2 | topic: No {% break %} | outcome: Dismissed as a defect on this engine; loop cost → Round 2. | status: LOGGED
- W3 carried-in PERF-03 | source: May v2 | topic: Non-UTF-8 character in header | outcome: Now a byte-order mark in the renewal request → RAD-BX-25. | status: open
- W3 carried-in LATENT-1 | source: May v2 | topic: Undocumented base64 decoder | outcome: Confirmed from stored payloads → RAD-BX-02, RAD-LB-03. | status: VALIDATE
- W3 carried-in INT-NEW-1 | source: May v2 | topic: Current per-premise outputs missing on MTA | outcome: Observation only: GH9YLS current premises work areas are empty while the Old_ values are populated. Layer 2; not a template finding. | status: carried-in
- W3 carried-in INT-NEW-2 | source: May v2 | topic: RootQuoteRef = root NB | outcome: GH9YLS RootQuoteRef = VDS9FP (root NB, also the preceding state here): not testable with this pair. | status: carried-in
- W3 carried-in April: continue | source: April R1 report | topic: "continue unsupported in Logic Apps" | outcome: Works on the local engine; host test HT-W3-4. | status: VALIDATE
- W3 carried-in RQ1–14, RR1–11, RO1–10 | source: 20.11 request-pair report (work system) | topic: Earlier Radar request findings | outcome: Aliases mapped where the v12 digest names them (RQ3, RQ8, RR2, RR11, RO2, RO4–RO8). The full list is on the work system: reconcile there before issue. | status: carried-in

## 9.2 AOMS BX defects raised in May 2026 (AOMS review 1.1, section 2; status key: FIXED, REMOVED, PARTIAL, OPEN, NOT REPRO, RESOLVED, N/A)

### 9.2 2.1 MTA Root Cause Analysis (schedule clause mapping)
- Item: Type mismatch `premiseIndex == index` ("1" vs 1) – clauses never map | Status: FIXED in all 6 externaldata schedules (`index_string = index | append: ""`); original claim NOT REPRO | Evidence (current version): mta L154/289; renders map clauses correctly (T1). Original comparison renders `MATCH` on DotLiquid (Section 6)
- Item: No `{% break %}` on index scan | Status: OPEN | Evidence (current version): 0 `break` in mta/mtaq/nb/nbq/renewal/rinv-wodv
- Item: Scan #2 should be direct index access | Status: OPEN | Evidence (current version): Full `docsandcomms.Premises` loop per instance (mta L162, L298)
- Item: Duplicate premise-mapping in validation block | Status: FIXED | Evidence (current version): Validation block no longer maps premises (mta L20–50)
- Item: Strategic: consume DeltaView native arrays | Status: PARTIAL | Evidence (current version): Only `renewalinvitationschedule` uses them. MTA/NB unchanged. `renewalschedule` v1.0.0.0 was *created* on the externaldata pattern ("When Endorsement data is used…")
- Item: Super-linear render time | Status: PARTIAL | Evidence (current version): Local DotLiquid sweep: about P^1.3 net of start-up, plus quadratic whitespace output (Section 6, N3)

### 9.2 2.2 Schedule Liquids Dev Validation Request v2
- #: 1.1 | Item: premiseIndex type mismatch | Status: FIXED / NOT REPRO | Evidence: As 2.1
- #: 1.2 | Item: `content.docsandcomms` scope | Status: FIXED | Evidence: 0 occurrences
- #: 1.3 | Item: Wrong loop var `c` in `for p` | Status: FIXED | Evidence: rinv L29–35, L65–73 use `p.`
- #: 1.4 | Item: Claims count vs size type mismatch | Status: REMOVED | Evidence: Comparison no longer present (`Clamis_count` 0)
- #: 1.5 | Item: mtaquote `<Postcode>` bound to City | Status: FIXED | Evidence: mtaq now `CustomerAddressPostcode` (no diff vs mta)
- #: 1.6 | Item: `<UpdatedInformation>` bound to previous period | Status: FIXED | Evidence: rinv L204–218 current-period fields
- #: 1.7 | Item: `<EffectiveFromDate>` missing `date` | Status: FIXED | Evidence: renewal L28, rinv L153
- #: 2.1 | Item: Premises clauses duplicated per premise | Status: FIXED | Evidence: rinv index-matched (L236–276); renewal uses per-instance externaldata
- #: 2.2 | Item: Hard-coded `XXXX`, `UK` | Status: FIXED | Evidence: 0 occurrences
- #: 2.3 | Item: `hh` 12-hour dates | Status: FIXED | Evidence: 0 `hh`; all `HH`
- #: 2.4 | Item: `<date>` lowercase element | Status: FIXED | Evidence: 0 occurrences
- #: 2.5 | Item: Validation list typos/duplicates | Status: REMOVED | Evidence: Field lists no longer exist; typos not found
- #: 3.1 | Item: Uncapped externaldata loops | Status: PARTIAL | Evidence: See 2.1 / N3
- #: 3.2 | Item: Filter casing (`downcase`, `size`, `minus`) | Status: NOT REPRO | Evidence: Lowercase is required under Ruby naming (B1/B17); `Minus` removed. Bare `.size` remains (N17)
- #: 3.3 | Item: Wall/roof dead branches + wrong variable | Status: FIXED | Evidence: Single guard; roof uses its own `percentage_key` (mta L485–507)
- #: 3.4 | Item: 5× premises iterations + multiplicative capture | Status: FIXED (multiplier) | Evidence: No per-premise capture output
- #: 3.5 | Item: Unbounded `errors | append` | Status: REMOVED | Evidence: Only in clause validation (which never fires, N6)
- #: 4.1 | Item: Missing `| escape` on free text | Status: PARTIAL | Evidence: Open: mta L105, nb L491, rinv clause code/title L244–391, email `<Url>` (N4, N5, N19)
- #: 4.2 | Item: Field-binding divergences across clones | Status: PARTIAL | Evidence: `ProductCode` absent in mtaq/nbq/renewal; nbq broker = `AgentGroupName`/`AgentGroupRefID`; nb `AnnualPremiumTax` = `IPT` (N16)
- #: 4.3 | Item: Filename / encoding hygiene | Status: FIXED (project copies) | Evidence: Names clean; files ASCII/UTF-8. Confirm deployed names

### 9.2 2.3 Email Liquids Code Quality Report
- IDs: E1 | Item: Envelope `documentLink.self` loop | Status: FIXED | Evidence: `break` + guard (L129–138); T9 renders `self=D2` with 2 email docs
- IDs: E2 | Item: No fallback for classification | Status: FIXED | Evidence: Error path L70–80; T9 unknown → `status: error`
- IDs: E3 | Item: `downcase` casing | Status: NOT REPRO | Evidence: B1/B17
- IDs: E4 | Item: CSV-build-then-split attachments | Status: OPEN (Low) | Evidence: L101–122
- IDs: E5 | Item: cc/bcc comma structure | Status: N/A | Evidence: Structurally valid; renders valid JSON
- IDs: E6 | Item: Subject duplicated ×9 | Status: FIXED | Evidence: Single build L224
- IDs: E7 | Item: Misplaced comment | Status: RESOLVED | Evidence: Cosmetic
- IDs: E8 | Item: No nil-guard before `downcase` | Status: FIXED | Evidence: Falls to error path
- IDs: C1, M2, MQ1, NB1, NQ2, R2, RC2, RI1, RDN2, X8 | Item: `hh` dates | Status: FIXED | Evidence: All `HH`
- IDs: C2 | Item: `== null` | Status: NOT REPRO | Evidence: B6; validation now removed
- IDs: C3, M3, NB2, RC6, RI6, RDN6, X6 | Item: Model emitted on error | Status: REMOVED | Evidence: No validation; `success` hard-coded (N7)
- IDs: C4, MQ6, X5 | Item: Validation list gaps | Status: REMOVED | Evidence: As above
- IDs: C5, X13 | Item: `<DocumentMetaData>` absent | Status: RESOLVED | Evidence: D&C confirmed not required (Q1.7)
- IDs: C6, X17 | Item: Encoding artefacts | Status: FIXED | Evidence: Files ASCII/UTF-8
- IDs: M1, NQ1, X16 | Item: Filename stray space / double hyphen | Status: FIXED (project copies) | Evidence: Confirm deployed template names
- IDs: M4, NB3, RC4, RI5, RDN5, X11 | Item: `<Url>` unescaped | Status: PARTIAL | Evidence: `default:""` added; no escape; `&` breaks XML (T5, N5)
- IDs: MQ2, NQ3 | Item: `escape | default` order | Status: FIXED (and NOT REPRO, B5) | Evidence: `default` before `escape`
- IDs: RC3, RI2, RDN3, X9 | Item: Order + ACOM IDs defaulted to `0` | Status: PARTIAL | Evidence: Order fixed; ACOM IDs still `default : 0` in all 9 bodies + schedules
- IDs: MQ3, NQ4, X1 | Item: Missing header | Status: FIXED | Evidence: Headers present
- IDs: MQ4, NQ5, X3, X4 | Item: Self-assign / root naming | Status: FIXED | Evidence: All use `docsandcomms.`
- IDs: MQ5, NQ6, R4, RI4, RDN4, RC1, X7 | Item: `<LastName>` empty / `Ltd` | Status: FIXED | Evidence: Conditional in all 9 bodies
- IDs: R1, X12 | Item: Reinstatement `PartyType Individual` | Status: PARTIAL | Evidence: Still `Individual`; inner element now `<FirstName>` = `InsuredLongName` (L15–17). Confirm against `AOMS_em_Reinstatement Confirmation` XSD / D&C rule
- IDs: R3, RC5, X10 | Item: URL field divergence | Status: RESOLVED | Evidence: All bodies now `IN_AOMS_URL_Link_1` (confirm it's the right field; absent in the BX sample)
- IDs: R5 | Item: No URL default / name guard | Status: PARTIAL | Evidence: Defaults added; no validation
- IDs: RDN1, X14 | Item: Overview bound to Wording ID | Status: FIXED | Evidence: rdn L31 `IN_AOMS_PolicyOverview_ACOM_ID`
- IDs: RI3 | Item: AgreementReference vs QuoteRef | Status: RESOLVED (confirm with BA) | Evidence: Both `AgreementReference`=PolicyNumber and `QuoteReferenceNumber`=QuoteRef emitted
- IDs: RC7, RI7 | Item: Whitespace before pipe | Status: FIXED
- IDs: RDN7 | Item: `<Response>` leading space | Status: OPEN (cosmetic) | Evidence: rdn L11
- IDs: RDN8, X18 | Item: Mixed indentation | Status: OPEN (cosmetic) | Evidence: 7 body files mix tabs/spaces
- IDs: X2 | Item: Authorship fragmentation | Status: N/A | Evidence: Process note

### 9.2 2.4 Email Dev Validation Request (questions)
- Q: Q1.1 root naming | Status: Resolved: all `docsandcomms.`
- Q: Q1.2 validation lists | Status: Superseded: validation removed (N7)
- Q: Q1.3 URL field | Status: Standardised on `IN_AOMS_URL_Link_1`
- Q: Q1.4 Status/model semantics | Status: Superseded: always `success`; the contract question is still open (N7)
- Q: Q1.5 `<LastName>` | Status: Resolved: conditional everywhere
- Q: Q1.6 PartyType | Status: Open (R1)
- Q: Q1.7 DocumentMetaData | Status: Resolved by D&C
- Q: Q1.8 headers | Status: Resolved
- Q: Q1.9 filenames | Status: Resolved in project copies
- Q: Q1.10 encoding | Status: Resolved
- Q: Q2.1 `hh` | Status: Resolved
- Q: Q2.2 filter casing | Status: Answered by evidence: lowercase required (B1/B17); confirm host naming convention
- Q: Q2.3 `== null` | Status: Answered: works (B6)
- Q: Q2.4 escape/default | Status: Resolved (order) + not reproduced (B5); ACOM `0` default still open
- Q: Q3.1 RDN overview | Status: Resolved
- Q: Q3.2 renewal-invite AgreementReference | Status: Resolved pending BA
- Q: Q3.3 `Ltd` | Status: Resolved
- Q: Q3.4 documentLink loop | Status: Resolved
- Q: Q3.5 classification fallback | Status: Resolved
- Q: Q3.6 `<Url>` escaping | Status: Open (N5)
- Q: Q6.1 XSD vs D&C contract | Status: Open with schema owners (unchanged)

### 9.2 2.5 How the summary counts were derived

- AOMS register rows listed: 77. The review counts 103 defect items across its three defect reports (some rows group several items); summary: 74 closed, 24 still in the code, 3 not reproduced, 2 not applicable.

## 9.3 W2a carried-in seed records (earlier IDs confirmed in W2a)
- DC-BX-N5 | severity then: High | defect: `<Url>` not escaped in the 8 BX email bodies | position after W2a: Confirmed (proven) on all 8; LB twin DC-LB-47. Fix in the proposed versions
- DC-BX-N7 | severity then: Medium | defect: Validation removed; Status always success with NA and 0 defaults | position after W2a: Confirmed (proven) on cancellation schedule and confirmation, confirmed claims experience, important policy update and all 8 BX email bodies; LB twins DC-LB-39, 44, 51. Needs a BA decision on validation
- DC-BX-N12 | severity then: Medium | defect: Free text not escaped in JSON | position after W2a: Confirmed and extended (proven): email subject and documentpolicy InsuredName. Fix in the proposed versions; proven at DotLiquid20 only, and tabs and lone carriage returns are not covered (see DC-LB-18)
- DC-BX-N13 | severity then: High | defect: No fallback on the FileName routing chain | position after W2a: Confirmed (proven): unlisted or missing FileName gives invalid JSON. Fix in the proposed versions (value on fallback is a BA decision)
- DC-BX-N22 | severity then: Low | defect: FileName assigned and never used (email) | position after W2a: Confirmed; removed in the proposed version
- DC-BX-E4 | severity then: Medium | defect: CSV-build-then-split attachments | position after W2a: Confirmed; folded into DC-BX-23
- DC-BX-4_1 | severity then: Medium | defect: Missing escape on free text | position after W2a: Partial: XML templates escape every value; JSON free text fixed under N12
- DC-BX-4_2 | severity then: Medium | defect: Field-binding divergences across clones | position after W2a: Confirmed: refund source, PostTown source, link attribute (DC-BX-49, 52, 55, DC-LB-46)
- DC-BX-RC3/RI2/RDN3/X9 | severity then: Medium | defect: ACOM IDs default to 0 | position after W2a: Confirmed; closed by owner (config-managed)
- DC-BX-R1_X12 | severity then: Medium | defect: Reinstatement PartyType Individual | position after W2a: Confirmed: mapped sample 11 asks for the organisation format, which the LB twin uses. Not live; not in the proposed version pending a decision
- DC-BX-R5 | severity then: Low | defect: No URL default or name guard (reinstatement) | position after W2a: Appears resolved in 1.2.0.0 (both defaults present); owner to confirm closure
- DC-BX-RDN7 | severity then: Low | defect: Leading blank lines before the root | position after W2a: Confirmed; below the owner threshold
- DC-BX-RDN8/X18 | severity then: Low | defect: Mixed indentation | position after W2a: Confirmed; below the owner threshold

# 10. NOT IN THIS FILE: PENDING WORK-SYSTEM REPORTS (counts AS STATED; not reconciled)
- R11 | D&O ABS policy and booking audit v1.3 (20.11.2026) | 28 items | 3 Blocking, 8 High, 10 Medium, 7 Low | Findings to add, under new IDs ABSP-LB-01..15 and ABSB-LB-01..13 (see id-crosswalk_v1.csv). Check overlap with ABS pass 2. | source: Report_inventory_v1 (file on work system)
- R13 | CC Radar request-pair audit v1.1 (20.11.2026) | 25 items | 1 Blocking, 7 High, 13 Medium, 4 Low | 6 already carried into W3 under RAD- IDs (latest rating applies). Reconcile the other 19 on the work system. | source: Report_inventory_v1; W3.json aliases
- R12 | D&O MTA policy schedule 1.0.0.5 audit v1.2 (20.11.2026) | 17 items | 4 High, 7 Medium, 6 Low | Audits D&O MTA policy schedule 1.0.0.5. The delivery repository holds 1.0.0.1 (audited in W2b), so R12 stays outside the total. DMS2 is already counted as DC-LB-56. | source: Report_inventory_v1 (file on work system)
- R15 | Radar request-family cross-product drift (20.11.2026) | 9 items | Drift items, not defects | Add to the cross-product differences section (X10-X18), not to the defect count. | source: Report_inventory_v1 (file on work system)

## 10.1 ID crosswalk for pending R11 findings (id-crosswalk_v1.csv)
- canonical_id: ABSP-LB-01 | source_id: P1 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-02 | source_id: P2 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-03 | source_id: P3 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-04 | source_id: P4 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-05 | source_id: P5 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-06 | source_id: P6 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-07 | source_id: P7 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-08 | source_id: P8 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-09 | source_id: P9 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-10 | source_id: P10 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-11 | source_id: P11 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-12 | source_id: P12 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-13 | source_id: P13 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-14 | source_id: P14 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSP-LB-15 | source_id: P15 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS policy 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-P (ABS.md) or ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-01 | source_id: B1 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-02 | source_id: B2 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-03 | source_id: B3 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-04 | source_id: B4 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-05 | source_id: B5 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-06 | source_id: B6 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-07 | source_id: B7 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-08 | source_id: B8 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-09 | source_id: B9 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-10 | source_id: B10 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-11 | source_id: B11 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-12 | source_id: B12 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: ABSB-LB-13 | source_id: B13 | source_report: DO-ABS_1_0_0_3_code-audit v1.3_201126 (R11, work system) | relation: renamed: ID clash | product: LB | template_or_area: ABS booking 1.0.0.3 | note: TO CONFIRM on work system: is this the same finding as an ABS-B (pass 2) item? Fill same_as if so
- canonical_id: DC-BX-70 | source_id: N4 | source_report: W2b_findings_v1_1_251126.json | relation: same finding, re-raised (counted once under the later ID) | product: BX | template_or_area: MTA policy schedule; NB policy schedule | same_as: DC-BX-70
- canonical_id: DC-BX-71 | source_id: N8 | source_report: W2b_findings_v1_1_251126.json | relation: same finding, re-raised (counted once under the later ID) | product: BX | template_or_area: MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule; Renewal invitation; Renewal schedule | same_as: DC-BX-71
- canonical_id: DC-BX-72 | source_id: N6 | source_report: W2b_findings_v1_1_251126.json | relation: same finding, re-raised (counted once under the later ID) | product: BX | template_or_area: MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule | same_as: DC-BX-72
- canonical_id: DC-BX-73 | source_id: N2 | source_report: W2b_findings_v1_1_251126.json | relation: same finding, re-raised (counted once under the later ID) | product: BX | template_or_area: MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule; Renewal invitation; Renewal schedule | same_as: DC-BX-73
- canonical_id: DC-BX-73 | source_id: N1 | source_report: W2b_findings_v1_1_251126.json | relation: same finding, re-raised (counted once under the later ID) | product: BX | template_or_area: MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule; Renewal invitation; Renewal schedule | same_as: DC-BX-73
- canonical_id: DC-BX-74 | source_id: N17 | source_report: W2b_findings_v1_1_251126.json | relation: same finding, re-raised (counted once under the later ID) | product: BX | template_or_area: MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule; Renewal invitation; Renewal schedule | same_as: DC-BX-74
- canonical_id: DC-BX-75 | source_id: CF-2 | source_report: W2b_findings_v1_1_251126.json | relation: earlier ID for the same finding | product: BX | template_or_area: MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule; Renewal invitation; Renewal schedule | same_as: DC-BX-75
- canonical_id: DC-BX-79 | source_id: N10 | source_report: W2b_findings_v1_1_251126.json | relation: same finding, re-raised (counted once under the later ID) | product: BX | template_or_area: MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule; Renewal invitation; Renewal schedule | same_as: DC-BX-79
- canonical_id: DC-LB-54 | source_id: Q46 | source_report: W2b_findings_v1_1_251126.json | relation: earlier ID for the same finding | product: LB | template_or_area: MTA policy schedule; NB policy schedule | same_as: DC-LB-54
- canonical_id: DC-LB-54 | source_id: C2 | source_report: W2b_findings_v1_1_251126.json | relation: earlier ID for the same finding | product: LB | template_or_area: MTA policy schedule; NB policy schedule | same_as: DC-LB-54
- canonical_id: DC-LB-56 | source_id: DMS2 | source_report: W2b_findings_v1_1_251126.json | relation: earlier ID for the same finding | product: LB | template_or_area: MTA policy schedule; MTA quote schedule; NB policy schedule; NB quote schedule | same_as: DC-LB-56
- canonical_id: RAD-BX-01 | source_id: RR11 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request; response | same_as: RAD-BX-01
- canonical_id: RAD-BX-01 | source_id: RO2 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request; response | same_as: RAD-BX-01
- canonical_id: RAD-BX-02 | source_id: LATENT-1 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-02
- canonical_id: RAD-BX-04 | source_id: RQ3 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-04
- canonical_id: RAD-BX-04 | source_id: RO5 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-04
- canonical_id: RAD-BX-07 | source_id: RO6 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-07
- canonical_id: RAD-BX-08 | source_id: RQ8 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-08
- canonical_id: RAD-BX-08 | source_id: RO7 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-08
- canonical_id: RAD-BX-10 | source_id: PRE_7209 (re-scoped) | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-10
- canonical_id: RAD-BX-12 | source_id: PRC-02b | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-12
- canonical_id: RAD-BX-13 | source_id: RR2 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-13
- canonical_id: RAD-BX-13 | source_id: RO4 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-13
- canonical_id: RAD-BX-14 | source_id: PERF-01 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-14
- canonical_id: RAD-BX-16 | source_id: PRC-01 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-16
- canonical_id: RAD-BX-16 | source_id: RO8 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-16
- canonical_id: RAD-BX-17 | source_id: PRC-07 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar response | same_as: RAD-BX-17
- canonical_id: RAD-BX-21 | source_id: May v2 "unified handler" | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request; response | same_as: RAD-BX-21
- canonical_id: RAD-BX-22 | source_id: PRC-05 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-22
- canonical_id: RAD-BX-24 | source_id: cf. DC-BX-78 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-24
- canonical_id: RAD-BX-25 | source_id: PERF-03 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-25
- canonical_id: RAD-BX-25 | source_id: RN-008 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-25
- canonical_id: RAD-BX-25 | source_id: RN-011 | source_report: W3.json | relation: earlier ID for the same finding | product: BX | template_or_area: Radar request | same_as: RAD-BX-25
- canonical_id: RAD-LB-03 | source_id: LATENT-1 | source_report: W3.json | relation: earlier ID for the same finding | product: LB | template_or_area: Radar request | same_as: RAD-LB-03
- canonical_id: DC-LB-56 | source_id: DMS2 | source_report: DO-MTA-policy-schedule_1_0_0_5 v1.2_201126 (R12, work system) | relation: same finding (recorded in W2b) | product: LB | template_or_area: MTA policy schedule | same_as: DC-LB-56 | note: R12 audits template 1.0.0.5; W2b audits 1.0.0.1. Confirm which is live
- canonical_id: DC-BX-23 | source_id: E4 | source_report: DC-W2a_code-audit_v1_1_241126 | relation: folded into (carried-in May item, not counted) | product: BX | template_or_area: Email event | same_as: DC-BX-23

# 11. OPEN POINTS AND BASIS
- Compliance gap (critical, CoE team): The DotLiquid syntax level of the host is not confirmed, for the Function App host now or the Logic Apps host before 01.11.2026. On a level 20 host the reinstatement policy ID and booking reference break the ABS transaction sequence, and ABS cannot process out-of-sequence transactions. Confirming the level is a critical action for the CoE team. Related: ABS-B12, ABS-P9; BQ-1, PQ-1; also BQ-2 (has a reinstatement booking been sent on 1.0.0.3?), BQ-7 and PQ-6 (does ABS reject or hold out-of-sequence transactions?).
- Host configuration unconfirmed (D18): DotLiquid version and syntax level, filter naming convention, culture, time zone, input binding. Findings tagged host_scope Verify depend on it.
- PAY-BX-01: proven locally on synthetic input only (no real Paycol sample); host test HT-W4-1 settles it. Fault occurs only for an unpaid instalment WITH a last payment date.
- W2b (policy schedules, 37 findings) has not had the independent check. R11 and R13 report 4 Blocking ratings not yet reconciled.
- Decision SCOPE-A: Issue now. R11, R12, R13 and R15 (work-system reports) and the W2b independent check are stated limits, not waited for. R11 and R13 report 4 Blocking ratings, not yet reconciled (part G1).
- Decision O-2: Confirmed: where a finding could be rated either way, a wrong value sent is rated Blocking and a missing value is rated High (RD-03).
- Decision O-5: Accepted: 141 problem-type mappings were made by reading each finding's text (mapping basis "reviewed text"); they stand without a separate spot-check.
- Decision O-9: Note (not yet decided): an interactive overview used regularly may be an end-user computing (EUC) item; register it under the EUC policy if it becomes a standing tool. The issued file is a self-contained snapshot.
- Decision D-2: Note (not yet decided): fix status is as at the report dates (templates as at 14.11.2026). No deployment since has been confirmed to the audit team; the development teams confirm deployed fixes, with host test packs.
- Rule D14 – Sample data (Jeff, 2026-11-23): all samples in this project are stub test data, with no relation to any real person. Values may be shared as-is in packs and reports, with no redaction and no data-protection pre-flight. (This overrides the guide's §6.2 step 1 for this project only.)
- Rule D18 – Host (Jeff, 2026-11-23): all `.liquid` templates now run on Function Apps. The host configuration (DotLiquid version, naming convention, culture, time zone, input binding) is managed by a third party and still unconfirmed. Recommend fixes that work under any setting (best practice) and tag configuration-dependent findings `Verify`.
- Rule D25 – Example fixes (Jeff, 2026-12-02): fixes shown in reports are examples that help explain the issue. They may be adopted, but are not the prescribed solution; a better one is used if found, as long as the issue is resolved. "Fix recommended" is reserved for a fix needed as soon as possible: High or above, and not closed or waiting on an answer (confirmed by Jeff, 2026-12-02).
- Rule D26 – Versions (Jeff, 2026-12-02): primary findings use the templates in `CompleComputers/` and `CompleteDirectorsAndOfficers/` (official delivery repo copies). Where a template has several versions there, use the latest for defects and code review and the others for drift only; D1 (renewal schedule `[notinuse]`) still stands (confirmed by Jeff, 2026-12-02). Assume no later version is deployed; the dev team validates. Always name the file referenced.
- Rule D27 – Blocking (Jeff, 2026-12-02): shown as "Blocking – urgent confirmation on host system required".
- Rule D29 – Issue with stated limits (Jeff, 2026-12-07): reports and the overview are issued without waiting for inputs held elsewhere (R11, R12, R13, R15, W2b independent-check files). Each missing input is stated as a limit in the report's Status and limits section. When it arrives, it is applied in a new version. Extends the 03.12 rule that owner questions and host tests are recommended actions.
- Rule D30 – Host-level-dependent severity (Jeff, 2026-12-07): ABS-P9 and ABS-B12 stay High, with the D27 Blocking label and a compliance-gap flag (critical action for the CoE team), while the host DotLiquid syntax level is unconfirmed. Re-rate them once the host level is known.
- Rule D31 – Tie-breaks confirmed (Jeff, 2026-12-07; overview O-2 / RD-03): where a finding could take either rating, a wrong value sent is Blocking and a missing value is High.

# END OF FILE 1 of 5 (AI-REF-LIQ-AUDIT v1.1, 07.12.2026)
