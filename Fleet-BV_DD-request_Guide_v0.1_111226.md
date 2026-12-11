# Fleet (BV) data dictionary / mapping file: how to prepare it

**Version:** v0.1_111226 (11.12.2026) · **For:** Jeff, preparing the Fleet attribute list from the Instanda data dictionary
**Pre-filled template:** `Fleet-BV_DD-request_ABS_v0.1_111226.csv` (this folder): 291 rows, one per attribute the two Fleet ABS templates read.

---

## 1. What the file is for

The Fleet ABS review so far is code-only, so every point about an attribute's name, type or value is marked VALIDATE. With the file, I can check, for each attribute the templates read:

1. **It exists** in Instanda under exactly that name (a misspelt name is read as empty, with no error).
2. **Its type matches how the template uses it.** For example, a value sent without quotes must always be a number; a Yes/No gate must hold `Yes`/`No`; a count used in arithmetic must be numeric.
3. **When it is populated.** For example: always, only when a vehicle class is selected, or only on an MTA or reinstatement. This decides whether the template's mandatory checks are right (finding ABSP-BV-02).
4. **What it holds when it does not apply:** empty, zero, or absent. This decides whether a policy fails validation or sends zero lines.

It also lets me rebuild the synthetic test payload with realistic values, and later run the CC/LB comparison on real names.

## 2. The quickest option, if possible: real Fleet payloads

One or two **real Fleet GetPolicy JSON payloads** answer most of the above directly, the same way `BX_GetPolicy_BX30089411.json` did for CC. UAT or stub data is fine (D14: no redaction needed). Most useful, in this order:

| # | Payload | Why |
|---|---|---|
| 1 | New business, **SaleComplete**, with **several vehicle classes selected and several not** | Shows values for selected and unselected classes (ABSP-BV-02, X1, X3) |
| 2 | **MTA** on the same policy | MTA effective date, count, PolicyId middle part |
| 3 | **Cancellation** then **reinstatement** | Reinstatement count and PolicyId (ABSP-BV-01) |

If you can get even payload 1, send it as well as (or instead of) the full DD. Name files as for CC/LB: `BV_<type>_<ref>.json`, in `Sample_Files/`.

## 3. The DD file: format

- **One row per attribute.** Use the pre-filled CSV as the starting point; keep its column order and headers.
- **CSV, UTF-8, comma-separated**, first row = headers. If CSV export is awkward, an `.xlsx` with **one sheet** in the same column layout is fine. Do not merge cells or add colour-only meaning.
- **Exact attribute names, case included** (`IN_BC_HasPrivateCarsSectionYesNo`, not `in_bc_hasprivatecars…`). DotLiquid reads names exactly.
- **One value per cell.** If several apply, separate with a semicolon (`MTA; Cancellation`).
- **Leave a cell empty if unknown.** Don't guess: an empty cell stays a VALIDATE item, and a guess becomes a false fact.

## 4. Columns

Columns A–E are **already filled** from the templates; please don't change them (add a note in column O if one looks wrong). Fill F–O from the Instanda DD.

| Col | Header | Filled by | What to enter |
|---|---|---|---|
| A | `attribute` | me | Attribute name exactly as the template reads it |
| B | `used_in` | me | `contract`, `booking` or both |
| C | `vehicle_class` | me | One of the 11 classes, or `(policy level)` |
| D | `template_role` | me | How the template uses it (see §5) |
| E | `template_lines` | me | Line numbers in the Fleet template |
| F | `exists_in_instanda` | you | `Y` / `N` / `Renamed` |
| G | `instanda_name_if_different` | you | Only if F = `Renamed`: the real name |
| H | `data_type` | you | One of the values in §6.1 |
| I | `example_value` | you | A real example as Instanda holds it, e.g. `604.5`, `"0"`, `.1.0.001`, `Yes`, `2026-02-14T00:00:00.000` |
| J | `format` | you | For dates and numbers: e.g. `yyyy-MM-dd`, `yyyy-MM-ddTHH:mm:ss.fff`, `2 dp`, `fraction (0.12)` or `percent (12.0)` |
| K | `populated_when` | you | One or more values from §6.2 |
| L | `value_when_not_applicable` | you | One value from §6.3 |
| M | `source` | you | One value from §6.4 |
| N | `cc_or_lb_equivalent` | you, optional | The CC (BX) or D&O (LB) attribute that does the same job, if known |
| O | `notes` | you | Anything else: formula, lookup table, known quirks |

## 5. What the pre-filled roles mean (column D)

| Role | What the template does | What I will check |
|---|---|---|
| `validated (mandatory)` | Rejects the call if missing or empty | Is it always populated? If not, the call fails |
| `validated (if class selected)` | Rejects the call if missing/empty **and** the class flag is Yes | Is it populated whenever the class is selected? |
| `class gate (Yes/No)` | Decides whether a class's cover or booking lines are sent | Exact values (`Yes`/`No`, any case); never empty? |
| `sent as number (unquoted)` | Written into JSON without quotes | Always numeric, never text like `"1,234"` or a space |
| `sent as text` | Written into JSON in quotes, not escaped | Can it hold quotes, backslashes or line breaks? |
| `date (reformatted)` | Passed through the `date` filter | Stored format and time zone (`Z`, `+00:00` or none) |
| `builds policy reference` | Used to build `policyId` / `policyRef` | Exact format (`.term.count.suffix`) and type |
| `logic switch` | Chooses the transaction branch | Exact values and type (e.g. boolean `true` vs text `"true"`) |

## 6. Allowed values

### 6.1 `data_type` (column H)
`Text` · `Integer` · `Decimal` · `Boolean` · `YesNo` · `Date` · `DateTime` · `List` (multi-item / array) · `Base64` · `Unknown`

If Instanda stores a number as text (as it does for `MTACancellationReinstatement_COUNT` on CC/LB, `"0"`), enter `Text` and put `numeric text` in column J. That detail matters for the arithmetic in the reference logic.

### 6.2 `populated_when` (column K)
`Always` · `ClassSelected` · `NewBusiness` · `MTA` · `Cancellation` · `Reinstatement` · `Renewal` · `Quote` · `SaleComplete` · `Config` (fixed configuration value) · `Unknown`

### 6.3 `value_when_not_applicable` (column L)
`Absent` (key not in payload) · `Empty` (`""`) · `Zero` (`0` / `0.0`) · `Null` · `Default:<value>` (e.g. `Default:No`) · `NotApplicable` (always populated) · `Unknown`

### 6.4 `source` (column M)
`Question` (asked on screen) · `Calculated` (Instanda formula; put it in O if short) · `Config` (product configuration constant, e.g. booking codes) · `Integration` (written back by another API, e.g. Sparta, Radar) · `System` (platform field, e.g. CreatedOn, PolicyId) · `Unknown`

## 7. Rows that matter most (please do these first)

These decide the open findings and questions in the initial review (`abs-review/Fleet-BV_ABS_code-review_v0.1_111226.md`):

| Attribute(s) | Why | Finding / question |
|---|---|---|
| `MTACancellationReinstatement_COUNT`, `PolicyId`, `IsReinstatement`, `CreatedFrom` | Type, example per transaction, and what the count holds on a reinstatement | ABSP-BV-01, ABSB-BV-01, ABSP-BV-08, BVQ-1 |
| The 22 `IN_ABS_<Class>AnnualizedValue` / `…PremiumAdjustedValue` and 11 `IN_BC_ReportingSection<Class>` | Value for a class **not** on the policy (column L) | ABSP-BV-02, BVQ-2 |
| The 11 `IN_ABS_Has…SectionYesNo` and 11 `IN_BC_Has…SectionYesNo` | Are they the same flag, and can they differ? | X1, BVQ-3 |
| `IN_BC_TaxPostingText<Class>` (11) | Populated? Mandatory for ABS? | ABSB-BV-02 |
| `IN_BC_InstallmentRef`, `IPTRate`, `IN_BC_Commission`, `IN_BC_AppliedPercentagePr` | Integer vs decimal; fraction vs percent | ABS-B18/B19 patterns |
| `CreatedOn`, `IN_BC_MtcEffectiveDate`, `IN_ABS_PolicyInceptionDate`, `IN_ABS_PolicyLapseDate`, `IN_BC_DueDate` | Stored format and time zone | ABSP-BV-13 |
| `BV_AnyEntityTypeOne` … `Eleven` (+ `Id`) | Do these exist as named? What do they hold? | Mapping flag (§7 of the review) |

## 8. Extra rows worth adding

- **ABS attributes in the DD that the templates do not use.** Add them at the bottom with column B = `not used`. These may be mappings the template missed.
- **Attributes the template reads that are not in the DD:** just set F = `N`. That alone is a key result (a silent empty value).

## 9. Later integrations

The same column layout works for Radar, Docs & Comms, Sparta and the Fleet-only calls. When we reach each one, I'll generate a pre-filled CSV for it in the same way, so only columns F–O need filling.

## 10. What I'll do when it arrives

1. Join it to the template references by attribute name, and report every name mismatch (F = `N` or `Renamed`).
2. Check each role against type and population (§5), and update each finding's status: confirmed, closed, or re-rated.
3. Rebuild the synthetic payload from your example values and re-run the render cases.
4. Use column N to line up Fleet with CC/LB for the cross-product step.
