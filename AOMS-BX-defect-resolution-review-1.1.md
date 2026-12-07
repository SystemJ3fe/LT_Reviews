# BX AOMS (Docs & Comms) – Defect Resolution and Code Quality Review

| | |
|---|---|
| Date | 2026-11-19 |
| Product | BX – Complete Computers |
| Templates | `CompleComputers/Docs&Comms/` – the 16 templates covered by the defect reports, plus the `-wodv` renewal variants. 4 further AOMS templates were smoke-rendered only (Section 5) |
| Defect reports validated | `CompleteComputer_MTA_Defect_RootCauseAnalysis.md` (2026-05-18) · `CompleteComputer_Schedule_Liquids_Dev_Validation_Request_v2` (2026-05-27) · `CompleteComputer_Email_Liquids_Code_Quality_Report` (2026-05-20) · `CompleteComputer_Email_Liquids_Dev_Validation_Request` (2026-05-20) |
| Out of scope (as requested) | Radar, DeltaView, Scaling Health Check, test reports |
| Skills applied | liquid-audit (Audit A + schema drift), azure-dotliquid-principal-engineer v1 (patterns 4.1–4.10, behaviour register B1–B21) |
| Evidence engine | Local DotLiquid 2.3.260, Ruby naming, invariant culture. "Proven (local)" is **not** host-confirmed |
| Samples | `BX_GetPolicy_BX30089411` (as `docsandcomms`), `BX_GetEndorsements_YTRUST` (reshaped into the `externaldata` form the templates read), plus synthetic variants that change only the named fields |
| Independence | Same session as earlier audits; a liquid-verify pass in a fresh session is recommended before handoff |

## 1. Summary

**Most reported defects are fixed.** The templates were reworked between June and October 2026 (MTA/NB schedules v1.5.0.0, 2026-10-15; email bodies v1.2–1.7). Of the 103 defect items in the three defect reports (the fourth report is a question list, Section 2.4):
- 67 are fixed, or no longer apply because validation was removed.
- 24 are partially fixed or still open, mostly unescaped output, ACOM ID defaults and the clause-mapping performance pattern.
- 6 engine-behaviour claims **do not reproduce on DotLiquid**, including the root-cause analysis's central correctness claim: 3 as their primary status, plus 3 items that were also changed in the code.

All AOMS templates now render well-formed XML from the real BX samples, with premises clauses attached to the right premises.

**Correction to the root-cause analysis.** It found that `"1" == 1` (a `split` string against a JSON integer) is always false, so premises clauses never mapped. On DotLiquid 2.3.260 that comparison **matches**, under both naming conventions. The analysis was measured with LiquidJS through a compatibility shim. Its *performance* finding still holds. Its *correctness* finding was very likely a harness artefact. The v1.5 change (`index | append: ""`) is harmless and makes the comparison safe on any engine. **Verify on the host** before closing the original defect formally.

**New defects found in the current code** (Section 3):
- A `&` in an address or URL **breaks the XML** in 3 template families: the MTA customer PostTown, the NB premises PostTown, and `<Url>` in 8 email bodies.
- The MTA/NB/renewal schedules and the DeltaView renewal invitation schedule **disagree on how a premise index is resolved**. Proven: the same index maps to different premises.
- An unmatched premise index **silently attaches clauses to the first premise**.
- **`documentpolicy` renders invalid JSON** for any `FileName` it doesn't list.
- A `"` in the insured name **breaks the email envelope JSON**.
- The premise-index scan emits whitespace on every pass of a per-premise × per-premise loop, so it grows quadratically: **59% of a 200-premise MTA schedule (2 MB of 3.4 MB) is blank space**.
- Validation has been removed from every email body and renewal template, and the remaining schedule clause validation checks field *names*, so it can never fire. Missing data now prints as `NA` or `0` in customer documents with `Status: success`.

| Status of reported items (primary status, counted per report ID) | RCA | Schedule v2 | Email CQ | Total |
|---|---|---|---|---|
| FIXED | 2 | 13 | 39 | **54** |
| REMOVED (moot: validation removed) | – | 3 | 10 | **13** |
| PARTIAL | 2 | 3 | 13 | **18** |
| OPEN | 2 | – | 4 | **6** |
| NOT REPRO on DotLiquid | – | 1 | 2 | **3** (+3 FIXED items whose original claim also doesn't reproduce: 1.1, MQ2, NQ3) |
| RESOLVED (decision / D&C) | – | – | 7 | **7** |
| N/A | – | – | 2 | **2** |
| **Total** | 6 | 20 | 77 | **103** |
| **New defects in current code** | | | | **22** (5 High, 8 Medium, 9 Low) |

## 2. Defect resolution register

Status key: **FIXED** · **REMOVED** (fixed by removing validation; see N7) · **PARTIAL** · **OPEN** · **NOT REPRO** (engine claim not reproduced on DotLiquid 2.3.260; host Verify) · **RESOLVED** (decision / out of template scope) · **N/A**.

Report file names use `dc-E-…` (email) or the shared originals; this project's copies are `dc-completecomputer-…`. Pairing is by role.

### 2.1 MTA Root Cause Analysis (schedule clause mapping)

| Item | Status | Evidence (current version) |
|---|---|---|
| Type mismatch `premiseIndex == index` ("1" vs 1) – clauses never map | **FIXED** in all 6 externaldata schedules (`index_string = index \| append: ""`); original claim **NOT REPRO** | mta L154/289; renders map clauses correctly (T1). Original comparison renders `MATCH` on DotLiquid (Section 6) |
| No `{% break %}` on index scan | **OPEN** | 0 `break` in mta/mtaq/nb/nbq/renewal/rinv-wodv |
| Scan #2 should be direct index access | **OPEN** | Full `docsandcomms.Premises` loop per instance (mta L162, L298) |
| Duplicate premise-mapping in validation block | **FIXED** | Validation block no longer maps premises (mta L20–50) |
| Strategic: consume DeltaView native arrays | **PARTIAL** | Only `renewalinvitationschedule` uses them. MTA/NB unchanged. `renewalschedule` v1.0.0.0 was *created* on the externaldata pattern ("When Endorsement data is used…") |
| Super-linear render time | **PARTIAL** | Local DotLiquid sweep: about P^1.3 net of start-up, plus quadratic whitespace output (Section 6, N3) |

### 2.2 Schedule Liquids Dev Validation Request v2

| # | Item | Status | Evidence |
|---|---|---|---|
| 1.1 | premiseIndex type mismatch | **FIXED** / **NOT REPRO** | As 2.1 |
| 1.2 | `content.docsandcomms` scope | **FIXED** | 0 occurrences |
| 1.3 | Wrong loop var `c` in `for p` | **FIXED** | rinv L29–35, L65–73 use `p.` |
| 1.4 | Claims count vs size type mismatch | **REMOVED** | Comparison no longer present (`Clamis_count` 0) |
| 1.5 | mtaquote `<Postcode>` bound to City | **FIXED** | mtaq now `CustomerAddressPostcode` (no diff vs mta) |
| 1.6 | `<UpdatedInformation>` bound to previous period | **FIXED** | rinv L204–218 current-period fields |
| 1.7 | `<EffectiveFromDate>` missing `date` | **FIXED** | renewal L28, rinv L153 |
| 2.1 | Premises clauses duplicated per premise | **FIXED** | rinv index-matched (L236–276); renewal uses per-instance externaldata |
| 2.2 | Hard-coded `XXXX`, `UK` | **FIXED** | 0 occurrences |
| 2.3 | `hh` 12-hour dates | **FIXED** | 0 `hh`; all `HH` |
| 2.4 | `<date>` lowercase element | **FIXED** | 0 occurrences |
| 2.5 | Validation list typos/duplicates | **REMOVED** | Field lists no longer exist; typos not found |
| 3.1 | Uncapped externaldata loops | **PARTIAL** | See 2.1 / N3 |
| 3.2 | Filter casing (`downcase`, `size`, `minus`) | **NOT REPRO** | Lowercase is required under Ruby naming (B1/B17); `Minus` removed. Bare `.size` remains (N17) |
| 3.3 | Wall/roof dead branches + wrong variable | **FIXED** | Single guard; roof uses its own `percentage_key` (mta L485–507) |
| 3.4 | 5× premises iterations + multiplicative capture | **FIXED** (multiplier) | No per-premise capture output |
| 3.5 | Unbounded `errors \| append` | **REMOVED** | Only in clause validation (which never fires, N6) |
| 4.1 | Missing `\| escape` on free text | **PARTIAL** | Open: mta L105, nb L491, rinv clause code/title L244–391, email `<Url>` (N4, N5, N19) |
| 4.2 | Field-binding divergences across clones | **PARTIAL** | `ProductCode` absent in mtaq/nbq/renewal; nbq broker = `AgentGroupName`/`AgentGroupRefID`; nb `AnnualPremiumTax` = `IPT` (N16) |
| 4.3 | Filename / encoding hygiene | **FIXED** (project copies) | Names clean; files ASCII/UTF-8. Confirm deployed names |

### 2.3 Email Liquids Code Quality Report

| IDs | Item | Status | Evidence |
|---|---|---|---|
| E1 | Envelope `documentLink.self` loop | **FIXED** | `break` + guard (L129–138); T9 renders `self=D2` with 2 email docs |
| E2 | No fallback for classification | **FIXED** | Error path L70–80; T9 unknown → `status: error` |
| E3 | `downcase` casing | **NOT REPRO** | B1/B17 |
| E4 | CSV-build-then-split attachments | **OPEN** (Low) | L101–122 |
| E5 | cc/bcc comma structure | **N/A** | Structurally valid; renders valid JSON |
| E6 | Subject duplicated ×9 | **FIXED** | Single build L224 |
| E7 | Misplaced comment | **RESOLVED** | Cosmetic |
| E8 | No nil-guard before `downcase` | **FIXED** | Falls to error path |
| C1, M2, MQ1, NB1, NQ2, R2, RC2, RI1, RDN2, X8 | `hh` dates | **FIXED** | All `HH` |
| C2 | `== null` | **NOT REPRO** | B6; validation now removed |
| C3, M3, NB2, RC6, RI6, RDN6, X6 | Model emitted on error | **REMOVED** | No validation; `success` hard-coded (N7) |
| C4, MQ6, X5 | Validation list gaps | **REMOVED** | As above |
| C5, X13 | `<DocumentMetaData>` absent | **RESOLVED** | D&C confirmed not required (Q1.7) |
| C6, X17 | Encoding artefacts | **FIXED** | Files ASCII/UTF-8 |
| M1, NQ1, X16 | Filename stray space / double hyphen | **FIXED** (project copies) | Confirm deployed template names |
| M4, NB3, RC4, RI5, RDN5, X11 | `<Url>` unescaped | **PARTIAL** | `default:""` added; **no escape**; `&` breaks XML (T5, N5) |
| MQ2, NQ3 | `escape \| default` order | **FIXED** (and **NOT REPRO**, B5) | `default` before `escape` |
| RC3, RI2, RDN3, X9 | Order + ACOM IDs defaulted to `0` | **PARTIAL** | Order fixed; ACOM IDs still `default : 0` in all 9 bodies + schedules |
| MQ3, NQ4, X1 | Missing header | **FIXED** | Headers present |
| MQ4, NQ5, X3, X4 | Self-assign / root naming | **FIXED** | All use `docsandcomms.` |
| MQ5, NQ6, R4, RI4, RDN4, RC1, X7 | `<LastName>` empty / `Ltd` | **FIXED** | Conditional in all 9 bodies |
| R1, X12 | Reinstatement `PartyType Individual` | **PARTIAL** | Still `Individual`; inner element now `<FirstName>` = `InsuredLongName` (L15–17). Confirm against `AOMS_em_Reinstatement Confirmation` XSD / D&C rule |
| R3, RC5, X10 | URL field divergence | **RESOLVED** | All bodies now `IN_AOMS_URL_Link_1` (confirm it's the right field; absent in the BX sample) |
| R5 | No URL default / name guard | **PARTIAL** | Defaults added; no validation |
| RDN1, X14 | Overview bound to Wording ID | **FIXED** | rdn L31 `IN_AOMS_PolicyOverview_ACOM_ID` |
| RI3 | AgreementReference vs QuoteRef | **RESOLVED** (confirm with BA) | Both `AgreementReference`=PolicyNumber and `QuoteReferenceNumber`=QuoteRef emitted |
| RC7, RI7 | Whitespace before pipe | **FIXED** | |
| RDN7 | `<Response>` leading space | **OPEN** (cosmetic) | rdn L11 |
| RDN8, X18 | Mixed indentation | **OPEN** (cosmetic) | 7 body files mix tabs/spaces |
| X2 | Authorship fragmentation | **N/A** | Process note |

### 2.4 Email Dev Validation Request (questions)

| Q | Status |
|---|---|
| Q1.1 root naming | Resolved: all `docsandcomms.` |
| Q1.2 validation lists | Superseded: validation removed (N7) |
| Q1.3 URL field | Standardised on `IN_AOMS_URL_Link_1` |
| Q1.4 Status/model semantics | Superseded: always `success`; the contract question is still open (N7) |
| Q1.5 `<LastName>` | Resolved: conditional everywhere |
| Q1.6 PartyType | Open (R1) |
| Q1.7 DocumentMetaData | Resolved by D&C |
| Q1.8 headers | Resolved |
| Q1.9 filenames | Resolved in project copies |
| Q1.10 encoding | Resolved |
| Q2.1 `hh` | Resolved |
| Q2.2 filter casing | Answered by evidence: lowercase required (B1/B17); confirm host naming convention |
| Q2.3 `== null` | Answered: works (B6) |
| Q2.4 escape/default | Resolved (order) + not reproduced (B5); ACOM `0` default still open |
| Q3.1 RDN overview | Resolved |
| Q3.2 renewal-invite AgreementReference | Resolved pending BA |
| Q3.3 `Ltd` | Resolved |
| Q3.4 documentLink loop | Resolved |
| Q3.5 classification fallback | Resolved |
| Q3.6 `<Url>` escaping | **Open** (N5) |
| Q6.1 XSD vs D&C contract | Open with schema owners (unchanged) |

### 2.5 How the summary counts were derived
Counted by script from the tables in 2.1–2.3: each report ID counts once, with its primary (first) status; grouped rows count every ID listed. RCA 6 items, Schedule v2 20 items, Email CQ 77 IDs (E/C/M/MQ/NB/NQ/R/RC/RI/RDN/X; X15 was already closed in the source report and is not counted). The 21 questions in 2.4 are not counted, because they overlap the Email CQ items.

## 3. New defects in the current versions

Severity: High = wrong or invalid customer document or failed call · Medium = latent wrong output, or a decision needed · Low = hygiene. Runtime scope `Both` unless stated. Line numbers are BX current.

| ID | Sev | Files : lines | Defect | Evidence | Fix (next version) |
|---|---|---|---|---|---|
| **N1** | High | mta/mtaq/nb/nbq/renewal/rinv-wodv (index lookup via `Premises_IndexList`) vs rinv L227, L344 (`idx = forloop.index`, positional) | Two different premise-index models. With `Premises_IndexList = "1,3,4"` (premise 2 removed) and a clause on index 3, **mta maps it to PREMISE-B, rinv to PREMISE-C**. One of them prints clauses against the wrong address | proven (local) T2 | Confirm what `instance.index` / `CurrentPremisesIndex` means (positional or stable ID), then align all templates to one model |
| **N2** | Medium | mta L153/288, mtaq 157/297, nb 158/298, nbq 155/295, renewal 118/258, rinv-wodv 135/277 | `docsindex` defaults to `0`. An index not in `Premises_IndexList` attaches its clauses **to the first premise's address** instead of none or an error | proven (local) T3 | Default to `-1` and skip the address block (or raise an error) when not found; `break` on match |
| **N3** | Medium | same lines (untrimmed `{% assign %}` / `{% for premiseIndex %}` / `{% if %}`) | Index scan tags have no `-` trim, so every iteration emits a blank line: O(P²) whitespace. **59% of the output at 200 premises (2.0 of 3.4 MB)**; render time about P^1.3 | proven (local) Section 6 | `{%- -%}` on the scan tags (output-neutral); `break`; direct index access (RCA §7.2) |
| **N4** | High | mta L105 (customer PostTown), nb L491 (premises PostTown) | `{{ … \| default:"NA" \|  }}`: dangling pipe and **no `escape`**. A city such as "Brighton & Hove" makes the whole schedule ill-formed XML | proven (local) T5; dangling pipe tolerated locally (B19), Verify on host | `\| default:"NA" \| escape` |
| **N5** | High | `<Url>` in 8 email bodies (mta-conf L49, mtaq-conf L49, nb-conf L46, nbq-conf L45, reinst L37, renewal-conf L43, renewal-invite L43, rdn L43) | No `escape`. A URL with a query string (`?a=1&b=2`) produces ill-formed XML | proven (local) T5 | `\| default:"" \| escape` (open since X11) |
| **N6** | Low | mta/mtaq/nbq L25–30, L39–44; nb L34 | Clause validation loops over the **field names** (`" ClauseReference"`) instead of values, so it can never fire. nb also tests `multiItem.Instances.endorsementList.size` (array → nil), so its premises validation never runs | inferred (static), certain | Validate the assigned values, or remove the block |
| **N7** | Medium | All 9 email bodies, renewal, rinv, rinv-wodv (`<Status>success</Status>` hard-coded) | Validation has been removed. Missing data renders as defaults (`NA`, `0`) in **customer-facing documents** with `success` (e.g. `<PolicyNumber>NA</PolicyNumber>`) | inferred (static) | Decide the contract with D&C (Q1.4): validate the mandatory fields and return `error`, or document defaults as accepted |
| **N8** | Low | mta L365 (and clones) | `CountConvictions \| minus: 1`. Today a float (`0.0`) works. If sent as a string, `minus` writes "Liquid error" into the XML and the range loop emits 5 convictions instead of 2 | proven (local) T6 | `\| floor \| minus: 1` (skill B18) |
| **N9** | Low | All externaldata schedules (split-based HTML parsing) | If the endorsement HTML lacks the expected markers, the whole text becomes `ClauseReference` (`<p>Free text…</p>`) with `success` | proven (local) T8 | Guard: only emit when `variableValue contains '<div class="endorsement-code">'` |
| **N10** | High (until confirmed) | All externaldata schedules | Templates read `externalAPIName`, `multiItem.multiItem`, `VariableValue`, `Instances`; the GetEndorsements API returns `multiItems`, `variableValue`, `instances`. Passed unreshaped, **all premises clauses silently disappear** | proven (local) T4 | Host question: confirm the Function App performs the same reshape as the Logic App did |
| **N11** | Medium (until confirmed) | rinv L23–140, L236–396 | DeltaView arrays (`CurrentPolicyClauses` …) are read as **root-level** variables. If supplied under `docsandcomms`, all clause sections render empty | proven (local) T2b | Host question: confirm the binding on Function Apps |
| **N12** | Medium | email envelope L224–237 (`SubjectLine`, `to/cc/bcc/from`), L165–213 metadata | Free text emitted into JSON unescaped. An insured name such as `ACME "UK" Ltd` gives **invalid JSON**, and the email fails | proven (local) T9 | `\| replace: '\\', '\\' \| replace: '"', '\"'` (skill 4.3, B21) on free-text fields |
| **N13** | High | documentpolicy L66–92 (`documentType`), L151–211 | `if/elsif` chains on `FileName` with **no `else`**. An unlisted or missing FileName emits `"label": "documentType", }`, which is invalid JSON | proven (local) T1 | Add an `else` with an explicit error or default value. Also confirm `renewalinviteconfirmation` matches the FileName actually sent for the renewal-invite email |
| **N14** | Low | mta L432 (+ clones), L414/418/422 | Values padded with spaces: `<MostRecentCCJDate> 1900-01-01T00:00:00 </MostRecentCCJDate>` fails an `xs:dateTime` check; occurrence counts likewise. The `1900-01-01` sentinel also prints as a real date | proven (local) T7 | Remove the padding; suppress the sentinel date |
| **N15** | Low | clones (see Section 4) | Inconsistent defaults for the same field: `HasClaims` `"No"` vs `"NA"`; Yes/No fields defaulting to `0` (`HasAmendmends`, `Legislation`); counts defaulting to `"No"` (`NumberOfBankruptcies`, nb); `InsuredLongName` default `0` (rinv L173) | static | One default per field type |
| **N16** | Medium (confirm) | nb, nbq `<AnnualPremiumTax>` = `IPT` | MTA and renewal use `AnnualIPT`; NB uses the first-premium `IPT` for both `FirstPremiumTax` and `AnnualPremiumTax`. Mapping with defect potential | static | BA to confirm |
| **N17** | Low (Verify) | mta/mtaq/nb/nbq 6 each, renewal 5, rinv 12 | Bare `.size` (`instance.endorsementList.size`, `CurrentPolicyClauses.size`) | B9 | `\| size` |
| **N18** | Low | renewal L32 | `\| escape \| default : 0` order | B5 (works locally) | Normalise order |
| **N19** | Medium | rinv L244–253, L271–272, L361–391 | Premises clause code/title emitted **without `escape`** (policy clauses are escaped). A `&` in a clause title breaks the XML | inferred, same mechanism as T5 | Add `\| escape` |
| **N20** | Medium (question) | mta/mtaq/nb/nbq/renewal `<Terrorism>` | The Terrorism section repeats **all** policy and premises clauses with wordings, not terrorism-specific clauses | static | BA / D&C: intended? |
| **N21** | Low (Verify) | all `"now" \| date` | EventTimeStamp uses server local time (B13) | B13 | Confirm host time zone (UTC) |
| **N22** | Low | envelope L13 | `FileName` assigned, never used | static | Remove |

### Notable positives

- `hh` is gone estate-wide; filter order is normalised in the emails; `<LastName>` handling is consistent; the RDN1 swap and the `Ltd` placeholder are fixed.
- The email envelope is now structurally safe: `break`, guard, error path, single subject build.
- `renewalinvitationschedule` adopts the DeltaView native-array pattern the RCA recommended, with Current / Added / Removed clause status and `break` in the removed-clause search.
- All AOMS templates render well-formed XML from the real BX samples, with correct premises-clause attribution (T1).

## 4. Drift across the cloned schedules (code only; mappings flagged)

The four MTA/NB schedules remain near-identical (whitespace-normalised diffs, Section 6). Code-relevant drift:
- **Escaping:** the dangling-pipe/no-escape line sits on the customer PostTown in mta but on the premises PostTown in nb (N4). The other two are correct.
- **Validation guard:** nb uses `Instances.endorsementList.size` (always nil) where the others use `Instances.size` (N6).
- **Defaults:** differ per clone (N15).
- **Mapping flags (name-only, D13):** mtaq/nbq have no `ProductCode`/`ProcessingBranch`; nb has `ProcessingBranch/BranchPhoneNumber` (default `0`); nbq broker from `AgentGroupName`/`AgentGroupRefID`; nbq `RenewalDate` from `RenewalDate` with no `date` filter (others use `IN_AOMS_RenewalDate | date`).
- **Renewal schedules:** `renewalschedule` (= `-wodv`, byte-identical) and `renewalinvitationschedule-wodv` use externaldata; `renewalinvitationschedule` uses DeltaView arrays with a different premise-index model (N1).

## 5. Other AOMS templates (not in the defect reports) – smoke render only

| Template | Result with BX_GetPolicy |
|---|---|
| cancellation-schedule, confirmedclaimsexperience, importantpolicyupdate | Well-formed XML, no Liquid errors |
| documentpolicy (JSON) | **Invalid JSON** when `FileName` is absent or unlisted (N13) |

A full quality pass on these four is recommended next.

## 6. Performance and the original comparison (local DotLiquid)

**Original RCA comparison on DotLiquid:** `split` gives `"2"`, the JSON integer is `2`, and `{% if p == index %}` renders `MATCH@1` under Ruby naming and under C# naming. The functional defect is not reproduced.

**Current MTA schedule sweep** (8 endorsements per premise; wall time includes about 0.5 s of process start-up, template parse and payload load):

| Premises | Render | Output | Of which whitespace |
|---|---|---|---|
| 10 | 617 ms | 100 KB | – |
| 25 | 697 ms | 250 KB | – |
| 50 | 980 ms | 543 KB | – |
| 100 | 1,649 ms | 1,291 KB | – |
| 200 | 3,230 ms | 3,432 KB | 2,031 KB (59%) |

Net of start-up, time grows about ×2.4 per doubling (≈P^1.3), and output grows faster than the data (×2.66 for ×2 premises) because of the whitespace in N3. The RCA's LiquidJS figure (4.5 s at 200) isn't comparable in absolute terms (different engine), but the direction is the same. Fixing N3 (trim tags) is output-neutral and should remove most of the bloat. `break` plus direct indexing removes the quadratic scan.

## 7. Recommendations (fix forward)

- **Tier 1 (before next deployment):**
  - N4 and N5: add `escape` (one-line fixes; any `&` currently breaks the document).
  - N13: add an `else` to `documentpolicy`.
  - N12: JSON-escape the envelope free text.
  - Answer N10/N11, which need confirming now the host is Function Apps.
- **Tier 2:**
  - N1: decide the premise-index model.
  - N2 + N3: change the default index, add `break`, trim the scan tags.
  - N7: agree the validation contract with D&C.
  - N19, N16, N20.
- **Tier 3:** N6, N8, N9, N14, N15, N17, N18, N21, N22, RDN7, X18; standardise ACOM ID defaults (`""` rather than `0`).
- **Strategic (from the RCA, still valid):** move MTA/NB onto the DeltaView native arrays. Note the estate went the other way for `renewalschedule` (created on externaldata). Agree one pattern for all schedules.
- **Report hygiene:** close the RCA's correctness defect as "not reproduced on DotLiquid; superseded by the v1.5 type-safe comparison", once one host render confirms it.

## 8. Confirmations to investigate

1. **Function App input shape for Docs & Comms:** are `docsandcomms` and `externaldata` bound at root, and is `externaldata` reshaped to `multiItem.multiItem` / `VariableValue` / `Instances` as under Logic Apps? (N10)
2. **Where do the DeltaView arrays arrive** (root or under `docsandcomms`) for `renewalinvitationschedule`? (N11)
3. **Meaning of the premise index:** is `instance.index` / `CurrentPremisesIndex` positional or a stable ID? Can `Premises_IndexList` contain gaps after a premise is removed at MTA? (N1)
4. **Which renewal path is live:** when does D&C send `renewalschedule` vs `-wodv`, and `renewalinvitationschedule` vs `-wodv`? `documentpolicy` routes all four.
5. **FileName values actually sent** for each email/document (does `renewalinviteconfirmation` match?). (N13)
6. **Validation contract with D&C/SmartComms:** is `Status` used? Are defaults (`NA`/`0`) acceptable in customer documents? (N7)
7. **`IN_AOMS_URL_Link_1` content:** do URLs carry query strings with `&`? Is it the right field for every email type (absent in the BX sample)? (N5)
8. **Reinstatement PartyType:** Individual or Organisation? (R1)
9. **BA:** NB `AnnualPremiumTax` source (N16); Terrorism section content (N20); ACOM ID default.
10. **One host render** of the original `"1" == 1` comparison to formally close the RCA's correctness claim.
11. **Deployed template names** match the project copies (M1/NQ1 stray space and double hyphen).

## 9. Addendum – premises clauses missing: status of the index-match recommendation (2026-11-19)

**Recommended:** `{%- if clause.CurrentPremisesIndex == premise.PremisesIndex -%}` (Schedule v2 §2.1, RCA §7.1).

**What was implemented:** only in `renewalinvitationschedule` (DeltaView path), and **not as recommended**. The premise objects have **no `PremisesIndex` field** (checked in `BX_GetPolicy_BX30089411`; neither DeltaView's `Premises` output nor the Instanda payload carries one). The developers substituted the premise's *position*: `idx = forloop.index` (L227, L344). They also skip any premise whose `PremisesAddressAddressLine1_def` is blank (L226, L343). The externaldata schedules (MTA/NB/renewal/rinv-wodv) kept their `Premises_IndexList` lookup (RCA tactical fix, partly applied: no `break`, default index 0).

**Why clauses go missing.** Instanda premise indexes are not positions once a premise has been removed. The payload carries `Premises_IndexList`, `Min_Premises_Index` and `Max_Premises_Index`, and the externaldata templates translate via `Premises_IndexList`. Rendered on local DotLiquid with 3 premises A/B/C:

| Scenario | Expected | rinv CURRENT | mta CURRENT | Both FIXED |
|---|---|---|---|---|
| S1 indexes 1,2,3 | A:C1 B:C2 C:C3 | correct | correct | correct |
| S2 indexes 1,3,4 (premise 2 removed) | A:C1 B:C3 C:C4 | **C3 on C; C4 missing; B shows none** | correct | correct |
| S3 as S2, B has blank address line | A:C1 B:C3 C:C4 | **same as S2** | correct | correct |
| S4 clause on index 9 (in no premise) | C1 on A; C9 visible | **C9 lost** | **C9 printed under A** | C9 emitted without an address (flagged, not lost) |

**Proposed fix** (drafts in `_reference/proposed/…_PREMISEFIX-PROPOSED.liquid`; the headers still show the source version):
- **DeltaView path (rinv):**
  - Resolve each premise's Instanda index from its position: `idx = premisesIndexList[forloop.index0] | strip`, with `split` hoisted once. This is O(1) per premise, with no scan.
  - Fall back to the position only if the list is absent.
  - Stop skipping premises with a blank address line.
  - Escape clause code and title.
  - Emit clauses whose index matches no premise as `Unmatched`. (The draft does this in the `<Clause>` section only; replicate it in `<Terrorism>`.)
- **externaldata path (mta and its clones):**
  - Index scan with `break` and trimmed tags; direct access `docsandcomms.Premises[docsindex]`.
  - Default `-1` instead of `0`, so an unmatched instance prints its clauses without an address instead of under the first premise.
  - Customer `PostTown` escaped.
  - Regression: real-sample output identical (ignoring whitespace and timestamp).

**Assumption both paths rely on** (the live MTA path already depends on it): the *n*th entry of `Premises_IndexList` belongs to the *n*th entry of `docsandcomms.Premises`. Confirm with a real multi-premise policy where a premise was removed at MTA, plus its GetEndorsements response (the RCA's `GetEndorsements_API_MultiplePremClauses.json` is not in this project).

**Better long-term option:** have Instanda (or the host) put the multi-item index on each premise (e.g. `PremisesIndex`). Then your original filter `clause.CurrentPremisesIndex == premise.PremisesIndex` becomes valid in every template, and no template depends on list order. Until then, the `Premises_IndexList` lookup above is the safe equivalent.

## 10. Method and caveats

- Report items were checked by script (pattern counts and line locations across all BX Docs & Comms templates), by reading the current code, and by local renders. Harnesses `dc_sim.py` and the perf sweep are in the session scratchpad. Inputs are under `dc/in`, outputs under `dc/out`.
- Real samples: `BX_GetPolicy_BX30089411`, `BX_GetEndorsements_YTRUST` (1 premise, 3 premises clauses, 0 policy-level clauses). Synthetic cases change only the named fields. The reshape of GetEndorsements into the `externaldata` form follows RCA §4.1 and is itself an assumption (N10).
- The reports reviewed the shared originals (`profiler/AOMS-Extracted_liquids/…`, `dc-E-…`); this review covers the project copies, mapped by role. Line numbers in the reports refer to older versions.
- XSD validation was not run (no validator available). Well-formedness only. The email XSD vs D&C contract issue (Q6.1) is unchanged.
- **Engine caveat:** local DotLiquid 2.3.260 is not the production Function App. Every "proven (local)" result and every "NOT REPRO" stays `Verify` until confirmed on the host.
