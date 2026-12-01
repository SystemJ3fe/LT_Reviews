# Hero 01 (overall outcome): open points

**Folder:** `_reference/Report_design/chart-lab/01-hero-outcome/` · **Started:** 30.11.2026 · **Owner:** Jeff
These points stay open until Jeff decides them. Agreed points move to the HANDOVER decisions log as RD-17 onwards.

## Mock-ups so far

| Option | File | Basis |
|---|---|---|
| v0.1 | `hero-outcome_mock_v0.1_301126.html` | Unit columns, regroup and colour switch, story player, Depth/Flat/Table |
| S | `hero-spec-bubble_mock_v0.1_301126.html` | `Report_Designer/3d_bubble_chart_spec.md` |
| C | `hero-combined_mock_v0.1_301126.html` | v0.1 + S combined ("outcome landscape") |
| I | `hero-iso-bubble_mock_v0.1_301126.html` | `Report_Designer/3d_isometric_bubble_chart_spec.md` + `IsometricBubbleBanner.tsx` |
| I v0.2 | `hero-iso-bubble_mock_v0.2_301126.html` | I with area depth rows, tinted-glass spheres, and the v0.1/S/C shift and filter elements |
| I v0.3 | `hero-iso-bubble_mock_v0.3_011226.html` | v0.2 + API-group scope cards, closable pop-ups (×, Esc, empty click), and a Findings (scatter) view that the spheres burst into |
| I v0.4 | `hero-iso-bubble_mock_v0.4_011226.html` | v0.3 + decisions OP-H10 to OP-H12: "Findings - All" = across family, down review area, colour severity; product filter and API-group drop-down; filters remove findings; trial dark severity ramp (OP-H4) |

## Open decisions

| # | Question | Notes |
|---|---|---|
| OP-H1 | Which direction is the hero: C, I, or a mix of the two? | Jeff asked for I as the base on 30.11, with the shift (regroup) and filter elements he likes from the other versions added afterwards |
| OP-H2 | Opening view | Suggested: fix status, coloured by severity. Alternative: start on All and let the story play |
| OP-H3 | Is the dark stage for the hero only, or for the whole report? | |
| OP-H4 | Severity shades on dark (same as O-6) | High, Medium and Low merged at dot size. **v0.4 trial ramp** (dark only): Critical `#ffd2bd`, Blocking `#ffa77f`, High `#ff7f4d`, Medium `#c8542f`, Low `#86453a` (muted). Passes the ordinal checks on `#0f172a`. Also used in the report skeleton's dark theme. Jeff to accept or reject; if accepted, it replaces the RD-13 dark row |
| OP-H5 | Areas shown by hue (the spec's coral, amber, teal, blue, violet) or by position (RD-14)? | Red and amber read as warning colours to a non-technical audience |
| OP-H7 | Default depth rows: review area (v0.2 default: no shared floor slots) or weighted severity (spec)? | Under the spec axis, 4 Housekeeping cells sit at exactly 1.0 and the 5 Unusual-data cells within 0.45; area rows give each pair its own position |
| OP-H8 | Remaining 3D overlap: Pricing 12 partly in front of Emails 8 (Unusual data column) | A taller sphere in a front row can cover a shorter one behind it. Mitigated by glass transparency, hover-to-front, drag and the Flat view (no overlap). Alternatives: higher camera angle, or offset rows |
| OP-H6 | Severity axis: a weighted average (spec), or the true mix shown by colour? | An average hides High findings; the real averages run 1.0–3.0, so the back of the box is empty |
| OP-H9 | Claims history (1 CC template) and Paycol (2 CC) are in `file-manifest.csv` but not in any of the five API groups | Add to an existing group, or add a sixth? They have no counted findings, so no figure changes today |
| OP-H10 | **Decided 01.12.2026 (Jeff): remove the filtered-out findings** (applied in v0.4) | Log as RD-17 when the hero is signed off |
| OP-H11 | **Decided 01.12.2026 (Jeff): open on Overview (3D).** "Findings - All": colour = severity, down = review area, across = family; filter by product and by API group (drop-down) | Applied in v0.4 |
| OP-H12 | **Decided 01.12.2026 (Jeff): label "Findings - All"** | Applied in v0.4 |

## API groups (v0.3, agreed by Jeff on 01.12.2026)

| Group | Integrations (manifest) | Counted review areas | Counted findings |
|---|---|---|---|
| All | – | all five | 179 |
| User access & broker accounts | UAMC (7 CC), Sparta (2 CC + 2 D&O) | none yet | 0 |
| Pricing & enrichment | LexisNexis (7 + 7), PE (3 CC), Radar (4 CC + 2 D&O) | W3 Radar | 38 |
| Underwriting | DeltaView (1 CC) | none yet | 0 |
| Docs & comms | Docs & Comms (22 CC + 13 D&O, excl. 1 `[notinuse]`) | W2a, W2b, AOMS | 132 |
| Contracts & CRM | ABS (2 + 2), MDM (1 + 1), Salesforce (1 + 1) | ABS | 9 |

Pending work-system reports, by group: R11 → Contracts & CRM; R12 → Docs & comms; R13 and R15 → Pricing & enrichment.
