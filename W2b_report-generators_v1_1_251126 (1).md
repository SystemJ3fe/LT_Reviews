| | |
|---|---|
| **Document** | W2b report generators: data model and builders for the four W2b reports and the Programme Reference |
| **Author** | Jeff Watson — Allianz UK (AI-assisted) |
| **Purpose** | Text copy of the scripts that generate the W2b HTML reports and the Programme Reference from one data module, for reissuing after Mode E (the zip could not be downloaded). |
| **Audience** | Jeff (PM); anyone repeating or extending the W2b checks |
| **Status** | Draft — 25.11.2026. Working scripts, not production code. AI makes mistakes: review before relying on them |
| **Version/Date** | v1.1_251126 |

## How they fit together

- `report_data.py`: the single data module (findings, schema questions, fixes, drift register, matrices, scope). Edit this first; every report and the Programme Reference read it.
- `build_reports.py`: shared builders (registers, drift, matrices, side-by-side diffs from the real released and proposed files, validation, appendix).
- `build_main.py`: assembles the NB, MTA and Renewal reports and the summary overview, the findings JSON and the proposed-templates zip. Needs `verification.json` from `verify_fixes.py` and the proposed files from `build_fixes.py`.
- `build_v12.py`: builds the Programme Reference from v10 plus the W2b data (v11 and v12 were built this way). Run it after the reports so its counts match.

### `report_data.py`

~~~~python
# -*- coding: utf-8 -*-
"""Single source of truth for the W2b reports (NB, MTA, Renewal, overview)."""

# ---------------------------------------------------------------- templates
T = {  # key: (product, short name, file, version, modified, lines, output)
 'bx-mtap': ('BX','mta-schedule','dc-completecomputer-mta-schedule-transform-request.liquid','1.5.0.0','2026-10-15',528),
 'bx-mtaq': ('BX','mtaquoteschedule','dc-completecomputer-mtaquoteschedule-transform-request.liquid','1.5.0.0','2026-10-15',537),
 'bx-nbp':  ('BX','newbusiness-schedule','dc-completecomputer-newbusiness-schedule-transform-request.liquid','1.5.0.0','2026-10-15',538),
 'bx-nbq':  ('BX','newbusinessquoteschedule','dc-completecomputer-newbusinessquoteschedule-transform-request.liquid','1.5.0.0','2026-10-15',535),
 'bx-inv':  ('BX','renewalinvitationschedule','dc-completecomputer-renewalinvitationschedule-transform-request.liquid','1.5.0.0','2026-08-06',597),
 'bx-invw': ('BX','renewalinvitationschedule-wodv','dc-completecomputer-renewalinvitationschedule-wodv-transform-request.liquid','1.1.0.0','2026-08-05',521),
 'bx-rns':  ('BX','renewalschedule-wodv','dc-completecomputer-renewalschedule-wodv-transform-request.liquid','1.0.0.0','2026-07-24',511),
 'lb-mtap': ('LB','mtapolicyschedule','dao_mtapolicyschedule-transform-request.liquid','1.0.0.1','2026-09-08',498),
 'lb-mtaq': ('LB','mtaquoteschedule','dao_mtaquoteschedule-transform-request.liquid','1.0.0.1','2026-09-08',494),
 'lb-nbp':  ('LB','newbusinesspolicyschedule','dao_newbusinesspolicyschedule-transform-request.liquid','1.0.0.1','2026-08-31',553),
 'lb-nbq':  ('LB','newbusinessquoteschedule','dao_newbusinessquoteschedule-transform-request.liquid','1.0.0.1','2026-08-31',548),
}
SCOPE_EXTRA = {  # sample and contract per template
 'bx-mtap':('MTA Bind payload (premises 1,2,3) with the real MTA GetEndorsements response (reshaped, labelled)','<code>Mid_Term_Adjustment_Schedule_DT.xsd</code>; example <code>MTA_Policy_schedule_combined_V3</code>'),
 'bx-mtaq':('MTA Referred payload (premises 1,2,3) with the real MTA GetEndorsements response (reshaped, labelled)','<code>Mid_Term_Adjustment_Schedule_DT.xsd</code>; example <code>AOMS_Mid_Term_Adjustment_Quote_Schedule_CC</code>'),
 'bx-nbp':('Natural NB GetPolicy (1 premise); labelled synthetic NB (2 premises) with the real NB GetEndorsements response','<code>New_Business_Schedule_DT.xsd</code>; example <code>AOMS_New_Business_Policy_Schedule_v1</code>'),
 'bx-nbq':('Natural NB GetPolicy (1 premise); labelled synthetic NB (2 premises) with the real NB GetEndorsements response','<code>Quote_Schedule_DT.xsd</code>; example <code>NewBusinessQuote_Schedule_CC</code>'),
 'bx-inv':('Natural renewal quote G8WMYD (2 premises, arrays lifted to root, labelled); MTA-derived synthetic arrays for the Added/Removed cases','<code>Renewal_Invitation_Schedule__1_.xsd</code>; example <code>Renewal_Invitation_Schedule__1_</code>'),
 'bx-rns':('Renewal quote G8WMYD (no endorsements); MTA Bind payload with the real MTA GetEndorsements response (reshaped, labelled)','<code>Renewal_Invitation_Schedule__1_.xsd</code>; example <code>Doc_Renewal_Schedule</code>'),
 'bx-invw':('MTA Bind payload with the real MTA GetEndorsements response (reshaped, labelled); renewal quote G8WMYD (no endorsements)','<code>Renewal_Invitation_Schedule__1_.xsd</code>; example <code>Renewal_Invitation_Schedule__1_</code>'),
 'lb-mtap':('LB MTA payload (12 populated conviction and health-named fields removed from a working copy); stub endorsements','<code>Mid_Term_Adjustment_Schedule_DT.xsd</code> (working reading); example <code>Amendment_Policy_Schedule_d_o</code>'),
 'lb-mtaq':('LB MTA payload (as above); stub endorsements','<code>Mid_Term_Adjustment_Schedule_DT.xsd</code> (working reading)'),
 'lb-nbp':('Labelled synthetic NB state (LB MTA payload with <code>IsMTA</code> false); no LB NB sample exists','<code>New_Business_Schedule_DT.xsd</code> (working reading); example <code>New_Business_Schedule_D_O_1_0</code>'),
 'lb-nbq':('Labelled synthetic NB state (as above)','<code>Quote_Schedule_DT.xsd</code> (working reading); example <code>Quote_Schedule_d_o</code>'),
}
PROPOSED = {  # template key: (proposed file, version)
 'bx-mtap':('dc-completecomputer-mta-schedule-transform-request_PROPOSED_1_5_0_1.liquid','1.5.0.1'),
 'bx-mtaq':('dc-completecomputer-mtaquoteschedule-transform-request_PROPOSED_1_5_0_1.liquid','1.5.0.1'),
 'bx-nbp':('dc-completecomputer-newbusiness-schedule-transform-request_PROPOSED_1_5_0_1.liquid','1.5.0.1'),
 'bx-nbq':('dc-completecomputer-newbusinessquoteschedule-transform-request_PROPOSED_1_5_0_1.liquid','1.5.0.1'),
 'bx-inv':('dc-completecomputer-renewalinvitationschedule-transform-request_PROPOSED_1_5_0_1.liquid','1.5.0.1'),
 'bx-rns':('dc-completecomputer-renewalschedule-wodv-transform-request_PROPOSED_1_0_0_1.liquid','1.0.0.1'),
 'bx-invw':('dc-completecomputer-renewalinvitationschedule-wodv-transform-request_PROPOSED_1_1_0_1.liquid','1.1.0.1'),
 'lb-mtap':('dao_mtapolicyschedule-transform-request_PROPOSED_1_0_0_2.liquid','1.0.0.2'),
 'lb-mtaq':('dao_mtaquoteschedule-transform-request_PROPOSED_1_0_0_2.liquid','1.0.0.2'),
 'lb-nbp':('dao_newbusinesspolicyschedule-transform-request_PROPOSED_1_0_0_2.liquid','1.0.0.2'),
 'lb-nbq':('dao_newbusinessquoteschedule-transform-request_PROPOSED_1_0_0_2.liquid','1.0.0.2'),
}
# ---------------------------------------------------------------- findings
# id: dict(was, sev, cls, host, ev, status, text, fix, where={report: [(tplkey, 'lines')...]}, applied=F-id or None)
H,M,L='High','Medium','Low'
FIND = {}
def F(id,sev,text,was='',cls='BASELINE-ISSUE',host='Both',ev='proven (local)',status='open',fix='',applied=None,where=None,layer='1'):
    FIND[id]=dict(id=id,sev=sev,text=text,was=was,cls=cls,host=host,ev=ev,status=status,fix=fix,applied=applied,where=where or {},layer=layer)

F('DC-BX-70',H,'<b>Customer or premises city is not escaped.</b> The <code>PostTown</code> line ends <code>| default:"NA" |  }}</code>, a filter with no name, so the value goes out as typed. A city containing <code>&amp;</code> or <code>&lt;</code> makes the whole document not well-formed. The quote templates have <code>escape</code> on the same element.',
  was='N4',ev='proven (local, both syntax levels)',applied='F1',fix='<code>| default:"NA" | escape</code>',
  where={'NB':[('bx-nbp','491 (premises city)')],'MTA':[('bx-mtap','105 (customer city)')]})
F('DC-BX-71',M,'<b>The convictions loop miscounts when the count is text.</b> <code>CountConvictions | minus: 1</code> throws at syntax level 20 for a numeric string or an empty string; the assign is skipped and <code>count</code> keeps the value 4 from an earlier loop, so 5 blocks are written whatever the real count. At level 22 numeric strings work but <code>""</code> still fails. The samples carry <code>0.0</code>, so they never show it.',
  was='N8',host='Verify (syntax level)',ev='proven (local); host level unknown',status='carried-in',fix='Do not do arithmetic on a possibly-text value, and use a dedicated variable instead of <code>count</code>. Needs a developer and BA choice.',
  where={'NB':[('bx-nbp','375'),('bx-nbq','372')],'MTA':[('bx-mtap','365'),('bx-mtaq','374')],'RN':[('bx-inv','433'),('bx-invw','357'),('bx-rns','338')]})
F('DC-BX-72',M,'<b>Clause validation can never fire.</b> The loops test the field <i>names</i> (and the list string starts with a space), so <code>errors</code> stays empty and <code>Status</code> is always <code>success</code>. <code>ClauseReference</code> and <code>ClauseTitle</code> are mandatory in the XSD. In the NB policy the premises gate also tests <code>Instances.endorsementList.size</code> on an array, which is always false.',
  was='N6',status='carried-in',fix='Test the assigned values and trim the list. Behaviour change when a clause cannot be parsed: needs BA approval.',
  where={'NB':[('bx-nbp','27, 41 (and 35)'),('bx-nbq','28, 42')],'MTA':[('bx-mtap','26, 40'),('bx-mtaq','26, 40')]})
F('DC-BX-73',M,'<b>A clause can print under the wrong address, with no error.</b> The premise address defaults to premise 1 (<code>docsindex</code> 0) when the clause index is not in <code>Premises_IndexList</code>, when the list is missing, or when it has spaces (<code>"1, 3"</code>). Clause matching itself is correct for lists <code>1,2,3</code> and <code>1,3</code>, with an integer or a text index.',
  was='N2, N1',cls='VALIDATE',ev='proven (local, both levels); index model unconfirmed',status='carried-in',fix='Compare after <code>strip</code>; default <code>-1</code> and print the address only when found. Settle the index model first (integration owner).',
  where={'NB':[('bx-nbp','158–164, 298–304'),('bx-nbq','155–161, 295–301')],'MTA':[('bx-mtap','153–163, 288–299'),('bx-mtaq','157–168, 297–308')],'RN':[('bx-invw','135–146, 277–288'),('bx-rns','118–129, 258–269')]})
F('DC-BX-74',L,'<b>Bare <code>.size</code> on lists that may be missing.</b> A missing <code>endorsementList</code> or <code>Instances</code> logs an error and renders here; behaviour on the host is not known.',
  was='N17',host='Verify',ev='inferred; no crash locally',status='carried-in',fix='Assign <code>| size</code> first, as the policy-level block already does. Host test 5.',
  where={'NB':[('bx-nbp','35, 144, 153, 280, 284, 293'),('bx-nbq','36, 141, 150, 277, 281, 290')],'MTA':[('bx-mtap','34, 143, 150, 270, 274, 283'),('bx-mtaq','34, 143, 152, 279, 283, 292')],'RN':[('bx-inv','6 hits'),('bx-invw','121, 130, 259, 263, 272'),('bx-rns','5 hits')]})
F('DC-BX-75',L,'<b>The clause block is written twice</b>, under <code>&lt;Clause&gt;</code> and again under <code>&lt;Terrorism&gt;</code>. The XSD allows both and the agreed MTA example has clauses under <code>Terrorism</code>, so this is a question for Docs &amp; Comms (SQ-7). Duplicated code also doubles any fix.',
  was='CF-2',cls='VALIDATE',ev='inferred (code, XSD, example)',status='carried-in',fix='Ask Docs &amp; Comms. If intended, extract the shared logic.',
  where={'NB':[('bx-nbp','123 and 258'),('bx-nbq','120 and 255')],'MTA':[('bx-mtap','123 and 248'),('bx-mtaq','122 and 257')],'RN':[('bx-invw','99 and 236'),('bx-rns','83 and 218')]})
F('DC-BX-76',M,'<b>Required elements have no default.</b> <code>DayOneUpliftPercentage</code>, the Terrorism <code>HasInsured</code> (mandatory <code>Yes</code>/<code>No</code>) and <code>HasBreach</code> render empty when the source is missing. The quote and NB siblings already have defaults for some of these, so the templates disagree with each other.',
  applied='F2',fix='<code>default:0</code> and <code>default:"No"</code>, as the siblings do.',cls='ONE-SIDED-FIX',
  where={'NB':[('bx-nbp','259 (Terrorism HasInsured)'),('bx-nbq','256 (Terrorism HasInsured)')],'MTA':[('bx-mtap','193 (DayOneUplift), 249 (Terrorism HasInsured), 457 (HasBreach)')]})
F('DC-BX-77',L,'<b>Spaces sit inside element values</b> (<code>&gt; {{ x }}&lt;</code>), so the value arrives with spaces. One padded <code>xs:dateTime</code> (<code>MostRecentCCJDate</code>) is rejected by libxml2; a strict XSD whitespace rule would trim it, so acceptance depends on the consumer (SQ-10).',
  applied='F4',fix='Remove the spaces. Whitespace only.',
  where={'NB':[('bx-nbp','6 values'),('bx-nbq','6 values')],'MTA':[('bx-mtap','414, 418, 422, 432, 479'),('bx-mtaq','6 values')],'RN':[('bx-inv','7 values'),('bx-invw','7 values (80, 407, 411, 415, 425, 472)'),('bx-rns','6 values')]})
F('DC-BX-78',L,'<b>A blank trade is not skipped.</b> The trade loop skips <code>"n/a"</code> and missing values but not <code>""</code>, so a blank trade becomes a business activity with <code>NA</code>.',
  cls='VALIDATE',fix='Add <code>!= blank</code> once BA confirms (the W2a blank-trades question).',
  where={'NB':[('bx-nbp','363'),('bx-nbq','360')],'MTA':[('bx-mtap','353'),('bx-mtaq','362')]})
F('DC-BX-79',H,'<b>The templates read a different GetEndorsements shape from the one the API returns.</b> They read <code>externalAPIName</code>, <code>multiItem.multiItem[]</code>, <code>VariableValue</code> and <code>Instances</code>. The API (YAML and two real responses) returns <code>multiItems</code>, <code>variableValue</code> and <code>instances</code>, with no <code>externalAPIName</code>. With only the name added, policy-level clauses print and <b>no premises clauses print at all</b>, with <code>Status</code> still <code>success</code>. Reshaped as in RCA 4.1, every clause lands on the right premise (MTA premises 1 to 3 get 2, 3 and 3 clauses; NB premises 1 and 2 get 2 and 3).',
  was='N10',host='Verify',layer='2 or 5',cls='VALIDATE',ev='proven (local) with real responses; host reshape unknown',status='carried-in',fix='Integration owner: settle the contract (reshape in the Function App, or read the documented shape in the template) and add a check that fails loudly when premises endorsements exist but none are written.',
  where={'NB':[('bx-nbp','externalAPIName 22, 125, 261; premises path 34, 139, 279'),('bx-nbq','externalAPIName 23, 122, 258; premises path 35, 136, 276')],'MTA':[('bx-mtap','externalAPIName 21, 125, 251; premises path 33, 139, 269'),('bx-mtaq','externalAPIName 21, 124, 260; premises path 33, 138, 278')],'RN':[('bx-invw','externalAPIName 101, 239; premises path 116, 258'),('bx-rns','externalAPIName 85, 221; premises path 99, 239')]})
F('DC-BX-80',M,'<b>A <code>Yes</code>/<code>No</code> element defaults to <code>0</code> or <code>NA</code>.</b> <code>HasAmendmends</code> (MTA quote), <code>Legislation</code>, <code>WelfareLegislation</code> and <code>HasClaims</code> (NB quote), <code>HasClaims</code> (invitation and invitation <code>-wodv</code>) and <code>HasFloodHistory</code> (invitation <code>-wodv</code>) fall back to a value the XSD does not allow. One-sided: the policy siblings have <code>"No"</code>. Proven by removing the source value.',
  applied='F3',cls='ONE-SIDED-FIX',fix='<code>default:"No"</code>.',
  where={'NB':[('bx-nbq','467, 468 (Legislation, WelfareLegislation), 520 (HasClaims)')],'MTA':[('bx-mtaq','403 (HasAmendmends)')],'RN':[('bx-inv','582 (HasClaims)'),('bx-invw','502 (HasFloodHistory), 506 (HasClaims)')]})
F('DC-BX-81',M,'<b>The policy schedule writes its header elements out of XSD order.</b> <code>PolicyNumber</code>, <code>RenewalDate</code> and <code>ProcessingBranch</code> come before the premium elements; the XSD sequence puts them after. The older MTA quote example and the NB policy example have the same order, so the examples and the XSD disagree (SQ-2). The MTA quote template already follows the XSD.',
  cls='VALIDATE',fix='Re-order as the MTA quote schedule does, once Docs &amp; Comms confirms the order (SQ-2).',
  where={'NB':[('bx-nbp','66–70')],'MTA':[('bx-mtap','65–67')]})
F('DC-BX-82',M,'<b><code>RenewalDate</code> is mandatory but empty at the MTA-quote stage.</b> The Referred payload has no <code>IN_AOMS_RenewalDate</code>, so the element is empty (invalid <code>xs:dateTime</code>). The Bind payload has it.',
  cls='VALIDATE',layer='1 or 3',fix='Confirm whether the date exists when the MTA quote is produced (SQ-12); then agree a default or a stage rule.',
  where={'MTA':[('bx-mtaq','76'),('bx-mtap','66')]})
F('DC-BX-83',L,'<b>The wall and roof <code>Percentage</code> has no default.</b> A material with a blank percentage gives an empty <code>xs:decimal</code>, which is invalid. In the current payloads the plain percentage field is <i>absent</i> when blank (an <code>_def</code> helper holds 0.0). The two invitation templates read the <code>_def</code> helper for the wall percentage and avoid the empty element; the MTA, NB and renewal schedule templates read the plain field and print it empty (proven with a synthetic wall material). The plain names are the data dictionary\'s, so this is a choice to confirm, not a mistake in itself.',
  fix='Default or skip when blank (agree with the owner).',
  where={'NB':[('bx-nbp','502, 514'),('bx-nbq','499, 511')],'MTA':[('bx-mtap','492, 504'),('bx-mtaq','501, 513')],'RN':[('bx-inv','561, 573'),('bx-invw','485, 497'),('bx-rns','470, 487')]})
F('DC-BX-84',L,'<b>Text elements default to the number 0.</b> A missing branch phone number, broker name or number, or insured name prints <code>0</code>; the siblings use <code>NA</code>.',
  cls='VALIDATE',fix='Default <code>"NA"</code> after the BA answer.',
  where={'NB':[('bx-nbp','69 (BranchPhoneNumber)'),('bx-nbq','107–108 (broker name and number)')],'RN':[('bx-inv','173 (OrganisationName)'),('bx-invw','50 (OrganisationName)')]})
F('DC-BX-85',H,'<b>The renewal invitation needs its clause arrays at the root, but the real payload carries them inside the payload.</b> It reads <code>CurrentPolicyClauses</code>, <code>PreviousPolicyClauses</code>, <code>CurrentPremisesClauses</code> and <code>PreviousPremisesClauses</code> as bare root variables (by design, per the clause-array note). The real renewal payload has them beside <code>Premises</code>, which the template sees as <code>docsandcomms</code>. As supplied, <b>no clause statuses print</b>. With the arrays at root it is correct, including a simulated underwriting change (Added, Removed, Current).',
  host='Verify',layer='2',cls='VALIDATE',ev='proven (local) on a real renewal payload; host binding unknown',fix='Document the root-level requirement and add a visible check when the arrays are empty; or read <code>docsandcomms.</code> if that is where they arrive. Settle with one correlated BX renewal run.',
  where={'RN':[('bx-inv','22–141 (policy level), 225–282 and 340–401 (premises)')]})
F('DC-BX-86',M,'<b>Clause codes and titles are not escaped in the premises block.</b> Twelve emits lack <code>escape</code>; a title containing <code>&amp;</code> or <code>&lt;</code> makes the document not well-formed (proven). The policy-level titles in the same template are escaped. Twenty numeric excess emits across the three renewal templates (8, 4 and 8) also lack <code>escape</code>. The invitation <code>-wodv</code> has no clause-code or title defect: its clause emits are escaped.',
  applied='F5',fix='Add <code>| escape</code> to all twelve clause emits and the excess emits.',
  where={'RN':[('bx-inv','244, 245, 252, 253, 271, 272, 361, 362, 370, 371, 390, 391; excess 203–218'),('bx-invw','80, 81, 84, 85, 90, 91, 94, 95 (excess)'),('bx-rns','75, 76, 79, 80 (excess)')]})
F('DC-BX-87',M,'<b><code>TotalLastYearPremium</code> is written before <code>AnnualPremium</code>.</b> The XSD puts it straight after <code>TotalAnnualPremium</code> (position 19 of the sequence), and the valid invitation example does too. All three renewal templates break the sequence.',
  applied='F6',fix='Move the element after <code>TotalAnnualPremium</code>.',
  where={'RN':[('bx-inv','157'),('bx-invw','35'),('bx-rns','32')]})
F('DC-BX-88',L,'<b>Filter order on <code>TotalLastYearPremium</code>.</b> <code>| escape | default: 0</code> in the renewal schedule. On the local engine a missing or empty value still gives <code>0</code>, so the default does fire; this is hygiene, not a defect here.',
  host='Verify',ev='proven (local)',applied='F6',fix='Order <code>default</code> then <code>escape</code>, as the invitation does. Host test 8.',
  where={'RN':[('bx-rns','32')]})
F('DC-BX-89',M,'<b>Two clause index models in one family.</b> The invitation matches a clause index to the premise\'s <i>array position</i>; the NB, MTA and renewal-schedule templates map the index through <code>Premises_IndexList</code>. After a removal (list <code>1,3</code>), one model loses premise 3\'s clauses and the other prints them. Proven both ways; which model Instanda and DeltaView use is not known.',
  cls='VALIDATE',layer='1 or 3',fix='Integration owner settles one model; then align.',
  where={'RN':[('bx-inv','227, 344')]})
F('DC-BX-90',L,'<b>Which invitation variant runs live cannot be proven from the files.</b> The with-DeltaView invitation, the without-DeltaView invitation (1.1.0.0, reviewed here) and the renewal schedule take different inputs and print different clause information: Current, Added and Removed; <code>Current</code> for every clause; or no status.',
  cls='VALIDATE',host='Verify',layer='2 or 5',ev='inferred (clause-array note)',fix='Integration owner confirms the selection rule.',where={'RN':[('bx-inv','n/a')]})
F('DC-BX-91',L,'<b>Current equals Previous on the real renewal payload</b>, so every clause shows as Current. This fits the mirror-then-replace proposal (UTS-19331), where genuinely updated current clauses exist only after underwriting applies them at Quote stage. Not a template defect; the Added and Removed output depends on that state.',
  cls='VALIDATE',layer='3',host='n/a',ev='real payload; clause-array note (inferred)',fix='Confirm whether the workaround is deployed and at which stage the schedule is produced.',where={'RN':[('bx-inv','n/a')]})
F('DC-BX-92',L,'<b>Hygiene.</b> Trailing whitespace (19 to 27 lines per BX template), spaces before pipes, and a stale byte-identical copy of the renewal schedule (<code>renewalschedule-transform-request</code>, SHA <code>6ff67c2e9d</code>) that should be synced or retired.',
  fix='Trim trailing whitespace at the next release; retire or sync the duplicate.',
  where={'NB':[('bx-nbp','19 lines'),('bx-nbq','27 lines')],'MTA':[('bx-mtap','20 lines'),('bx-mtaq','24 lines')],'RN':[('bx-inv','27 lines'),('bx-invw','27 lines'),('bx-rns','25 lines')]})

F('DC-LB-54',H,'<b>The LB policy schedules print the quote reference where the policy number belongs, and never print the policy number.</b> <code>AgreementReferenceNumber</code> reads <code>QuoteRef</code>; there is no <code>PolicyNumber</code> element. The LB payload carries a policy number. The BX policy schedules emit <code>PolicyNumber</code>. The 1.0.0.5 MTA fix (C2) put the policy number in <code>AgreementReferenceNumber</code>, but the deployed version is 1.0.0.1. The agreed D&amp;O policy examples carry <code>AgreementReferenceNumber</code> only, so which identifier belongs there is a schema question (SQ-18).',
  was='Q46, C2',cls='DEFECT',ev='proven (local); payload and examples checked',status='carried-in',fix='Held back: set <code>AgreementReferenceNumber</code> from <code>PolicyNumber</code> (fall back to <code>QuoteRef</code>) once Docs &amp; Comms and the BA confirm (SQ-18).',
  where={'NB':[('lb-nbp','47')],'MTA':[('lb-mtap','47')]})
F('DC-LB-55',H,'<b>The LB templates depend on a syntax level the host may not run.</b> They write values as <code>&lt;X&gt;</code>, a new line, <code>{{- ... -}}</code>, a new line, <code>&lt;/X&gt;</code> and rely on the dashes to trim. At DotLiquid syntax level 20 (the default) the dashes on output tags do not trim, so values arrive as <code>"\\nNo\\t\\t"</code>: <b>6, 6, 10 and 9 XSD errors</b> in the four templates, against 1, 1, 0 and 0 at level 22. The BX templates give identical results at both levels.',
  host='Verify (syntax level)',cls='DEFECT',ev='proven (local, levels 20 and 22); host level unknown',applied='F7',fix='Write each value on one line, <code>&lt;X&gt;{{ ... }}&lt;/X&gt;</code>. Output is identical at either level (proven).',
  where={'NB':[('lb-nbp','78 emits'),('lb-nbq','77 emits')],'MTA':[('lb-mtap','49 emits'),('lb-mtaq','48 emits')]})
F('DC-LB-56',M,'<b>Excess amounts can print as invalid numbers.</b> <code>| append: \'.00\' | default: 0</code> adds <code>.00</code> to every value, so <code>£1,000.50</code> becomes <code>1000.50.00</code> and a blank becomes <code>.00</code>; the default can never fire because the appended text is never blank.',
  was='DMS2',applied='F8',fix='Add <code>.00</code> only when the amount has no decimal point. Valid outputs do not change.',
  where={'NB':[('lb-nbp','92, 96, 101, 106'),('lb-nbq','88, 92, 97, 102')],'MTA':[('lb-mtap','89, 93, 98, 103'),('lb-mtaq','88, 92, 97, 102')]})
F('DC-LB-57',M,'<b><code>Yes</code>/<code>No</code> elements default to <code>0</code> or <code>NA</code>.</b> Thirteen defaults across the four templates: <code>IsOperatingInHighRiskSector</code> (<code>NA</code>), <code>ChangesMadeToMembersBenefitsInPast12Months</code> (<code>0</code>), <code>HasAmendmends</code> in the MTA quote (<code>0</code>) and <code>Legislation</code>, <code>WelfareLegislation</code> in the NB templates (<code>0</code>). Several sit behind gates, so the sample never reaches them; proven with targeted payloads.',
  applied='F3',cls='SHARED-ISSUE',fix='<code>default: \'No\'</code>.',
  where={'NB':[('lb-nbp','184 (high-risk answer), 365, 366 (Legislation, WelfareLegislation), 493 (benefits changes)'),('lb-nbq','180 (high-risk answer), 360, 361 (Legislation, WelfareLegislation), 488 (benefits changes)')],'MTA':[('lb-mtap','179 (high-risk answer), 444 (benefits changes)'),('lb-mtaq','178 (high-risk answer), 257 (HasAmendmends), 440 (benefits changes)')]})
F('DC-LB-58',H,'<b>Customer city is not escaped in the MTA policy schedule.</b> Same nameless filter as DC-BX-70. The LB MTA quote has <code>escape</code>, so this is a one-sided fix.',
  was='',cls='ONE-SIDED-FIX',ev='proven (local)',applied='F1',fix='<code>| default:"NA" | escape</code>',
  where={'MTA':[('lb-mtap','78')]})
F('DC-LB-59',M,'<b>Clause validation can never fire</b> (same as DC-BX-72): the loop tests the field names and the list starts with a space.',
  status='open',cls='SHARED-ISSUE',fix='As DC-BX-72; BA approval for the behaviour change.',
  where={'NB':[('lb-nbp','26'),('lb-nbq','26')],'MTA':[('lb-mtap','26'),('lb-mtaq','26')]})
F('DC-LB-60',M,'<b>The convictions loop miscounts when the count is text</b> (same as DC-BX-71).',
  host='Verify (syntax level)',cls='SHARED-ISSUE',fix='As DC-BX-71.',
  where={'NB':[('lb-nbp','234'),('lb-nbq','229')],'MTA':[('lb-mtap','229'),('lb-mtaq','228')]})
F('DC-LB-61',L,'<b>Gates compare exact-case text, and one gate names a trade.</b> Four gates per file (<code>== \'Yes\'</code>, <code>== \'Confirmed\'</code>) are not lower-cased as the BX gates are, and the high-risk section opens only when <code>PrimaryTrade == "Resident Association"</code>.',
  cls='VALIDATE',ev='inferred',fix='Lower-case the answers first; ask the BA whether the trade literal is intended.',
  where={'NB':[('lb-nbp','182, 187, 192, 501'),('lb-nbq','178, 182, 187, 496')],'MTA':[('lb-mtap','177, 182, 187, 452'),('lb-mtaq','176, 181, 186, 448')]})
F('DC-LB-62',L,'<b>No default on <code>HasBreach</code> in the MTA policy schedule</b>, which the MTA quote has. One-sided.',
  cls='ONE-SIDED-FIX',applied='F2',fix='<code>default:"No"</code>',where={'MTA':[('lb-mtap','321')]})
F('DC-LB-63',L,'<b>Broker name and number default to <code>0</code> in the quote templates</b> (<code>"NA"</code> in the policy templates), so a missing broker name prints <code>0</code>.',
  cls='VALIDATE',fix='Default <code>"NA"</code> after the BA answer.',
  where={'NB':[('lb-nbq','82–83')],'MTA':[('lb-mtaq','83 (number)')]})
F('DC-LB-64',L,'<b>The MTA quote lacks an element the MTA policy has.</b> <code>WasLitigationAgainstProposerDirectorOrPartner</code> is written by the policy schedule only.',
  cls='VALIDATE',fix='Ask the BA whether the quote should carry it.',where={'MTA':[('lb-mtap','336–338')]})
F('DC-LB-65',L,'<b>Hygiene.</b> Trailing whitespace (9 and 14 lines in the two MTA files), a nested duplicate <code>EPLRequired</code> check, <code>endorsementItem.variableValue</code> against <code>["variableValue"]</code> between siblings, and a generic header description.',
  fix='Tidy at the next release.',where={'MTA':[('lb-mtap','9 lines'),('lb-mtaq','14 lines')]})
F('DC-LB-66',L,'<b><code>RenewalDate</code> has no date format in the NB quote</b> (the policy template formats it). Passes the XSD on the samples.',
  cls='VALIDATE',fix='Note only.',where={'NB':[('lb-nbq','57')]})
F('DC-LB-67',L,'<b>An empty <code>ProcessingBranch</code> is written before the premium elements</b> in the MTA policy schedule. At level 22 this is the one XSD error left; the agreed D&amp;O MTA policy example validates without it.',
  cls='VALIDATE',fix='Remove or move once Docs &amp; Comms confirms (SQ-2).',where={'MTA':[('lb-mtap','49')]})

# mapping flags (no severity)
MAPFLAGS = {
 'NB':[('Wall and roof construction fields','wall percentage <code>WallConstructionTypePercentage_n</code> (plain); roof <code>RoofConstructionTypeValidationOther_n</code> and plain percentage','n/a (no locations)','current payloads carry <code>_def</code> helpers and omit the plain fields when blank; a populated current payload would settle which is read (DC-X-15)'),
       ('<code>AnnualPremiumTax</code>','<code>IPT</code> (NB policy and quote; equal to <code>AnnualIPT</code> on the NB sample, different on MTA data)','<code>IPT</code> (as BX, unconfirmed: no LB dictionary)','MTA templates and the lineage map use <code>AnnualIPT</code>'),
       ('<code>BrokerAccountNumber</code> source','<code>IN_Sparta_AccountNumber</code> (policy), <code>AgentGroupRefID</code> (quote; matches the lineage map)','<code>BrokerAccountNumber</code>','three sources across the two products'),
       ('<code>RenewalDate</code> source and format','<code>IN_AOMS_RenewalDate</code> formatted (policy); <code>RenewalDate</code> raw (quote)','<code>IN_AOMS_RenewalDate</code> formatted (policy); raw (quote)','both pass the XSD')],
 'MTA':[('Wall and roof construction fields','as for NB','n/a (no locations)','as for NB (DC-X-15)'),
        ('<code>HasBasementLocation</code>','<code>InstalledComputerEquipmentOnTheGroundFloor</code> (as the lineage map says)','n/a (no locations)','meaning looks odd; BA question'),
        ('<code>HasAmendmends</code>','<code>NoticeOfPreviouslyDeclinedInsurance</code> (as the lineage map says)','same field','meaning looks odd; BA question'),
        ('Claims count','<code>ClaimsInThePast5Years_Count</code>','<code>Claims_Count</code>','different names, same slot'),
        ('<code>AwreOfAnyIncidentsForClaimYN</code>','n/a','read by LB as spelled','spelling; no LB dictionary to confirm')],
 'RN':[('Wall percentage field','renewal schedule: plain; invitation and invitation <code>-wodv</code>: <code>_def</code>','n/a','DC-X-15'),
        ('<code>API_Previous_PolicyOtherClaimExcess</code>','current field is <code>PolicyAllOtherExcess</code>','n/a','both exist in the dictionary; naming only')],
}
# ---------------------------------------------------------------- schema questions
SQ = [
 ('SQ-1','<b>Which XSD copies and which example outputs are current?</b> The Confluence XSDs carry no file version (all say "Version 1.0 on 26/03/2024"). Of the six BX examples checked, two validate against their DT XSD (NB quote, renewal invitation) and four do not (MTA policy, MTA quote, NB policy, renewal schedule). All three D&amp;O examples validate. Error counts are lower bounds: libxml2 stops at the first error in a content model.','XSD validation of the examples','all'),
 ('SQ-2','<b>Element order in <code>PolicySchedule</code>.</b> The XSD puts <code>PolicyNumber</code>, <code>ProcessingBranch</code> and <code>RenewalDate</code> after the premium elements. The BX MTA policy and NB policy templates, the MTA quote example and the NB policy example put them before; the MTA policy example and the MTA quote template follow the XSD. The LB MTA policy template writes an empty <code>ProcessingBranch</code> early. Does the consumer need the XSD order?','XSD, templates, examples','DC-BX-81, DC-LB-67'),
 ('SQ-3','<b><code>IndemnityPeriod</code> and <code>IndemnityPeriodMonths</code> type.</b> The XSD says <code>xs:decimal</code>. The sources hold text such as <code>"6 months"</code> and <code>"12 months"</code>. The MTA quote example carries <code>6 months</code>; both NB examples carry numbers (12, 10). Which is right, and should the template convert the label to a number?','XSD, payloads, examples','—'),
 ('SQ-4','<b>Address element order.</b> <code>FullUnstructuredAddressLine</code> is written before <code>County</code> and <code>Country</code>, which the XSD sequence does not allow. Both MTA examples have the same order.','XSD, examples','—'),
 ('SQ-5','<b>Clause structure.</b> The agreed MTA policy example writes clause elements flat under <code>PolicyClause</code> and <code>PremiseClause</code>. The XSD and the templates use <code>ClauseDetails</code> and <code>PremisesDetails</code> wrappers. Which does the consumer read?','XSD, example','—'),
 ('SQ-6','<b>Envelope.</b> The XSDs root at <code>DocumentModel</code>; the templates write <code>Response</code> then <code>ScheduleDocumentModel</code>. The BX NB policy example adds an <code>InformationAssetType</code> attribute and a <code>DocumentFulfilmentType</code> element the XSD lacks. What is the agreed envelope?','XSD, examples, templates','—'),
 ('SQ-7','<b>Clauses under <code>Terrorism</code>.</b> The BX templates write every policy and premises clause a second time under <code>Terrorism</code> (the XSD allows it). Should <code>Terrorism</code> hold every clause or only terrorism ones?','templates, XSD, example','DC-BX-75'),
 ('SQ-8','<b>Previous clauses.</b> The MTA GetEndorsements response also returns <code>PreviousPolicyClauses</code> and <code>PreviousPremisesClauses</code>, which no template reads. Should an MTA schedule show them?','real MTA response','—'),
 ('SQ-9','<b>Clause wording as HTML in CDATA.</b> Entities such as <code>&amp;#39;</code> stay literal inside CDATA. Is the wording rendered as HTML?','real responses','—'),
 ('SQ-10','<b>Dates with surrounding spaces</b> (<code>MostRecentCCJDate</code>): does the consumer trim them? libxml2 rejects the padded value.','XSD validation','DC-BX-77'),
 ('SQ-11','<b>Quote and policy differences.</b> The BX MTA quote omits <code>ProductCode</code> and <code>ProcessingBranch</code> and adds <code>AgreementReferenceNumber</code>; the NB quote has <code>AgreementReferenceNumber</code> and no <code>PolicyNumber</code> (as the Quote XSD intends). Are these intended?','same-payload diffs','—'),
 ('SQ-12','<b><code>RenewalDate</code> at MTA-quote stage.</b> The element is mandatory but empty in the Referred payload (present at Bind). Is the date available when the MTA quote document is produced?','Referred and Bind payloads','DC-BX-82'),
 ('SQ-13','<b><code>TotalLastYearPremium</code> position.</b> The XSD and the valid invitation example put it after <code>TotalAnnualPremium</code>; both renewal templates put it before <code>AnnualPremium</code>. Confirm the XSD order is the one the consumer needs (the template fix is already proposed).','XSD, example, templates','DC-BX-87'),
 ('SQ-14','<b>Renewal schedule example.</b> <code>Doc_Renewal_Schedule.xml</code> fails the shared renewal XSD: <code>PremiumAmount</code> is unexpected, <code>RenewalDate</code> sits right after <code>EffectiveFromDate</code>, and <code>Excess</code> holds plain amounts where the XSD requires <code>PreviousInformation</code> and <code>UpdatedInformation</code>. One XSD serves both the invitation and the schedule. Which structure is right for the renewal schedule?','XSD validation of the example and of the <code>-wodv</code> render','—'),
 ('SQ-15','<b><code>ClauseStatus</code> on the renewal schedule.</b> The DeltaView invitation prints Current, Added and Removed per clause; the without-DeltaView invitation prints <code>Current</code> for every clause (the value is fixed in the template, no previous-term comparison); the renewal schedule prints no status. Which does each document need?','template difference','DC-BX-90'),
 ('SQ-16','<b>Clause title and code characters.</b> Can a clause library title or code contain <code>&amp;</code> or <code>&lt;</code>? Premises-level titles in the invitation are not escaped.','rendered test','DC-BX-86'),
 ('SQ-17','<b><code>QuoteReferenceNumber</code> in the MTA quote.</b> The LB MTA quote writes both <code>AgreementReferenceNumber</code> and <code>QuoteReferenceNumber</code>; the MTA XSD does not define <code>QuoteReferenceNumber</code> (the Quote XSD does). The BX MTA quote writes <code>AgreementReferenceNumber</code> only. Which does the MTA quote contract want?','XSD, templates','DC-X-12'),
 ('SQ-18','<b>Policy identifier on the D&amp;O policy schedules.</b> The agreed D&amp;O MTA and NB policy examples carry <code>AgreementReferenceNumber</code> and no <code>PolicyNumber</code>. The deployed LB templates (1.0.0.1) put the quote reference in <code>AgreementReferenceNumber</code>; the earlier 1.0.0.5 MTA fix put the policy number there; the BX policy schedules write <code>PolicyNumber</code>. Which identifier belongs in which element on a policy schedule?','examples, templates, payload','DC-LB-54'),
 ('SQ-19','<b>Which XSD set do the LB templates use?</b> Working reading: the <code>_DT</code> set, as for BX (the LB templates and the D&amp;O examples write <code>HasAmountAssociated</code>, which only the DT XSDs define). Confirm, or supply a separate D&amp;O XSD.','templates, examples','programme reference v10 §17.5'),
]
# ---------------------------------------------------------------- fixes
FIXES = [
 ('F1',['DC-BX-70','DC-LB-58'],'Escape the <code>PostTown</code> value: <code>| default:"NA" | escape</code>.','None for normal values. A city with <code>&amp;</code> or <code>&lt;</code> now gives well-formed output.',['bx-mtap','bx-nbp','lb-mtap']),
 ('F2',['DC-BX-76','DC-LB-62'],'Add defaults to <code>DayOneUpliftPercentage</code> (<code>0</code>), Terrorism <code>HasInsured</code> and <code>HasBreach</code> (<code>"No"</code>).','Values change only when the source is missing (empty becomes the default).',['bx-mtap','bx-nbp','bx-nbq','lb-mtap']),
 ('F3',['DC-BX-80','DC-LB-57'],'Default <code>Yes</code>/<code>No</code> elements to <code>"No"</code> instead of <code>0</code> or <code>NA</code>.','Values change only when the source is missing (an invalid value becomes <code>No</code>).',['bx-mtaq','bx-nbq','bx-inv','bx-invw','lb-mtap','lb-mtaq','lb-nbp','lb-nbq']),
 ('F4',['DC-BX-77'],'Remove the spaces inside element values.','Whitespace only.',['bx-mtap','bx-mtaq','bx-nbp','bx-nbq','bx-inv','bx-invw','bx-rns']),
 ('F5',['DC-BX-86'],'Add <code>| escape</code> to the premises clause code and title, and to the excess amounts.','None for normal values; a title with <code>&amp;</code> now gives well-formed output.',['bx-inv','bx-invw','bx-rns']),
 ('F6',['DC-BX-87','DC-BX-88'],'Move <code>TotalLastYearPremium</code> after <code>TotalAnnualPremium</code>; order <code>default</code> before <code>escape</code>.','Structure changes: one element moves to the XSD position. Confirm with SQ-13.',['bx-inv','bx-invw','bx-rns']),
 ('F7',['DC-LB-55'],'Write each value element on one line, with the same expression.','None: output is identical at syntax level 22; at level 20 it fixes the padding (proven).',['lb-mtap','lb-mtaq','lb-nbp','lb-nbq']),
 ('F8',['DC-LB-56'],'Append <code>.00</code> only when the excess amount has no decimal point.','None for valid values (<code>5000.00</code> stays); <code>1000.50</code> no longer becomes <code>1000.50.00</code>; blank becomes <code>0.00</code>.',['lb-mtap','lb-mtaq','lb-nbp','lb-nbq']),
]
HELD = [  # id list, reason, owner
 (['DC-LB-54'],'Policy identifier on the LB policy schedules','Docs &amp; Comms and BA: SQ-18'),
 (['DC-BX-71','DC-LB-60'],'Convictions count arithmetic','Developer and BA: choose the replacement; depends on the host syntax level'),
 (['DC-BX-72','DC-LB-59'],'Make validation test the values','BA approval: <code>Status</code> can become <code>error</code>'),
 (['DC-BX-73','DC-BX-89'],'Premise address default and index model','Integration owner: SQ index question'),
 (['DC-BX-74'],'Assign <code>| size</code> before testing','Run host test 5 first'),
 (['DC-BX-79','DC-BX-85'],'GetEndorsements shape and the clause arrays at root','Integration owner'),
 (['DC-BX-81','DC-LB-67'],'Header element order','Docs &amp; Comms: SQ-2'),
 (['DC-BX-82'],'Empty mandatory <code>RenewalDate</code> at MTA-quote stage','Docs &amp; Comms and integration: SQ-12'),
 (['DC-BX-83','DC-BX-84','DC-LB-63'],'Defaults for percentages and text elements','BA'),
 (['DC-BX-78','DC-LB-61','DC-LB-64'],'Blank trade, case-sensitive gates, missing litigation element','BA'),
]
# ---------------------------------------------------------------- drift register
DRIFT = [
 ('DC-X-01','policy identifier on policy schedules','BX policy schedules write <code>PolicyNumber</code>; the LB policy schedules write the quote reference in <code>AgreementReferenceNumber</code> and no policy number','DRIFT','High','Align LB to the identifier Docs &amp; Comms confirms (SQ-18); DC-LB-54',['NB','MTA']),
 ('DC-X-02','value-element layout','BX writes every value on one line; LB writes 252 values over three lines each, which only trims correctly at syntax level 22. BX output is identical at both levels','DRIFT','High','Align LB to the BX layout (fix F7, applied in the proposed versions); DC-LB-55',['NB','MTA']),
 ('DC-X-03','<code>Yes</code>/<code>No</code> defaults','Both products default <code>Yes</code>/<code>No</code> elements to <code>0</code> or <code>NA</code> in places: BX 7 defaults in 4 templates, LB 13 in 4 templates. The LB count is higher because LB asks more <code>Yes</code>/<code>No</code> questions','SHARED-ISSUE','Medium','Fix both products (F3); DC-BX-80, DC-LB-57',['NB','MTA','RN']),
 ('DC-X-04','customer or premises <code>PostTown</code> escape','The policy templates carry the unescaped <code>PostTown</code> (BX MTA policy, BX NB policy, LB MTA policy); the quote templates and the LB NB templates are correct','ONE-SIDED-FIX','High','Copy the quote form to the policy templates (F1); DC-BX-70, DC-LB-58',['NB','MTA']),
 ('DC-X-05','defaults the quote already has','BX MTA policy lacks three defaults that the quote and NB templates have; LB MTA policy lacks the <code>HasBreach</code> default the LB MTA quote has','ONE-SIDED-FIX','Medium','Copy to the policy templates (F2); DC-BX-76, DC-LB-62',['NB','MTA']),
 ('DC-X-06','excess amount handling','BX writes numeric amounts with a numeric default; LB writes money strings and appends <code>.00</code>','EXPECTED','—','Product data differs. The LB append defect is DC-LB-56',['NB','MTA']),
 ('DC-X-07','convictions loop','Same arithmetic on <code>CountConvictions</code> in all eleven templates','SHARED-ISSUE','Medium','DC-BX-71, DC-LB-60',['NB','MTA','RN']),
 ('DC-X-08','clause validation','Same validation that tests field names in the eight templates that read clauses','SHARED-ISSUE','Medium','DC-BX-72, DC-LB-59',['NB','MTA']),
 ('DC-X-09','premises and index model','BX has premises logic; the LB 1.0.0.1 files have none (zero hits). LB has no locations (D20)','EXPECTED','—','Nothing to classify as dead code in these four files',['NB','MTA']),
 ('DC-X-10','GetEndorsements input','BX reads <code>topLevel</code> and the premises groups; LB reads <code>topLevel</code> only. Both need the host to add <code>externalAPIName</code>; BX also needs the premises groups reshaped','EXPECTED','—','DC-BX-79 covers the BX-only part',['NB','MTA']),
 ('DC-X-11','broker number and name','Different source fields and defaults across templates and products (see mapping flags)','DRIFT','Low','Flag only; BA to confirm (D13)',['NB','MTA']),
 ('DC-X-12','MTA quote reference elements','BX MTA quote writes <code>AgreementReferenceNumber</code>; LB MTA quote also writes <code>QuoteReferenceNumber</code>, which the MTA XSD does not define','DRIFT','Low','Docs &amp; Comms: SQ-17',['MTA']),
 ('DC-X-13','header element order','BX MTA and NB policy templates and the LB MTA policy template write header elements out of XSD sequence; the quote templates follow it','ONE-SIDED-FIX','Medium','Re-order after SQ-2; DC-BX-81, DC-LB-67',['NB','MTA']),
 ('DC-X-15','wall construction percentage source','The MTA and NB templates and the renewal schedule read <code>WallConstructionTypePercentage_n</code> (the dictionary name; absent from current payloads when blank); the two renewal invitation templates read the <code>_def</code> helper (0.0 when blank). Only the second avoids an empty <code>Percentage</code>','DRIFT','Medium','Align the five to the invitation form once the owner confirms which field the host supplies; DC-BX-83',['NB','MTA','RN']),
 ('DC-X-14','gate case handling','BX lower-cases the answers before testing; LB has four exact-case gates per file','DRIFT','Low','Align LB to BX; DC-LB-61',['NB','MTA']),
]

DRIFT.sort(key=lambda x:x[0])
~~~~

### `build_reports.py`

~~~~python
# -*- coding: utf-8 -*-
import re,html,json,difflib,os,collections,sys
sys.path.insert(0,'/home/claude')
from report_data import *
SRC='/mnt/project/'; PRO='/home/claude/proposed/'; OUT='/mnt/user-data/outputs/'
VER='v1.1_251126'; DATE='25.11.2026'
TEMPLATE=open('/mnt/skills/plugins/code-report-builder/assets/template.html',encoding='utf-8').read()
AUDIT_CSS='''
:root{ --sev-hi-bg:#fbe3e3; --sev-hi-ink:#8a1111; }
@media (prefers-color-scheme: dark){ :root{ --sev-hi-bg:#3d1515; --sev-hi-ink:#ffb4b4; } }
.sev{display:inline-block;border-radius:4px;padding:0 7px;font-size:.8rem;font-weight:650;white-space:nowrap;border:1px solid transparent}
.sev-hi{background:var(--sev-hi-bg);color:var(--sev-hi-ink);border-color:var(--sev-hi-ink)}
.sev-med{background:var(--warn-bg);color:var(--warn-ink);border-color:var(--warn-rule)}
.sev-low{background:var(--none-bg);color:var(--muted);border-color:var(--rule)}
.cls{display:inline-block;border-radius:4px;padding:0 6px;font-size:.76rem;font-weight:600;white-space:nowrap;border:1px solid var(--rule);color:var(--muted)}
.cls-ok{color:var(--muted)} .cls-warn{background:var(--warn-bg);color:var(--warn-ink);border-color:var(--warn-rule)}
.cls-issue{color:var(--accent);border-color:var(--accent)} .cls-val{border-style:dashed;color:var(--muted)}
.was{font-size:.78rem;color:var(--muted);display:block}
.prod{display:inline-block;font:600 .78rem var(--mono);border:1px solid var(--rule);border-radius:3px;padding:0 5px;margin-right:6px;color:var(--ink)}
table.fm{border-collapse:collapse;width:100%;background:var(--panel);border:1px solid var(--rule);font-size:.88rem}
table.fm th,table.fm td{padding:6px 10px;border-bottom:1px solid var(--rule);border-right:1px solid var(--rule);vertical-align:top;text-align:left}
table.fm th{background:var(--bg);color:var(--muted);font-weight:600}
table.fm td.same{color:var(--muted)} table.fm td.diff{background:var(--warn-bg);color:var(--warn-ink)} table.fm td.na{color:var(--muted);font-style:italic}
p.regsum{font-weight:600;max-width:100ch}
.jump{margin:6px 0 0;font-size:.9rem} .jump a{margin-right:14px}
.action{background:var(--accent-bg);border:1px solid var(--accent);border-radius:6px;padding:10px 14px;margin:12px 0;max-width:100ch}
table.t td.resp{min-width:120px;color:var(--muted);font-style:italic}
tr.fold td.static{color:var(--muted);font-size:12px;font-family:var(--sans)}
'''
e=lambda s: html.escape(s,quote=False)
SEVC={'High':'sev sev-hi','Medium':'sev sev-med','Low':'sev sev-low'}
CLSC={'ALIGNED':'cls cls-ok','EXPECTED':'cls cls-ok','DRIFT':'cls cls-warn','ONE-SIDED-FIX':'cls cls-warn','BASELINE-ISSUE':'cls cls-issue','SHARED-ISSUE':'cls cls-issue','DEFECT':'cls cls-issue','VALIDATE':'cls cls-val'}
sev=lambda s:f'<span class="{SEVC.get(s,"sev sev-low")}">{s}</span>' if s!='—' else '—'
clsb=lambda c:f'<span class="{CLSC[c]}">{c}</span>'
def spacer(): return '<p class="spacer" aria-hidden="true">&nbsp;</p>\n'
def section(id,title,inner): return spacer()+f'<section class="sec" id="{id}">\n<h2>{title}</h2>\n{inner}\n</section>\n'
def table(heads,rows,cls='t'):
    th=''.join(f'<th>{h}</th>' for h in heads)
    return f'<div class="scroll"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>\n'+'\n'.join(rows)+'\n</tbody></table></div>'
def tr(cells): return '<tr>'+''.join(c if c.startswith('<td') else f'<td>{c}</td>' for c in cells)+'</tr>'
def docinfo(doc,author,purpose,aud,status,ver):
    r=[('Document',doc),('Author',author),('Purpose',purpose),('Audience',aud),('Status',status),('Version/Date',ver)]
    return '<table class="docinfo">'+''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in r)+'</table>'
def stats(cards): return '<div class="stats">'+''.join(f'<div class="stat"><b>{b}</b><span>{s}</span></div>' for b,s in cards)+'</div>'
def note(t): return f'<div class="note">{t}</div>'
PK=lambda k:T[k][0]
def short(k): return T[k][1]
# ------------------------------------------------------------------ diff machinery
def rdlines(path):
    import os
    if not os.path.exists(path): path='/mnt/user-data/uploads/'+os.path.basename(path)
    return open(path,'rb').read().decode('utf-8').split('\n')
TAGDESC={'F1':'Escape the PostTown value','F2':'Add defaults to required elements','F3':'Yes/No elements default to No','F4':'Remove spaces inside element values','F5':'Escape clause code and title and excess amounts','F6':'TotalLastYearPremium after TotalAnnualPremium; default before escape','F7':'Write the value on one line','F8':'Append .00 only when the amount has no decimal point','HDR':'Version header (next version)'}
def tag_hunk(old,new,i1):
    text=' '.join(old+new)
    if i1<10 and re.search(r'Version:|Description:|Last Modified:',text): return 'HDR'
    if 'PostTown' in text: return 'F1'
    if 'TotalLastYearPremium' in text: return 'F6'
    if re.search(r'PreviousInformation|UpdatedInformation|CurrentPremisesClausesClause|PreviousPremisesClausesClause|<TheftAndDamage>|<OtherClaim>',text): return 'F5'
    if "'.00'" in text or '_xs' in text: return 'F8'
    if re.search(r'HasAmendmends|<Legislation>|<WelfareLegislation>|<HasClaims>|IsOperatingInHighRiskSector|ChangesMadeToMembers',text): return 'F3'
    if re.search(r'DayOneUplift|TerrorismCoverRequired|<HasBreach>',text): return 'F2'
    if re.sub(r'\s+','',' '.join(old))==re.sub(r'\s+','',' '.join(new)) and not re.search(r'\{\{-|-\}\}',' '.join(old)): return 'F4'
    if any(x.strip().startswith('<') and '{{' not in x for x in old) and len(old)>1: return 'F7'
    return 'OTHER'
HUNKS={}
def build_hunks():
    for k,(prop,ver) in PROPOSED.items():
        a=rdlines(SRC+T[k][2]); b=rdlines(PRO+prop)
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False); items=[]
        for tg,i1,i2,j1,j2 in sm.get_opcodes():
            if tg=='equal': continue
            items.append(dict(i1=i1,i2=i2,j1=j1,j2=j2,tag=tag_hunk(a[i1:i2],b[j1:j2],i1)))
        merged=[]
        for it in items:
            if merged and merged[-1]['tag']==it['tag'] and it['i1']-merged[-1]['i2']<=8 and it['tag'] in ('F6',):
                m=merged[-1]; m['i2']=it['i2']; m['j2']=it['j2']
            else: merged.append(dict(it))
        HUNKS[k]=dict(old=a,new=b,hunks=merged)
build_hunks()
def side_by_side(k,h,badge,desc,ctx=3):
    a,b=HUNKS[k]['old'],HUNKS[k]['new']
    a0=max(0,h['i1']-ctx); a1=min(len(a),h['i2']+ctx); b0=max(0,h['j1']-ctx); b1=min(len(b),h['j2']+ctx)
    ro,rn=a[a0:a1],b[b0:b1]; sm=difflib.SequenceMatcher(None,ro,rn,autojunk=False)
    rows=[]; seen_o=[]; seen_n=[]
    cell=lambda ln,txt,cl:(f'<td class="ln">{ln}</td><td class="code {cl}">{e(txt)}</td>' if ln is not None else '<td class="ln"></td><td class="code none"></td>')
    if a0>0: rows.append(f'<tr class="fold"><td colspan="4" class="static">… {a0} unchanged lines folded (full files are supplied) …</td></tr>')
    for tg,i1,i2,j1,j2 in sm.get_opcodes():
        if tg=='equal':
            for x,y in zip(range(i1,i2),range(j1,j2)):
                rows.append('<tr>'+cell(a0+x+1,ro[x],'')+cell(b0+y+1,rn[y],'')+'</tr>'); seen_o.append(ro[x]); seen_n.append(rn[y])
        else:
            n=max(i2-i1,j2-j1)
            for t in range(n):
                L=ro[i1+t] if i1+t<i2 else None; R=rn[j1+t] if j1+t<j2 else None
                lc=cell(a0+i1+t+1,L,'del') if L is not None else cell(None,'','none'); rc=cell(b0+j1+t+1,R,'add') if R is not None else cell(None,'','none')
                rows.append('<tr>'+lc+rc+'</tr>')
                if L is not None: seen_o.append(L)
                if R is not None: seen_n.append(R)
    assert seen_o==ro and seen_n==rn,'diff integrity'
    if a1<len(a): rows.append(f'<tr class="fold"><td colspan="4" class="static">… {len(a)-a1} unchanged lines folded …</td></tr>')
    hd=(f'<tr class="hunk"><td colspan="4"><span class="badge">{badge}</span><span class="htext">{e(desc)}</span>'
        f'<span class="rng">old {h["i1"]+1}–{h["i2"]} → new {h["j1"]+1}–{h["j2"]}</span></td></tr>')
    return '<div class="scroll"><table class="diff"><colgroup><col class="cn"><col><col class="cn"><col></colgroup>'+hd+''.join(rows)+'</table></div>'
# ------------------------------------------------------------------ shared builders
ORDER=['bx-mtap','bx-mtaq','bx-nbp','bx-nbq','bx-inv','bx-invw','bx-rns','lb-mtap','lb-mtaq','lb-nbp','lb-nbq']
VER_JSON=json.load(open('/home/claude/verification.json'))
FIXLOG=json.load(open(PRO+'fix_log.json'))
KEYOF={('BX',T[k][1]):k for k in T if T[k][0]=='BX'}; KEYOF.update({('LB','dao_'+T[k][1]):k for k in T if T[k][0]=='LB'})
def vkey(tname):
    if tname.startswith('dao_'): return KEYOF[('LB',tname)]
    return KEYOF[('BX',tname)]
def findings_for(rep,prod=None):
    out=[v for v in FIND.values() if rep in v['where'] and (prod is None or v['id'].startswith('DC-'+prod))]
    order={'High':0,'Medium':1,'Low':2}
    return sorted(out,key=lambda v:(order[v['sev']],v['id']))
def reg_rows(rep,items):
    rows=[]
    for v in items:
        where='<br>'.join(f'<code>{short(k)}</code> : {ln}' for k,ln in v['where'][rep])
        was=f'<span class="was">was {v["was"]}</span>' if v['was'] else ''
        rows.append(tr([f'<span class="badge">{v["id"]}</span>{was}',where,v['text'],sev(v['sev']),clsb(v['cls']),v['host'],v['ev'],v['status']]))
    return rows
REGHEAD=['ID','Template : lines','Finding','Severity','Class','Host','Evidence','Status']
def regsum(items):
    n=len(items); hi=[v for v in items if v['sev']=='High']
    lead=re.sub(r'<[^>]+>','',hi[0]['text'].split('</b>')[0]) if hi else ''
    return f'<p class="regsum">{n} findings, {len(hi)} High. {lead}</p>'
def register(rep,prod):
    items=findings_for(rep,prod)
    return regsum(items)+table(REGHEAD,reg_rows(rep,items)),items
def mapflags(rep):
    rows=MAPFLAGS.get(rep,[])
    if not rep=='RN' and not rows: return ''
    if rep=='RN': return '<h3>Mapping flags (no severity)</h3>'+table(['Attribute','BX','LB','Note'],[tr(list(r)) for r in rows])
    return '<h3>Mapping flags (no severity)</h3>'+table(['Attribute','BX','LB','Note'],[tr(list(r)) for r in rows])
def sq_section(nums,rep_label):
    rows=[tr([f'<span class="badge">{n}</span>',q,ev,refs,'<td class="resp">Already resolved / Known (to-do) / Intentional / Genuine gap</td>']) for n,q,ev,refs in SQ if int(n.split('-')[1]) in nums]
    intro=(f'<div class="action"><b>Action for the Docs &amp; Comms team.</b> These are questions about the XSDs and the agreed example outputs, not template defects: where an XSD and the agreed contract disagree, the schema owner decides which is right. '
           f'Please answer each item below with one of the response codes and say which document is current. The {len(rows)} items for {rep_label} are listed here; the full list (SQ-1 to SQ-19) is in the summary overview.</div>')
    return intro+table(['#','Question or issue','Evidence','Related findings','Docs &amp; Comms response'],rows)
def drift_section(rep,matrix,pairs):
    items=[d for d in DRIFT if rep in d[6]]
    pair_rows=[tr([f'<code>{b}</code>',f'<code>{l}</code>',v,fam,'mixed',str(sum(1 for d in items if d[3] in ('DRIFT','ONE-SIDED-FIX')))]) for b,l,v,fam in pairs]
    reg=[tr([f'<span class="badge">{d[0]}</span>',d[1][0].upper()+d[1][1:],d[2],clsb(d[3]),sev(d[4]),d[5]]) for d in items]
    out='<h3>(a) Pair summary</h3>'+table(['BX file','LB file','Versions BX / LB','Family','Verdict','Drift items'],pair_rows)
    out+='<h3>(b) Drift register</h3><p class="small">ALIGNED items and product-specific content (D&amp;O covers against computer covers) are not listed row by row. Drift is judged against BX as the baseline.</p>'
    out+=table(['ID','Topic','Difference','Class','Severity','Recommendation'],reg)
    out+='<h3>(c) Feature matrix</h3><p class="small">Rewrite pairs: no line diff, because it would be meaningless. One row per behaviour that matters for correctness.</p>'+matrix
    return out
def fm(cols,rows):
    head='<th>Behaviour</th>'+''.join(f'<th><span class="prod">{p}</span>{n}</th>' for p,n in cols)+'<th>IDs</th>'
    body=''
    for r in rows:
        cells=''
        for c in r[1:-1]:
            if isinstance(c,tuple): cells+=f'<td class="{c[0]}">{c[1]}</td>'
            else: cells+=f'<td class="same">{c}</td>'
        body+=f'<tr><th>{r[0]}</th>{cells}<td>{r[-1]}</td></tr>'
    return f'<div class="scroll"><table class="fm"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'
def validation(rep,keys):
    rows=[]
    for r in VER_JSON:
        k=vkey(r['template'])
        if k not in keys: continue
        a,b=r['20'],r['22']
        f=lambda x:'—' if x is None else str(x)
        if a['only_released']==-1:
            res='Released output <b>not well-formed</b>; proposed output well-formed'
            xs=f'proposed {f(a["xsd_after"])}'; xs2=f'proposed {f(b["xsd_after"])}'
        else:
            ch=', '.join(sorted(set(x for x in b['changed'] if x))) or 'none (whitespace only)'
            if b['reordered_parents']: ch=(ch+'; ' if ch!='none (whitespace only)' else '')+'one element moved'
            res=f'Elements that differ: {ch}'
            xs=f'{f(a["xsd_before"])} → {f(a["xsd_after"])}'; xs2=f'{f(b["xsd_before"])} → {f(b["xsd_after"])}'
        cs=r['case']
        if 'natural NB GetPolicy' in cs or 'G8WMYD' in cs: real='real payload'
        elif cs.startswith('base: synthetic NB state'): real='synthetic NB state, LB payload'
        elif cs.startswith('base: synthetic NB'): real='synthetic NB payload, real endorsements'
        elif cs.startswith('base: Bind') or cs.startswith('base: Referred'): real='real payload, real endorsements'
        elif cs.startswith('base: LB MTA'): real='real LB payload (redacted copy), stub endorsements'
        else: real='base case with one value changed'
        rows.append(tr([f'<code>{short(k)}</code> ({PK(k)})',e(r['case']),real,res,xs,xs2]))
    return table(['Template','Case','Data','Released against proposed (element by element, timestamps masked)','XSD errors, level 20','XSD errors, level 22'],rows)
def fixes_section(rep,keys):
    rows=[]; blocks=''
    for fid,fids,change,risk,fkeys in FIXES:
        ks=[k for k in fkeys if k in keys]
        if not ks: continue
        ids=[i for i in fids if rep in FIND[i]['where']]
        files='<br>'.join(f'<code>{PROPOSED[k][0]}</code>' for k in ks)
        tgt='<br>'.join(f'<span class="prod">{PK(k)}</span>{short(k)} {T[k][3]} → {PROPOSED[k][1]}' for k in ks)
        rows.append(tr([f'<span class="badge">{fid}</span>',', '.join(ids),change,risk,tgt,files]))
    out=table(['Fix','Findings','Change','Risk of output change','Target (next version)','Proposed file'],rows)
    held=[]
    for ids,what,owner in HELD:
        ii=[i for i in ids if i in FIND and rep in FIND[i]['where']]
        if ii: held.append(tr([', '.join(ii),what,owner]))
    out+='<h3>Recommended, not applied in the proposed versions</h3><p class="small">Each needs an answer or an approval first. They are findings with a fix direction in the registers above.</p>'+table(['Findings','What','Needs'],held)
    return out
def sbs_section(rep,keys):
    out=('<div class="note"><b>Reading this section.</b> Left is the released version, right is the proposed next version. Where the same defect and the same fix repeat across files, one worked example is shown and the other affected files are listed beneath it (programme standard from W2b). '
         'Only the lines around each change are shown and the rest are folded; both sides are reproduced exactly from the files. The full proposed files are supplied with this report. No performance effect is measured here; see the performance round.</div>')
    out+='<div class="bar"><span class="legend"><span class="l-del">Released (left)</span><span class="l-add">Proposed (right)</span></span></div>'
    ks=[k for k in ORDER if k in keys]
    first=True
    for tagid in ['HDR','F1','F2','F3','F4','F5','F6','F7','F8']:
        have=[(k,h) for k in ks for h in HUNKS[k]['hunks'] if h['tag']==tagid]
        if not have: continue
        k,h=have[0]
        fid=tagid
        desc=TAGDESC[tagid]
        fx=[f for f in FIXES if f[0]==tagid]
        ids=', '.join(i for i in (fx[0][1] if fx else []) if rep in FIND[i]['where']) if fx else ''
        title=f'<h3>{(tagid+": "+desc) if tagid!="HDR" else desc}'+(f' <span class="small">({ids})</span>' if ids else '')+'</h3>'
        out+=title
        out+=f'<p class="small">Worked example: <code>{short(k)}</code> ({PK(k)}), {T[k][3]} → {PROPOSED[k][1]}.</p>'
        out+=side_by_side(k,h,tagid if tagid!='HDR' else 'Header',desc)
        others=[]
        if tagid=='HDR': ks_o=[]
        else: ks_o=ks
        for k2 in ks_o:
            hs=[x for x in HUNKS[k2]['hunks'] if x['tag']==tagid]
            if tagid=='F7': n=FIXLOG['_collapsed'][T[k2][2].replace('dao_','').replace('-transform-request.liquid','')] if T[k2][0]=='LB' else 0
            else: n=len(hs)
            if (k2,)!=(k,) and n:
                lines=', '.join(str(x['i1']+1) for x in hs[:12])+(' …' if len(hs)>12 else '')
                others.append(f'<li><code>{short(k2)}</code> ({PK(k2)}): {n} change{"s" if n!=1 else ""}, released lines {lines}</li>')
            elif k2==k and tagid=='F7':
                pass
        if tagid=='F7':
            n=FIXLOG['_collapsed'][T[k][2].replace('dao_','').replace('-transform-request.liquid','')]
            out+=f'<p class="small">This one file has {n} value elements written this way; each becomes a single line.</p>'
        elif len([x for x in HUNKS[k]['hunks'] if x['tag']==tagid])>1:
            out+=f'<p class="small">The same file has {len([x for x in HUNKS[k]["hunks"] if x["tag"]==tagid])-1} more change(s) of this kind (released lines {", ".join(str(x["i1"]+1) for x in HUNKS[k]["hunks"] if x["tag"]==tagid and x is not h)}).</p>'
        if tagid=='HDR': out+='<p class="small">Every proposed file gets the same kind of header update: next version number, date, and a description naming the findings fixed.</p>'
        if others: out+='<p class="small"><b>Same defect and fix also in:</b></p><ul class="plain">'+''.join(others)+'</ul>'
    return out
FILES_NOTE='Proposed versions are supplied as <code>*_PROPOSED_*.liquid</code> next to each released name; released files are never edited in place.'
def scope_table(keys):
    rows=[]
    for k in [k for k in ORDER if k in keys]:
        p,sn,fn,v,mod,ln=T[k]; sm,ct=SCOPE_EXTRA[k]
        rows.append(tr([f'<span class="prod">{p}</span>',f'<code>{sn}</code>',v,mod,str(ln),'XML',sm,ct]))
    return table(['Product','Template','Version','Last modified','Lines','Output','Sample(s) used','Contract used'],rows)
EV_TAIL=('Behaviour was checked by rendering locally on DotLiquid built from source (commit <code>e1e721a</code>, 12 Oct 2026, net8.0, invariant culture, Ruby naming) at syntax levels 20 and 22, and by validating the <code>ScheduleDocumentModel</code> of each render against the Confluence XSD copies with libxml2 (version unconfirmed; an error count is a lower bound because libxml2 stops at the first error in a content model). '
          '"Proven (local)" means reproduced on that engine, not on the Function App host. Items marked <b>Verify</b> depend on host settings that are not confirmed. Samples are stub test data; labelled synthetic variants are marked. AI makes mistakes: review before relying on this report.')
EV_HEAD={
 'NB':'<b>Evidence.</b> The BX MTA policy schedule and the LB MTA policy schedule were read in full. The four NB templates were compared line by line against them and against each other after whitespace normalisation (BX NB policy and quote 93.8% identical; LB NB policy and quote 98.1%; BX NB policy and MTA policy 95.7%), and every difference was read; the rest is covered by scripted scans. ',
 'MTA':'<b>Evidence.</b> The BX MTA policy schedule and the LB MTA policy schedule were read in full. Each quote schedule was compared line by line with its policy schedule after whitespace normalisation (BX 97.9% identical, LB 97.5%), and every difference was read; the rest is covered by scripted scans. ',
 'RN':'<b>Evidence.</b> The renewal invitation\'s head, clause comparison and premises blocks were read. The renewal schedule and the without-DeltaView invitation were compared with each other (91.6% identical), with the DeltaView invitation (63% and 70% identical) and with the BX NB and MTA templates, every difference was read, and the rest is covered by scripted scans. ',
 'ALL':'<b>Evidence.</b> The BX MTA policy and LB MTA policy schedules were read in full; every other template was compared line by line with its siblings (sibling pairs are 93.8% to 98.1% identical; the DeltaView renewal invitation is 63% to 70% identical to the other two renewal templates) and every difference was read; the rest is covered by scripted scans. '}
def EVIDENCE_FOR(rep): return EV_HEAD[rep]+EV_TAIL
def decisions(rep_label,extra_samples,not_reviewed,perf):
    li=lambda b,t:f'<li><b>{b}</b> {t}</li>'
    return ('<h3>Decisions before release</h3><ul class="plain">'
     +li('Answer the schema questions.','The Docs &amp; Comms action list above decides several fixes that are held back (header order, policy identifier, indemnity period type).')
     +li('Approve the behaviour changes.','Making clause validation test values means <code>Status</code> can become <code>error</code> (DC-BX-72, DC-LB-59): BA approval.')
     +li('Choose the convictions replacement.','Developer and BA (DC-BX-71, DC-LB-60); it depends on the host syntax level.')
     +'</ul><h3>Limits and what was not changed</h3><ul class="plain">'
     +li('Performance is out of scope for this report.',f'{perf}')
     +li('Host configuration.','The DotLiquid version, syntax level, culture and time zone on the Function App are not confirmed. Findings marked Verify depend on them. The recommended fixes are written to give the same output under any setting where that is possible; the LB single-line fix is proven identical at levels 20 and 22.')
     +li('Samples not available.',extra_samples+' Affected findings are marked VALIDATE.')
     +li('Not reviewed.',not_reviewed)
     +li('XSD error counts.','They are lower bounds, and fixing an early error can reveal later ones already present. Where a count rose after a fix, the released output with the same element order gives the same errors (renewal templates).')
     +'</ul><h3>Host tests still needed (Function App)</h3><ol class="plain">'
     +'<li>Programme reference Section 15, tests 1 to 8.</li>'
     +'<li><code>{{- "No" -}}</code> on its own lines: does the host trim at its compatibility level? (DC-LB-55)</li>'
     +'<li><code>{{ "x" | }}</code>: nameless filter behaviour and whether the value is escaped (DC-BX-70, DC-LB-58)</li>'
     +'<li><code>{{ "2" | minus: 1 }}</code> and <code>{{ "" | minus: 1 }}</code> (DC-BX-71, DC-LB-60)</li>'
     +'<li>The real GetEndorsementContent response passed through the Function App unreshaped (DC-BX-79); and, for renewal, the raw DeltaView response beside the Docs &amp; Comms action input and map name (DC-BX-85, DC-BX-90).</li></ol>')
def method_appendix(extra_rows=''):
    pat=[('P-BREAK (2)','dismissed','Inside the removed-clause loop, after <code>found</code> is set: correct (renewal invitation L265, L384); works on this engine'),
         ('P-DATE (8 to 12 per template)','dismissed','No <code>hh</code>: every time format uses <code>HH</code>; no literal <code>Z</code>'),
         ('P-DEFAULT (55 to 83)','confirmed in part','Re-run against the XSD types for every single-line and multi-line emit: DC-BX-76, 80, 84 and DC-LB-57, 62, 63'),
         ('P-IDX (6 to 10)','confirmed','DC-BX-74 (bare <code>.size</code>)'),
         ('P-NAMING (1 in the BX NB policy and each LB template)','dismissed','No capitalised filter exists; the scanner read field names inside strings and loop variables'),
         ('P-NUMSTR (1 per template)','confirmed','DC-BX-71, DC-LB-60'),
         ('P-VALNAME (2 per BX MTA/NB template, 1 per LB)','confirmed','DC-BX-72, DC-LB-59'),
         ('P-VARINDEX (6 per BX template)','read, no separate finding','Dynamic key lookups for subsidiaries, trades and convictions; the conviction one is DC-BX-71'),
         ('P-XMLESC','confirmed in part','The pack counts differ in definition from the re-derived list (20 unescaped emits in the invitation, 4 in the renewal schedule): DC-BX-70, 86, DC-LB-58'),
         ('P-LB-PREMISES','no hits','No premises or multi-item logic in the four LB 1.0.0.1 files (D20): nothing to classify')]
    ptab=table(['Pattern','Outcome','Notes'],[tr(list(p)) for p in pat])
    key=table(['Code','Meaning'],[tr([clsb('ALIGNED'),'Same apart from expected product mapping']),tr([clsb('EXPECTED'),'Product-specific difference with a reason']),tr([clsb('DRIFT'),'Comparator differs with no product reason']),tr([clsb('ONE-SIDED-FIX'),'Defect fixed in one template, still present in its sibling']),tr([clsb('BASELINE-ISSUE'),'Problem in the baseline itself']),tr([clsb('SHARED-ISSUE'),'Same questionable code in both products']),tr([clsb('DEFECT'),'Problem in the comparator only']),tr([clsb('VALIDATE'),'Cannot be confirmed with the samples available'])])
    return ('<h3>Engine and settings</h3><p>DotLiquid built from source at commit <code>e1e721a</code> (net8.0), invariant culture, Ruby naming, errors not rethrown; syntax levels 20 and 22. XSD validation with libxml2 through <code>lxml</code> on the <code>ScheduleDocumentModel</code> subtree. Local renders are not the Function App host.</p>'
      '<h3>Method notes</h3><ul class="plain"><li><b>XSD validation is calibrated on the agreed examples.</b> An error that the matching example also shows is a schema-versus-contract question for Docs &amp; Comms, not a template defect.</li>'
      '<li><b>Sample choice.</b> Samples were chosen by scripted attribute coverage per template, not by file name (BX MTA payloads cover 72% to 74% of the BX attributes; the LB MTA payload about 50% of the LB attributes). 26 BX attributes (the declaration and conviction occurrence fields) are in no sample and were tested with synthetic values.</li>'
      '<li><b>Data protection.</b> All payloads were pre-flight checked. The LB MTA payload had populated conviction and health-named fields that no in-scope template reads; a working copy without them was used. Conviction fixtures are synthetic placeholders. No personal or sample values appear in this report.</li>'
      '<li><b>Not read line by line:</b> the BX NB, NB quote, MTA quote and renewal schedule bodies, and the LB MTA quote, NB policy and NB quote bodies, were covered by sibling diffs and scripts rather than read top to bottom.</li></ul>'
      '<h3>Classification key</h3>'+key+'<h3>Pattern-scan outcomes</h3>'+ptab+extra_rows)
def files_line(keys,extra=''):
    names=[f'<code>{T[k][2]}</code> ({T[k][3]})' for k in ORDER if k in keys]
    return '<p>'+'; '.join(names)+'.'+extra+' '+FILES_NOTE+'</p>'
CHG={'NB':'Adds DC-X-15 (wall construction percentage source) and the construction mapping flag; the BX default count in DC-X-03 is now 7 in 4 templates (the without-DeltaView renewal invitation was added to the wave). No NB finding changes.',
 'MTA':'Adds DC-X-15 (wall construction percentage source) and the construction mapping flag; the BX default count in DC-X-03 is now 7 in 4 templates (the without-DeltaView renewal invitation was added to the wave). No MTA finding changes.',
 'RN':'Adds the without-DeltaView renewal invitation (1.1.0.0), now reviewed: it extends DC-BX-71, 73, 74, 75, 77, 79, 80, 83, 84, 86, 87 and 92, sharpens DC-BX-83 with the wall percentage evidence, refines DC-BX-90 and SQ-15 (three variants), adds drift item DC-X-15 and one proposed version (1.1.0.1). No new finding ID.',
 'ALL':'Adds the without-DeltaView renewal invitation (1.1.0.0): 11 templates, 11 proposed versions, 15 drift items (new DC-X-15). Finding IDs and counts are unchanged (37): the new template extends existing findings. The wrong-type default count is 20 in 8 templates.'}
def chg(rep): return f'<p class="small"><b>Change log v1.0 to v1.1:</b> {CHG[rep]} Issued as v1.1; v1.0 is superseded.</p>'
def page(title,body):
    t=TEMPLATE.replace('@@TITLE@@',e(html.unescape(title))).replace('@@BODY@@',body).replace('</style>',AUDIT_CSS+'</style>')
    return t
def counts(items):
    c=collections.Counter(v['sev'] for v in items); return c
PERF='158 loop rows in the wave (<code>09-loops.csv</code>) are tagged <code>perf-candidate</code> and carried to the performance round; none is quantified here.'
SAMPLES_GAP=('No real BX NB payload for the multi-premises policy (a labelled synthetic NB payload was built from the Referred MTA payload); no real LB NB payload; no payload or GetEndorsements response with a premise removed (S1: a synthetic list <code>1,3</code> was used); no LB data dictionary; the LB GetEndorsements file is a stub.')
# ------------------------------------------------------------------ report assembly
NB_KEYS=['bx-nbp','bx-nbq','lb-nbp','lb-nbq']; MTA_KEYS=['bx-mtap','bx-mtaq','lb-mtap','lb-mtaq']; RN_KEYS=['bx-inv','bx-invw','bx-rns']
def header_block(doc,purpose,aud):
    return docinfo(doc,'Jeff Watson — Allianz UK',purpose,aud,f'Draft — {DATE}. For review. Findings are provisional: local-engine evidence only, host behaviour unconfirmed. AI makes mistakes.',VER)
def jump(ids): return '<p class="jump">'+''.join(f'<a href="#{i}">{t}</a>' for i,t in ids)+'</p>'
def build_type(rep,label,keys,title,sub,purpose,aud,fname,matrix_cols=None,matrix_rows=None,pairs=None,sq_nums=None,not_reviewed='',plain=''):
    bx,bxi=register(rep,'BX')
    two=any(k.startswith('lb') for k in keys)
    lb,lbi=register(rep,'LB') if two else ('',[])
    items=bxi+lbi; c=counts(items)
    hi=c['High']
    drifts=[d for d in DRIFT if rep in d[6]]; nd=sum(1 for d in drifts if d[3] in('DRIFT','ONE-SIDED-FIX')); nos=sum(1 for d in drifts if d[3]=='ONE-SIDED-FIX')
    nval=sum(1 for v in items if v['cls']=='VALIDATE')
    cards=[(f'{len(keys)} templates',f'{"BX "+str(sum(1 for k in keys if k.startswith("bx")))+" · LB "+str(sum(1 for k in keys if k.startswith("lb"))) if two else "BX only"}'),
           (f'{len(items)} findings',f'{c["High"]} High · {c["Medium"]} Medium · {c["Low"]} Low (provisional)')]
    if two: cards+=[(f'{nd} drift items',f'{nos} are one-sided fixes (fixed in one template, still present in its sibling)')]
    cards+=[(f'{len(sq_nums)} schema questions','for the Docs &amp; Comms team (action)'),(f'{nval} to validate','need a sample, a host test or an owner answer')]
    body=f'<h1>{title}</h1><p class="sub">{sub}</p>'
    body+=header_block(title,purpose,aud)
    nav=[('plain','In plain terms'),('scope','Scope'),('bx','BX review')]
    if two: nav+=[('lb','LB review'),('drift','Drift')]
    nav+=[('schema','Schema questions (D&amp;C action)'),('validation','Validation'),('fixes','Fixes'),('sbs','Side by side'),('decisions','Decisions and limits'),('appendix','Appendix')]
    body+=jump(nav)+stats(cards)+note(EVIDENCE_FOR(rep))+chg(rep)
    body+=section('plain','In plain terms',f'<p>{plain}</p>')
    body+=section('scope','Scope',scope_table(keys)+('<p class="small">Also in the wave and not in this report: see the summary overview.</p>'))
    body+=section('bx','BX review',bx+mapflags(rep) if rep!='RN' else bx+mapflags(rep))
    if two:
        body+=section('lb','LB review',lb)
        body+=section('drift','Drift: BX baseline against LB',drift_section(rep,fm(matrix_cols,matrix_rows),pairs))
    body+=section('schema','Schema open questions / issues',sq_section(sq_nums,label))
    body+=section('validation','Validation',validation(rep,keys)+'<p class="small">"Identical" means the same elements and values, ignoring whitespace and server timestamps. At level 20 the released LB values carry newlines and tabs; that padding is what the level-20 XSD errors count, which is why the elements compare equal while the error counts fall. Extra checks: for all four LB templates the proposed output at level 20 equals the released output at level 22 and the proposed output at level 22 (normalised text); the released output differs between levels. 16 targeted LB default cases (4 per template, behind gates the samples do not reach): XSD errors fall in 11 and stay equal in 5 (the equal ones leave the held header-order or reference-element errors); none rise.</p>' if two else validation(rep,keys))
    body+=section('fixes','Fix recommendations',fixes_section(rep,keys))
    body+=section('sbs','Side by side',sbs_section(rep,keys))
    body+=section('decisions','Decisions and limits',decisions(label,SAMPLES_GAP,not_reviewed,PERF))
    body+=section('appendix','Appendix: method',method_appendix())
    body+=spacer()+'<section class="sec" id="files"><h2>Files</h2>'+files_line(keys)+'</section>'
    open(OUT+fname,'w',encoding='utf-8').write(page(title,body))
    return dict(items=items,c=c,nd=nd,nos=nos,nval=nval,fname=fname,title=title)
# ------------------------------------------------------------------ matrices
D=lambda t:('diff',t); N=lambda t:('na',t)
MTA_ROWS=[
 ('Identifier on the schedule','<code>PolicyNumber</code>','<code>AgreementReferenceNumber</code> (quote ref) and <code>PolicyNumber</code>',D('<code>AgreementReferenceNumber</code> = quote ref; no <code>PolicyNumber</code>'),D('<code>AgreementReferenceNumber</code> and <code>QuoteReferenceNumber</code> (not in the MTA XSD)'),'DC-X-01, DC-X-12, DC-LB-54, SQ-17, SQ-18'),
 ('Header order against the XSD',D('out of sequence'),'XSD order',D('empty <code>ProcessingBranch</code> out of sequence'),D('<code>QuoteReferenceNumber</code> not in the XSD'),'DC-X-13, SQ-2'),
 ('Value-element layout','one line per value','one line per value',D('over three lines, 49 values'),D('over three lines, 48 values'),'DC-X-02, DC-LB-55'),
 ('City escaped in <code>PostTown</code>',D('no'),'yes',D('no'),'yes','DC-X-04, DC-BX-70, DC-LB-58'),
 ('Required defaults',D('3 missing'),'present',D('<code>HasBreach</code> missing'),'present','DC-X-05, DC-BX-76, DC-LB-62'),
 ('<code>Yes</code>/<code>No</code> default types','correct',D('1 wrong (<code>HasAmendmends</code>)'),D('2 wrong'),D('3 wrong'),'DC-X-03, DC-BX-80, DC-LB-57'),
 ('Excess amounts','numeric default','numeric default',D('money text, <code>.00</code> appended'),D('money text, <code>.00</code> appended'),'DC-X-06, DC-LB-56'),
 ('Premises and clauses','premises lookup; clause block twice','premises lookup; clause block twice',N('no premises; policy clauses only (EXPECTED)'),N('no premises; policy clauses only (EXPECTED)'),'DC-X-09, DC-X-10'),
 ('Clause validation checks values','No: tests names','No: tests names','No: tests names','No: tests names','DC-X-08'),
 ('Convictions loop','same arithmetic','same arithmetic','same arithmetic','same arithmetic','DC-X-07'),
 ('Gate case handling','lower-cased','lower-cased',D('4 exact-case gates'),D('4 exact-case gates'),'DC-X-14, DC-LB-61'),
 ('Broker number and name','<code>IN_Sparta_AccountNumber</code>, default 0','<code>IN_Sparta_AccountNumber</code>, default 0','<code>BrokerAccountNumber</code>, default "NA"',D('<code>BrokerAccountNumber</code>, default 0'),'DC-X-11'),
 ('Elements in policy only','<code>ProductCode</code>, <code>ProcessingBranch</code>',D('quote omits them'),'litigation element',D('quote omits the litigation element'),'SQ-11, DC-LB-64'),
 ('Product-specific sections','computer covers','computer covers',N('D&amp;O covers (EXPECTED)'),N('D&amp;O covers (EXPECTED)'),'—'),
]
NB_ROWS=[
 ('Identifier on the schedule','<code>PolicyNumber</code>','<code>AgreementReferenceNumber</code> (quote ref); no policy number, as a quote should',D('<code>AgreementReferenceNumber</code> = quote ref; no <code>PolicyNumber</code>'),D('<code>QuoteReferenceNumber</code> (Quote XSD element; BX uses <code>AgreementReferenceNumber</code>)'),'DC-X-01, DC-LB-54, SQ-18'),
 ('Header order against the XSD',D('out of sequence'),'XSD order','XSD order (level 22)','XSD order (level 22)','DC-X-13, SQ-2'),
 ('Value-element layout','one line per value','one line per value',D('over three lines, 78 values'),D('over three lines, 77 values'),'DC-X-02, DC-LB-55'),
 ('City escaped in <code>PostTown</code>',D('premises city: no'),'yes','yes','yes','DC-X-04, DC-BX-70'),
 ('Required defaults',D('Terrorism <code>HasInsured</code> missing'),D('Terrorism <code>HasInsured</code> missing'),'present','present','DC-X-05, DC-BX-76'),
 ('<code>Yes</code>/<code>No</code> default types','correct',D('3 wrong'),D('4 wrong'),D('4 wrong'),'DC-X-03, DC-BX-80, DC-LB-57'),
 ('Excess amounts','numeric default','numeric default',D('money text, <code>.00</code> appended'),D('money text, <code>.00</code> appended'),'DC-X-06, DC-LB-56'),
 ('Premises and clauses','premises lookup; clause block twice','premises lookup; clause block twice',N('no premises; policy clauses only (EXPECTED)'),N('no premises; policy clauses only (EXPECTED)'),'DC-X-09, DC-X-10'),
 ('Clause validation checks values','No: tests names (and a dead premises gate)','No: tests names','No: tests names','No: tests names','DC-X-08'),
 ('Convictions loop','same arithmetic','same arithmetic','same arithmetic','same arithmetic','DC-X-07'),
 ('Gate case handling','lower-cased','lower-cased',D('4 exact-case gates'),D('4 exact-case gates'),'DC-X-14, DC-LB-61'),
 ('Broker number and name','<code>IN_Sparta_AccountNumber</code>, default "NA"',D('<code>AgentGroupName</code> and <code>AgentGroupRefID</code>, default 0'),'<code>BrokerName</code> and <code>BrokerAccountNumber</code>, default "NA"',D('same fields, default 0'),'DC-X-11, DC-BX-84, DC-LB-63'),
 ('Product-specific sections','computer covers','computer covers',N('D&amp;O covers (EXPECTED)'),N('D&amp;O covers (EXPECTED)'),'—'),
]
RN_ROWS=[
 ('Clause input','DeltaView arrays <code>Current*</code>/<code>Previous*</code> at the <b>root</b>','GetEndorsements via <code>externaldata</code> (without DeltaView)','GetEndorsements via <code>externaldata</code> (without DeltaView)','DC-BX-79, DC-BX-85'),
 ('Clause status printed','Current, Added, Removed','<code>Current</code> for every clause (fixed in the template)','none','SQ-15, DC-BX-90'),
 ('Premises index model','array position','<code>Premises_IndexList</code> lookup','<code>Premises_IndexList</code> lookup','DC-BX-89'),
 ('<code>Excess</code> structure','<code>PreviousInformation</code> and <code>UpdatedInformation</code> pairs (as the XSD)','<code>PreviousInformation</code> and <code>UpdatedInformation</code> pairs (as the XSD)','plain amounts (as the renewal schedule example; the XSD differs)','SQ-14'),
 ('Escape on premises clause code and title','No (12 emits)','Yes','Yes','DC-BX-86'),
 ('Escape on the excess amounts','No (8)','No (8)','No (4)','DC-BX-86'),
 ('<code>TotalLastYearPremium</code> position','before <code>AnnualPremium</code> (breaks the XSD order)','before <code>AnnualPremium</code> (breaks the XSD order)','before <code>AnnualPremium</code> (breaks the XSD order)','DC-BX-87'),
 ('Filter order on <code>TotalLastYearPremium</code>','<code>default</code> then <code>escape</code>','<code>default</code> then <code>escape</code>','<code>escape</code> then <code>default</code>','DC-BX-88'),
 ('<code>HasClaims</code> default','"NA" (not <code>Yes</code>/<code>No</code>)','"NA" (not <code>Yes</code>/<code>No</code>); <code>HasFloodHistory</code> also "NA"','"No"','DC-BX-80'),
 ('Wall percentage field','<code>_def</code> helper','<code>_def</code> helper','plain field','DC-X-15, DC-BX-83'),
 ('Convictions loop','same arithmetic','same arithmetic','same arithmetic','DC-X-07'),
]
def rn_matrix():
    rows=''.join(f'<tr><th>{r[0]}</th><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td></tr>' for r in RN_ROWS)
    return f'<div class="scroll"><table class="fm"><thead><tr><th>Behaviour</th><th><span class="prod">BX</span>renewal invitation (DeltaView)</th><th><span class="prod">BX</span>invitation (-wodv)</th><th><span class="prod">BX</span>renewal schedule (-wodv)</th><th>IDs</th></tr></thead><tbody>{rows}</tbody></table></div>'
~~~~

### `build_main.py`

~~~~python
# -*- coding: utf-8 -*-
import sys,os,json,zipfile,collections,re
sys.path.insert(0,'/home/claude')
import build_reports as B
from build_reports import *
# fix small naming slips in the builder module namespace
B.docinfo=docinfo; B.TAGDESC=TAGDESC
def drift_section(rep,matrix,pairs): return B.drift_section(rep,matrix,pairs)
B.drift_section=B.drift_section
NB_PAIRS=[('newbusiness-schedule','newbusinesspolicyschedule','1.5.0.0 / 1.0.0.1','Rewrite (1,055 changed lines)'),
          ('newbusinessquoteschedule','newbusinessquoteschedule','1.5.0.0 / 1.0.0.1','Rewrite (1,043 changed lines)')]
MTA_PAIRS=[('mta-schedule','mtapolicyschedule','1.5.0.0 / 1.0.0.1','Rewrite (632 changed lines)'),
           ('mtaquoteschedule','mtaquoteschedule','1.5.0.0 / 1.0.0.1','Rewrite (715 changed lines)')]
def cnt(rep):
    its=findings_for(rep); c=counts(its); return len(its),c
nN,cN=cnt('NB'); nM,cM=cnt('MTA'); nR,cR=cnt('RN')
PLAIN_NB=('Four templates were reviewed: the BX and LB NB policy and quote schedules. The two products have the same shape but are not aligned: they differ in how values are laid out, in the policy identifier, and in several defaults. '
 f'There are {nN} findings ({cN["High"]} High). The most serious are that the LB templates only write clean values when the host runs DotLiquid syntax level 22 (at the default level 20 they fail the XSD up to ten times each), that the LB NB policy schedule prints the quote reference where the policy number belongs, and that the BX NB policy schedule does not escape a premises city, so a city containing <code>&amp;</code> makes the whole document invalid. '
 'Three fixes are proposed in each of the four NB templates; none changes a valid output, and each was proven by rendering released and proposed versions on the same cases. '
 'The premises clauses depend on a GetEndorsements shape that the real API does not return (DC-BX-79), and the policy identifier on the LB policy schedule depends on a Docs &amp; Comms answer (SQ-18), so those are held back. The schema questions are listed as an action for Docs &amp; Comms.')
PLAIN_MTA=('Four templates were reviewed: the BX and LB MTA policy and quote schedules. Each quote schedule already carries fixes that its policy schedule lacks, which is the main drift: the customer city escape, three required-element defaults and the XSD element order are right in the quote and wrong in the policy. '
 f'There are {nM} findings ({cM["High"]} High). The most serious are the same LB layout dependency as in the NB report (6 XSD errors per LB MTA template at level 20, 1 at level 22), the LB policy schedule printing the quote reference instead of the policy number, and the unescaped customer city in the BX and LB MTA policy schedules. '
 'The BX templates handle a premise removal correctly when the clause index is in the list (proven with a list of 1,3), but fall back silently to premise 1 when it is not (DC-BX-73). Two to five fixes are proposed per template: they close the quote-versus-policy gaps and the LB layout problem, and change only invalid or missing values. '
 'The schema questions, including the contradictions between the agreed MTA examples and the XSD, are an action for Docs &amp; Comms.')
PLAIN_RN=('Three BX templates were reviewed: the DeltaView renewal invitation schedule, the without-DeltaView renewal invitation schedule and the renewal schedule. LB renewal is not live. '
 f'There are {nR} findings ({cR["High"]} High). The most serious is that the DeltaView invitation prints no clause statuses unless its four clause arrays arrive at the root of its input: the real renewal quote carries them inside the payload, so as supplied nothing prints; lifted to the root it is correct, including a simulated underwriting change (DC-BX-85). '
 'The without-DeltaView invitation avoids that: it reads GetEndorsements, escapes its clause emits and prints <code>Current</code> for every clause, so it never shows Added or Removed. '
 'In the DeltaView invitation the premises clause codes and titles are not escaped (a title with <code>&amp;</code> breaks the document); in all three templates <code>TotalLastYearPremium</code> is in the wrong position; the two invitations default <code>HasClaims</code> to <code>NA</code> on a <code>Yes</code>/<code>No</code> element; and the clause index model differs between the DeltaView invitation and the other two. '
 'Three proposed versions fix the escapes, the <code>Yes</code>/<code>No</code> defaults and the position of <code>TotalLastYearPremium</code> (the one structural change: an element moves to its XSD position); no valid value changes. The integration questions (where the arrays arrive, which variant runs live) need one correlated renewal run.')
NR_NB='The BX renewal and MTA templates are in their own reports; LB renewal is not live. The LB GetEndorsements file is a stub and was used only for the policy-level clause path.'
NR_MTA='The BX renewal and NB templates are in their own reports; LB renewal is not live. The MTA GetEndorsements groups <code>PreviousPolicyClauses</code> and <code>PreviousPremisesClauses</code> are not read by any template (SQ-8).'
NR_RN=('<code>dc-completecomputer-renewalschedule-transform-request.liquid</code> is a byte-identical copy of the <code>-wodv</code> renewal schedule (D1): reviewed once, to be synced or retired. The DeltaView <code>renewalschedule</code> marked not in use is excluded; LB renewal is not live. The without-DeltaView invitation was reviewed from the chat copy (checksum <code>4880eb3bfd</code>, 520 lines by newline count, 521 in the index).')
r_nb=build_type('NB','the NB report',NB_KEYS,'Docs &amp; Comms NB schedules: BX baseline against LB',
  'The BX NB policy and quote schedules (1.5.0.0) are the baseline; the LB schedules (1.0.0.1) are compared with them. Code audit with proposed next versions.',
  'Show the code-quality defects, schema issues and drift in the NB policy and quote schedules, the proposed fixes, and the schema questions for Docs &amp; Comms, so the fixes can be approved and system tested.',
  'Delivery, OpsIT and Docs &amp; Comms technical and business stakeholders','DC-W2b-NB-schedules_BX-vs-LB_code-audit_v1.1_251126.html',
  [('BX','NB policy'),('BX','NB quote'),('LB','NB policy'),('LB','NB quote')],NB_ROWS,NB_PAIRS,[1,2,3,6,7,9,10,11,18,19],NR_NB,PLAIN_NB)
r_mta=build_type('MTA','the MTA report',MTA_KEYS,'Docs &amp; Comms MTA schedules: BX baseline against LB',
  'The BX MTA policy and quote schedules (1.5.0.0) are the baseline; the LB schedules (1.0.0.1) are compared with them. Code audit with proposed next versions.',
  'Show the code-quality defects, schema issues and drift in the MTA policy and quote schedules, the proposed fixes, and the schema questions for Docs &amp; Comms, so the fixes can be approved and system tested.',
  'Delivery, OpsIT and Docs &amp; Comms technical and business stakeholders','DC-W2b-MTA-schedules_BX-vs-LB_code-audit_v1.1_251126.html',
  [('BX','MTA policy'),('BX','MTA quote'),('LB','MTA policy'),('LB','MTA quote')],MTA_ROWS,MTA_PAIRS,[1,2,3,4,5,6,7,8,9,10,11,12,17,18,19],NR_MTA,PLAIN_MTA)
# renewal is single-product: custom assembly
def build_renewal():
    rep='RN'; keys=RN_KEYS; fname='DC-W2b-Renewal-schedules_BX_code-audit_v1.1_251126.html'
    bx,bxi=register(rep,'BX'); items=bxi; c=counts(items)
    nval=sum(1 for v in items if v['cls']=='VALIDATE')
    sqn=[1,3,9,13,14,15,16]
    title='Docs &amp; Comms renewal schedules: BX review'
    cards=[('3 templates','BX only; LB renewal is not live'),(f'{len(items)} findings',f'{c["High"]} High · {c["Medium"]} Medium · {c["Low"]} Low (provisional)'),(f'{len(sqn)} schema questions','for the Docs &amp; Comms team (action)'),(f'{nval} to validate','need an integration answer, a sample or a host test'),('3 proposed versions','1.5.0.1, 1.1.0.1 and 1.0.0.1, verified on real renewal data')]
    body=f'<h1>{title}</h1><p class="sub">The BX renewal invitation schedule with DeltaView (1.5.0.0), the renewal invitation schedule without DeltaView (1.1.0.0) and the renewal schedule (1.0.0.0). Single-product code audit with proposed next versions.</p>'
    body+=docinfo(title,'Jeff Watson — Allianz UK','Show the code-quality defects and integration dependencies in the BX renewal schedules, the proposed fixes, and the schema and integration questions, so the fixes can be approved and system tested.','Delivery, OpsIT and Docs &amp; Comms technical and business stakeholders',f'Draft — {DATE}. For review. Findings are provisional: local-engine evidence only, host behaviour unconfirmed. AI makes mistakes.',VER)
    nav=[('plain','In plain terms'),('scope','Scope'),('bx','BX review'),('compare','Template comparison'),('schema','Schema questions (D&amp;C action)'),('validation','Validation'),('fixes','Fixes'),('sbs','Side by side'),('decisions','Decisions and limits'),('appendix','Appendix')]
    body+=jump(nav)+stats(cards)+note(EVIDENCE_FOR('RN'))+chg('RN')
    body+=section('plain','In plain terms',f'<p>{PLAIN_RN}</p>')
    body+=section('scope','Scope',scope_table(keys))
    body+=section('bx','BX review',bx+mapflags(rep))
    body+=section('compare','How the three templates differ','<p class="small">The three share one XSD (<code>Renewal_Invitation_Schedule__1_.xsd</code>). The without-DeltaView invitation is 91.6% identical to the renewal schedule and about 70% identical to the DeltaView invitation: they read their clauses from different places and write different structures. This is the feature matrix for a single-product family.</p>'+rn_matrix())
    body+=section('schema','Schema open questions / issues',sq_section(sqn,'the renewal report'))
    body+=section('validation','Validation',validation(rep,keys)+'<p class="small">"Identical" means the same elements and values, ignoring whitespace and server timestamps. The XSD error count rises after the fix in some cases (DeltaView invitation 1 to 2; invitation <code>-wodv</code> 1 to 2 on the renewal quote; renewal schedule 2 to 10) because fixing the element order lets validation continue to errors that were already there. Proof: the released output with its header re-ordered gives the same errors (DeltaView invitation: identical 2; renewal schedule: the same 10 plus the padded date that the proposed version trims; invitation <code>-wodv</code>: the two <code>IndemnityPeriod</code> text errors plus the padded date, which the proposed version also trims). The DeltaView invitation case with <code>HasClaims</code> absent stays at 2 errors: one is removed (the <code>NA</code> default) and one is revealed (the <code>IndemnityPeriod</code> text, SQ-3); the invitation <code>-wodv</code> cases with a missing <code>HasClaims</code> or <code>HasFloodHistory</code> fall from 3 to 2 for the same reason. The eight <code>Excess</code> errors in the <code>-wodv</code> render are SQ-14: the schedule writes plain amounts, as its agreed example does, but the shared XSD requires <code>PreviousInformation</code> and <code>UpdatedInformation</code>. Renewal quote G8WMYD is a real renewal payload; the Added and Removed cases use synthetic current arrays.</p>')
    body+=section('fixes','Fix recommendations',fixes_section(rep,keys))
    body+=section('sbs','Side by side',sbs_section(rep,keys))
    body+=section('decisions','Decisions and limits',decisions('the renewal report',SAMPLES_GAP.replace('No real BX NB payload for the multi-premises policy (a labelled synthetic NB payload was built from the Referred MTA payload); no real LB NB payload; ','')+' No payload with policy-level <code>Current*</code> or <code>Previous*</code> clause arrays; the renewal quote G8WMYD has premises arrays only.',NR_RN,PERF))
    body+=section('appendix','Appendix: method',method_appendix())
    body+=spacer()+'<section class="sec" id="files"><h2>Files</h2>'+files_line(keys)+'</section>'
    open(OUT+fname,'w',encoding='utf-8').write(page(title,body))
    return dict(items=items,c=c,nd=0,nos=0,nval=nval,fname=fname,title=title)
r_rn=build_renewal()
# ------------------------------------------------------------------ overview
allf=list(FIND.values()); call=counts(allf)
bxall=[v for v in allf if v['id'].startswith('DC-BX')]; lball=[v for v in allf if v['id'].startswith('DC-LB')]
nonex=[v for v in allf if v['cls']=='VALIDATE']
os_fixes=[d for d in DRIFT if d[3]=='ONE-SIDED-FIX']
def overview():
    fname='DC-W2b_summary-overview_v1.1_251126.html'; title='Docs &amp; Comms schedules (wave W2b): summary overview'
    cards=[('11 templates','7 BX and 4 LB schedules reviewed (plus 1 duplicate)'),(f'{len(allf)} findings',f'BX {len(bxall)} · LB {len(lball)}; High {call["High"]} · Medium {call["Medium"]} · Low {call["Low"]}'),
           (f'{len(DRIFT)} drift items',f'{sum(1 for d in DRIFT if d[3] in ("DRIFT","ONE-SIDED-FIX"))} need a decision; {len(os_fixes)} are one-sided fixes'),
           ('19 schema questions','for the Docs &amp; Comms team (action)'),('11 proposed versions','verified element by element on real and synthetic cases')]
    body=f'<h1>{title}</h1><p class="sub">One page over the three transaction-type reports (NB, MTA, Renewal). BX is the baseline; LB is compared with it. Round 1: code quality, drift and fixes; no performance figures.</p>'
    body+=docinfo(title,'Jeff Watson — Allianz UK','Give the overall verdict for wave W2b, show the patterns that repeat across the transaction-type reports, and collect the schema questions and owner actions in one place.','Delivery leads, OpsIT and Docs &amp; Comms technical and business stakeholders',f'Draft — {DATE}. For review. Findings are provisional: local-engine evidence only, host behaviour unconfirmed. AI makes mistakes.',VER)
    nav=[('plain','In plain terms'),('reports','Reports issued'),('patterns','Patterns'),('onesided','One-sided fixes'),('schema','Schema questions (D&amp;C action)'),('owners','Open questions by owner'),('proposed','Proposed versions'),('decisions','Decisions and limits'),('appendix','Appendix')]
    body+=jump(nav)+stats(cards)+note(EVIDENCE_FOR('ALL'))+chg('ALL')
    body+=section('plain','In plain terms',
      '<p><b>Eleven schedule templates were reviewed (seven BX, four LB), and none is clean.</b> The BX and LB templates were written from the same pattern, so many defects repeat: the same arithmetic on the convictions count, the same validation that cannot fire, and <code>Yes</code>/<code>No</code> elements that fall back to <code>0</code> or <code>NA</code> in 8 of 11 templates. '
      'Quote schedules were fixed in places where their policy siblings were not (the customer city escape, three required defaults, the XSD element order), so the policy schedules carry most of the one-sided fixes.</p>'
      f'<p>The most serious findings ({call["High"]} High) are: the LB templates depend on DotLiquid syntax level 22 for clean values (DC-LB-55); the LB policy schedules print the quote reference where the policy number belongs (DC-LB-54); the city in the BX and LB policy schedules is not escaped (DC-BX-70, DC-LB-58); the BX templates read a GetEndorsements shape the API does not return, so premises clauses can go missing without an error (DC-BX-79); and the renewal invitation needs its clause arrays at the root, where the real payload does not put them (DC-BX-85).</p>'
      '<p>Eight fixes are proposed in eleven next versions; they change only invalid or missing values, apart from one element that moves to its XSD position in the three renewal templates, and each was proven on the same cases. The rest need an answer first. Nineteen questions about the XSDs and the agreed examples go to Docs &amp; Comms: four of the six BX examples do not validate against their own XSD, while all three D&amp;O examples do.</p>')
    rep_rows=[tr([f'<code>{r["fname"]}</code>',r['title'].replace('&amp;','&amp;'),f'{len(r["items"])}',f'{r["c"]["High"]} / {r["c"]["Medium"]} / {r["c"]["Low"]}',f'{r["nd"]}',DATE]) for r in (r_nb,r_mta,r_rn)]
    body+=section('reports','Reports issued',table(['Report file','Scope','Findings','High / Medium / Low','Drift items','Date'],rep_rows)+'<p class="small">A finding that applies in more than one transaction type appears in each report with that report\'s lines; the counts above are per report, so they overlap. The wave totals in the stat strip count each finding once.</p>')
    pat=[('PostTown not escaped (nameless filter)','A city with <code>&amp;</code> or <code>&lt;</code> makes the document invalid','BX MTA policy, BX NB policy, LB MTA policy','DC-BX-70, DC-LB-58'),
         ('Values depend on syntax level 22','Multi-line value elements pick up newlines and tabs at level 20','LB: all 4','DC-LB-55'),
         ('<code>Yes</code>/<code>No</code> defaults of <code>0</code> or <code>NA</code>','Invalid value when the source is missing','BX 4 templates (7 defaults); LB 4 templates (13)','DC-BX-80, DC-LB-57'),
         ('Missing defaults on required elements','Empty required element when the source is missing','BX MTA policy, NB policy, NB quote; LB MTA policy','DC-BX-76, DC-LB-62'),
         ('Convictions loop arithmetic','Wrong block count when the count is text','All 11','DC-BX-71, DC-LB-60'),
         ('Validation that tests names','<code>Status</code> is always <code>success</code>','8 (all BX MTA/NB, all LB)','DC-BX-72, DC-LB-59'),
         ('GetEndorsements shape','Premises clauses can be lost silently','BX MTA, NB, renewal schedule','DC-BX-79'),
         ('Premise address and index model','Fallback to premise 1; two index models','BX MTA, NB, renewal schedule, invitation','DC-BX-73, DC-BX-89'),
         ('Header element order','Breaks the XSD sequence','BX MTA policy, BX NB policy, LB MTA policy; both renewal templates (<code>TotalLastYearPremium</code>)','DC-BX-81, DC-BX-87, DC-LB-67'),
         ('Unescaped clause and excess emits','Invalid document when a title has <code>&amp;</code>','BX renewal invitation, renewal schedule','DC-BX-86'),
         ('Excess amounts <code>.00</code> appended','<code>1000.50</code> becomes <code>1000.50.00</code>','LB: all 4','DC-LB-56'),
         ('Clause arrays at root','No clause statuses unless lifted to root','BX renewal invitation','DC-BX-85'),
         ('Policy identifier','Quote reference where the policy number belongs','LB MTA and NB policy','DC-LB-54')]
    body+=section('patterns','Patterns across the wave',table(['Pattern','What it means','Templates affected','Findings'],[tr(list(p)) for p in pat]))
    osr=[tr([f'<span class="badge">{d[0]}</span>',d[1][0].upper()+d[1][1:],d[2],d[5]]) for d in os_fixes]
    body+=section('onesided','One-sided fixes',table(['ID','Topic','What differs','What to do'],osr)+'<p class="small">In every case the quote template is the correct one and the policy template needs the change; the proposed versions apply it (F1, F2).</p>')
    body+=section('schema','Schema open questions / issues',
      '<div class="action"><b>Action for the Docs &amp; Comms team.</b> Please answer each question with Already resolved / Known (to-do) / Intentional / Genuine gap and say which XSD copy and which example output is current. These are questions about the XSDs and the agreed example outputs, not template defects. Several held-back fixes wait on them.</div>'
      +table(['#','Question or issue','Evidence','Related findings','Docs &amp; Comms response'],[tr([f'<span class="badge">{n}</span>',q,ev,refs,'<td class="resp">response code</td>']) for n,q,ev,refs in SQ]))
    owners=[('Docs &amp; Comms','SQ-1 to SQ-19 (above)','all'),
      ('Integration owner / middleware','How the Function App reshapes GetEndorsements, and whether it adds <code>externalAPIName</code> (the LB templates already need it)','DC-BX-79'),
      ('Integration owner / middleware','Do the renewal clause arrays reach the map at the root? Run one correlated BX renewal: raw DeltaView response beside the Docs &amp; Comms action input and map name; which invitation variant runs live; is the UTS-19331 mirror workaround deployed','DC-BX-85, 90, 91'),
      ('Integration owner / middleware','After a premise is removed, does the clause index keep the original number or renumber by position (GetEndorsements and DeltaView arrays)? A payload with a gap settles it','DC-BX-73, 89'),
      ('Integration owner / middleware','DotLiquid version and syntax level on the Function App; run the host tests listed in each report','DC-LB-55, DC-BX-71, DC-LB-60'),
      ('Developer and BA','Choose the replacement for the convictions arithmetic','DC-BX-71, DC-LB-60'),
      ('BA','Approve validation that tests values (<code>Status</code> can become <code>error</code>); defaults for percentages, text elements and broker fields; blank trades; the LB trade literal and exact-case gates; whether the LB MTA quote needs the litigation element; the meaning of two BX mappings','DC-BX-72, 78, 83, 84, DC-LB-59, 61, 63, 64'),
      ('Jeff','Add the without-DeltaView invitation (<code>renewalinvitationschedule-wodv</code>, checksum <code>4880eb3bfd</code>) to the project; it was reviewed from the chat copy','—')]
    body+=section('owners','Open questions by owner',table(['Owner','Question or action','Findings'],[tr(list(o)) for o in owners]))
    prows=[]
    for k in ORDER:
        base=[r for r in VER_JSON if vkey(r['template'])==k][0]
        a,b=base['20'],base['22']; f=lambda x:'—' if x is None else str(x)
        fixes=', '.join(sorted(set(FIXLOG[T[k][2]]['applied'])))
        n=len([r for r in VER_JSON if vkey(r['template'])==k])
        prows.append(tr([f'<code>{PROPOSED[k][0]}</code>',f'{T[k][3]} → {PROPOSED[k][1]}',fixes,str(n),f'{f(a["xsd_before"])} → {f(a["xsd_after"])}',f'{f(b["xsd_before"])} → {f(b["xsd_after"])}']))
    body+=section('proposed','Proposed versions and verification',table(['Proposed file','Version','Findings fixed','Cases run','XSD errors, level 20 (base case)','XSD errors, level 22 (base case)'],prows)+
      '<p class="small">Every case compares released and proposed output at both syntax levels, element by element, with server timestamps masked. In every base case no element differs apart from the targeted ones; the details are in each report\'s Validation section. XSD counts are lower bounds. The renewal counts rise because fixing the element order reveals errors already present (proved in the renewal report).</p>')
    body+=section('decisions','Decisions and limits',decisions('the wave',SAMPLES_GAP,'The without-DeltaView renewal invitation (1.1.0.0) was reviewed from the chat copy; the duplicate <code>renewalschedule</code> is byte-identical to the <code>-wodv</code> schedule; LB renewal is not live.',PERF))
    body+=section('appendix','Appendix: method and ledger',method_appendix()+'<h3>ID ledger</h3><p>New IDs this wave: BX <code>DC-BX-70</code> to <code>DC-BX-92</code> (23); LB <code>DC-LB-54</code> to <code>DC-LB-67</code> (14); cross-product <code>DC-X-01</code> to <code>DC-X-15</code>; schema questions <code>SQ-1</code> to <code>SQ-19</code>. Next free: <code>DC-BX-93</code>, <code>DC-LB-68</code>, <code>DC-X-16</code>, <code>SQ-20</code>. Carried-in IDs appear as "was" aliases (N2, N4, N6, N8, N10, N17, CF-2, Q46, C2, DMS2). A correction to an earlier working note: the first scan of <code>Yes</code>/<code>No</code> defaults missed multi-line emits and counted 10 across 6 templates; the corrected count was 18 across 7 (BX 5, LB 13), and is now 20 across 8 (BX 7, LB 13) after the without-DeltaView renewal invitation was added.</p>')
    body+=spacer()+'<section class="sec" id="files"><h2>Files</h2>'+files_line(ORDER)+'<p>Reports: '+'; '.join(f'<code>{r["fname"]}</code>' for r in (r_nb,r_mta,r_rn))+'.</p></section>'
    open(OUT+fname,'w',encoding='utf-8').write(page(title,body))
    return fname
ov=overview()
# ------------------------------------------------------------------ exports
export=dict(wave='W2b',date='2026-11-25',findings=FIND,schema_questions=[dict(id=n,question=re.sub('<[^>]+>','',q),evidence=ev,refs=r) for n,q,ev,r in SQ],drift=[dict(id=d[0],topic=d[1],cls=d[3],severity=d[4]) for d in DRIFT],
            proposed={T[k][2]:dict(proposed=PROPOSED[k][0],version=PROPOSED[k][1]) for k in PROPOSED})
json.dump(export,open(OUT+'W2b_findings_v1_1_251126.json','w'),indent=1)
zp=OUT+'W2b_proposed-templates_v1_1_251126.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
    for k in ORDER: z.write(PRO+PROPOSED[k][0],'proposed/'+PROPOSED[k][0])
print('built:',[r['fname'] for r in (r_nb,r_mta,r_rn)],ov)
print('counts NB',nN,dict(cN),'MTA',nM,dict(cM),'RN',nR,dict(cR),'| all',len(allf),dict(call))
~~~~

### `build_v12.py`

~~~~python
# -*- coding: utf-8 -*-
import re,sys,json,html,collections
sys.path.insert(0,'/home/claude')
import report_data as D
SRC='/mnt/project/Liquid_Programme_Reference_v10_241126.md'
OUT='/mnt/user-data/outputs/Liquid_Programme_Reference_v12_251126.md'
v=open(SRC,encoding='utf-8').read()
plain=lambda s: html.unescape(re.sub(r'<[^>]+>','',s)).replace('|','\\|')
lead=lambda s: plain(s.split('</b>')[0]) if '</b>' in s else plain(s)[:90]
# split into sections on '\n## '
head,*secs=v.split('\n## ')
S={}
order=[]
for s in secs:
    num=re.match(r'(\d+)\.',s)
    key=num.group(1) if num else s.split('\n')[0]
    S[key]=s; order.append(key)
def ins_after(text,anchor_regex,add):
    m=re.search(anchor_regex,text,re.M); assert m,anchor_regex
    end=text.index('\n',m.start()); return text[:end]+'\n'+add+text[end:]
def append_sec(text,add):
    t=text.rstrip('\n'); 
    if t.endswith('---'): t=t[:-3].rstrip('\n'); return t+'\n\n'+add.rstrip('\n')+'\n\n---\n\n'
    return t+'\n\n'+add.rstrip('\n')+'\n\n'
# ---------------------------------------------------------------- header
H='''| | |
|---|---|
| **Document** | Liquid Programme Reference v12: rules, state of play, prior evidence, W2a and W2b lessons, and the plan after W2b (single resume point and check-against file) |
| **Author** | Jeff Watson — Allianz UK |
| **Purpose** | One condensed reference for the cross-product `.liquid` audit. Check every new wave against it before and during review, so known defect patterns, owner answers, engine facts and process lessons are applied consistently and nothing is re-discovered |
| **Audience** | Jeff (PM); anyone resuming the work in this project |
| **Status** | Draft, 25.11.2026. AI-assisted update of v11 (v10 content carried forward) after the W2b review and the addition of the without-DeltaView renewal invitation (Docs & Comms schedules). Section 17 is now the W2b result; Section 18 is the plan after W2b. Review before relying on it. Method sits in Review Plan v1.2 and Template Guide v1.4; this file does not repeat them. AI makes mistakes |
| **Version/Date** | v12_251126 (supersedes `Liquid_Programme_Reference_v11_251126.md` and `v10`) |

---
'''
# ---------------------------------------------------------------- section 0
S['0']='''0. How to check a new wave against this file

1. Confirm host (Function Apps), product codes and mode. Take the template list, pairs and versions from `prep-pack/01-file-index.csv` and `02-pairs-and-families.csv`. Check the project folder for each template **by name, line count and checksum** before saying it is missing (Section 14, lesson 22).
2. Run the watch-list (Section 9) as scripts across the whole wave first. Report counts, not impressions. Scan multi-line emits as well as single-line ones (lesson 19).
3. For each hit, look it up in the Section 12 pattern table and the Section 17.4 findings ledger: reuse the existing ID as an alias, and check the closed-by-owner list (12.3) and the carried-in list before raising anything already answered or known.
4. Test every fix at both syntax levels, 20 and 22 (Section 13), and put the one-line host tests from Section 15 into the report.
5. Apply the process lessons in Section 14 before building the report and before running Mode E: layer test, twin consistency, wording of "valid", counts by script, provisional severities, line numbers checked by grep.
6. Take new IDs from the ledger in Section 16. Never reuse an ID.
7. Resuming after W2b: read Section 17 (the result, the held-back items and what is open) and Section 18 (what to do next). Section 17.8 is the status table: settled items are final, open items are what to ask first.


'''
# ---------------------------------------------------------------- section 1
s1=S['1']
s1=ins_after(s1,r'^\| `Liquid_Programme_Reference_v9_241126\.md` \|',
 "| `Liquid_Programme_Reference_v10_241126.md` and `Liquid_Programme_Reference_v11_251126.md` | This file (v12). Safe to remove once v12 is saved |\n| W2b working notes (`W2b_BX-MTA-schedule_working-findings_v0_1/v0_2`, `W2b_MTA_BX-quote-schedule_working-findings_v0_1/v0_2`, `W2b_NB_BX-working-findings_v0_1/v0_2`, `W2b_Renewal_BX-working-findings_v0_1/v0_2`) | The four W2b reports and `W2b_findings_v1_0_251126.json` (Section 17). The NB note carries a superseded count (10 `Yes`/`No` defaults in 6 templates; corrected to 20 in 8, Section 17.9). Safe to remove once the reports are issued |")
S['1']=s1
# ---------------------------------------------------------------- section 2
S['2']='''2. Project knowledge after W2b

*Position at the close of the W2b review, 25.11.2026. "In project" is as at the start of that chat; check the folder before adding.*

| File | Role | Keep until |
|---|---|---|
| `Review-Plan_v1_2_231126.md` | Order, waves, outputs, decisions D14–D20 | Superseded |
| `Code-Report_Template-Guide_v1_4_231126.md` | Report format, audit anatomy (§9.1), performance method (§6) | Superseded |
| `Liquid_Programme_Reference_v12_251126.md` | This file | Superseded |
| `Liquid_Open_Questions_Log_v3.md` | Running owner question log (Q1–Q46). W2b questions (SQ-1 to SQ-19 and the owner actions) are in the reports and the findings JSON, not yet in a log (Section 18) | Ongoing |
| `Liquid_Findings_Carried-In_v1_0_231126.json` | Carried-in findings, Appendix F format | Merged into the prep-pack seed |
| `W2b_findings_v1_1_251126.json` | W2b record: 37 findings, 19 schema questions, 15 drift items, 11 proposed versions (supersedes `W2b_findings_v1_0_251126.json`) | Loaded into `findings/W2b.json` |
| `BX_DataDictionary-v46_slim.csv`, `combined_lineage-map_v46_slim.csv` | Dictionary (2,163 BX variables) and lineage (669 mappings) | Superseded |
| `DC_Schedule_TransformMap_json.csv` | NB and MTA schedule lineage | End of Docs & Comms work |
| `MTA-schedule-liquid-review_findings-and-evidence_2026-11-20.md` | PREMISEFIX evidence base, DotLiquid-from-source method | End of Docs & Comms work |
| `W2b.md`, `09-loops.csv` | W2b wave pack and loop rows (254, of which 158 `perf-candidate`) | End of the wave; `09-loops.csv` until Round 2 |
| Prep pack (permanent part): `00-README`, `01-file-index`, `02-pairs-and-families`, `02b`, `03b`, `04`, `05`, `06`, `07-findings-schema`, `08-sample-needs` | Scope, pairing, seed | Rebuild |
| W2b inputs: ten schedule templates and the duplicate renewal copy, the `_DT` XSDs and the non-DT, renewal XSD, BX and D&O example outputs, BX and LB MTA samples, the two Radar-wave MTA payloads, the LB GetEndorsement stub | See Section 17.2 | End of the wave |
| W2a record files, proposed W2a templates | Not in project (kept in Jeff\'s repo) | Reference only |

**Not in the project and needed to repeat the W2b checks:** the six chat inputs listed in Section 18.2 (two real GetEndorsements responses, the `GetEndorsementContent` YAML, the renewal quote `G8WMYD`, the clause-array note, and the without-DeltaView renewal invitation), and the eleven proposed `.liquid` files (only supplied as a zip). Both slim CSVs lose the full description, business-definition, ODS and DGMQ columns; re-add the full v46 file for a wave only if a finding depends on those.

'''
# ---------------------------------------------------------------- section 3 additions
S['3']=append_sec(S['3'],'''- **Report shape from W2b (Jeff, 25.11.2026).** One report per transaction type (NB, MTA, Renewal, and so on), each BX review, then LB review, then targeted drift, plus one summary overview over all of them. Schema and example-output questions go in their own section, "Schema open questions / issues", as an action for Docs & Comms. Side-by-side: one worked example per repeated defect, with the other affected files listed beneath it. Registers are one row per finding listing every affected file.
- **XSD validation is now part of the method.** Validate the `ScheduleDocumentModel` subtree of each render against the XSD (Section 13.4), calibrated against the agreed example outputs. Errors that the matching example also shows are schema questions (Layer 5), not template defects.
- **Run both syntax levels.** Render every template at DotLiquid20 and DotLiquid22; a family can depend on the level (the LB schedules do).''')
# ---------------------------------------------------------------- section 4 additions
s4=S['4']
s4=ins_after(s4,r'^\| D20 \|',
 "| D21 | **Schema and example-output questions go to Docs & Comms** in their own report section, \"Schema open questions / issues\", with response codes (Jeff, 25.11.2026) |\n| D22 | **Reports are split by transaction type** (NB, MTA, Renewal, and so on) with a summary overview (Jeff, 25.11.2026) |\n| D23 | **Side-by-side: one worked example per repeated defect**, other affected files listed beneath it; registers list every affected file in one row (Jeff, 25.11.2026) |\n| D24 | **Samples are chosen by attribute coverage** per template, not by file name; real and synthetic data are labelled; where an attribute exists in no sample it is tested with a labelled synthetic value (Jeff, 25.11.2026) |")
S['4']=s4
# ---------------------------------------------------------------- section 5
S['5']='''5. Report standard (settled)

> **Settled 25.11.2026 (Jeff).** Every report keeps the side-by-side view, with **one worked example per repeated defect and the other affected files listed beneath it**. Reports are **split by transaction type** with a summary overview. Schema questions sit in their own section as an **action for Docs & Comms**. The W2a report v1.1 is not changed. The W2b reports were built to this standard; the earlier conflict with Guide v1.4 §9.1.4 (feature matrix for rewrite pairs, no line diff) is resolved in practice: rewrite pairs get the feature matrix, and the side-by-side shows the proposed fixes against the released files.

- **Header block** on every report: Document, Author, Purpose, Audience, Status, Version/Date.
- **No performance figures in Round 1** (D17); a performance concern is one line tagged `perf-candidate`.
- **Evidence wording** says what was read in full and what was covered by sibling diffs and scripts (the W2b reports do this per report). "Well-formed" is replaced by "XSD-validated against the Confluence copy" where that was done, with the lower-bound caveat on error counts.
- **Kept from 20.11 (optional section).** Where a defect is upstream of the template, a short source-data note can be added: input sample, output sample, and the template change as a small side-by-side.

'''
# ---------------------------------------------------------------- section 6
S['6']=ins_after(S['6'],r'^\| W2a Docs & Comms: BX 14, LB 9 templates',
 "| W2b Docs & Comms schedules: BX 7 (NB, MTA, renewal incl. both invitations), LB 4 (NB, MTA) | BX 1.5.0.0 (renewal schedule 1.0.0.0), LB 1.0.0.1 | Reviewed; 11 proposed versions; Mode E **not yet run** | DC-BX-70 to 92, DC-LB-54 to 67, DC-X-01 to 15, SQ-1 to 19 | Four HTML reports, v1.1 (Section 17.1) |")
# ---------------------------------------------------------------- section 9 additions
S['9']=append_sec(S['9'],'''**Added from W2b (all confirmed on real or labelled data; see the ledger in Section 17.4)**

- **Nameless filter** `| default:"NA" |  }}` on `PostTown` (value goes out unescaped). Found in the BX MTA policy (L105), BX NB policy (L491, was N4) and LB MTA policy (L78); the quote templates are correct. Check every policy and quote pair.
- **Multi-line value elements** (`<X>` newline `{{- v -}}` newline `</X>`): trim only at DotLiquid22. Scan for the pattern; the LB schedules have 252 of them.
- **`append: '.00'` before `default`**: `1000.50` becomes `1000.50.00`, blank becomes `.00`, and the default can never fire.
- **`Yes`/`No` elements defaulting to `0` or `NA`**, scanned against XSD types including multi-line emits: 20 defaults in 8 of 11 templates (BX 7, LB 13).
- **Required elements with no default** (`DayOneUpliftPercentage`, Terrorism `HasInsured`, `HasBreach`), and quote and policy siblings that disagree.
- **Header element order against the XSD sequence** (`PolicyNumber`, `ProcessingBranch`, `RenewalDate` before the premiums; `TotalLastYearPremium` before `AnnualPremium`).
- **Policy identifier**: the deployed LB policy schedules (1.0.0.1) print the quote reference in `AgreementReferenceNumber` and no policy number (both MTA and NB; the 1.0.0.5 MTA fix is not in 1.0.0.1).
- **GetEndorsements shape and premise address fallback** (N10, N2): premises clauses can be lost, or print under premise 1, with no error.
- **Bare root variables** (`CurrentPolicyClauses` and the other three arrays) that the real payload carries nested.
- **Spaces inside element values** (`> {{ x }}<`) and **unescaped clause code and title** in the invitation.
''')
# ---------------------------------------------------------------- section 10
s10=S['10']
lines=s10.split('\n'); out=[]
for l in lines:
    if l.startswith('- **W2b set-up (24.11.2026'):
        out.append('- **W2b (25.11.2026, detail in Sections 17.6 and 17.8):**\n  - **Docs & Comms:** SQ-1 to SQ-19 (action list in every W2b report).\n  - **Integration owner / middleware:** the GetEndorsements reshape (DC-BX-79); where the renewal clause arrays arrive and which invitation variant runs live (DC-BX-85, 90, 91); the clause index model after a removal (DC-BX-73, 89); the DotLiquid version and syntax level (DC-LB-55).\n  - **Developer and BA:** the convictions replacement (DC-BX-71, DC-LB-60).\n  - **BA:** approve validation that tests values (DC-BX-72, DC-LB-59); defaults for percentages, text elements and broker fields; blank trades; the LB trade literal and gates; the LB MTA quote litigation element; two BX mapping meanings.\n  - **Jeff:** add the without-DeltaView renewal invitation (checksum `4880eb3bfd`) to the project; it was reviewed from a chat copy.')
    else: out.append(l)
S['10']='\n'.join(out)
# ---------------------------------------------------------------- section 11
s11=S['11']; out=[]
for l in s11.split('\n'):
    if l.startswith('| Samples S1 (synthetic fallback'):
        out.append("| Samples: S1 as a real payload or GetEndorsements response with a premise removed (a synthetic list `1,3` was used), S4, S6, S7, S9, S10, S13; a real BX NB payload for the multi-premises policy (a labelled synthetic NB payload was built from the Referred MTA payload); a real LB NB payload; payloads with policy-level `Current*` or `Previous*` clause arrays | See Review Plan §5 and Section 17.8 |")
    else: out.append(l)
s11='\n'.join(out)
s11=ins_after(s11,r'^\| `DC-W2a_code-audit_v1_0_241126\.html` \|',
 "| `renewalinvitationschedule-wodv` (1.1.0.0, 521 lines, SHA starts `4880eb3bfd`) | Reviewed from a chat upload. A file added to the project during a chat is not visible in that chat's project folder, so add it for the next chat |\n| A current payload with wall and roof construction **populated** | Settles DC-X-15 and DC-BX-83: whether the plain construction fields or the `_def` helpers carry the values (the samples hold `n/a` and 0.0) |\n| LB data dictionary | LB field-name questions (`Claims_Count`, `AwreOfAnyIncidentsForClaimYN`, `BrokerAccountNumber`) and the roughly 60 LB attributes absent from the LB MTA sample |\n| Docs & Comms answers to SQ-1 to SQ-19; a correlated BX renewal run (raw DeltaView response beside the Docs & Comms action input and map name) | The held-back W2b fixes and the host binding of the renewal clause arrays |\n| Function App configuration (DotLiquid version, syntax level) | `DC-LB-55`, `DC-BX-71`, `DC-LB-60`; every `Verify` tag |")
S['11']=s11
# ---------------------------------------------------------------- section 13 addition
S['13']=append_sec(S['13'],'''### 13.4 Engine and XSD facts from W2b (local engine; each is Verify on the host)

| Behaviour | Result | Consequence |
|---|---|---|
| Whitespace control on output tags (`{{- x -}}`) | **Trims only at DotLiquid22.** At DotLiquid20 the padding stays: values arrive as `"\\nNo\\t\\t"`. Tag whitespace control (`{%- -%}`) works at both levels | The LB schedules fail the XSD 6, 6, 10 and 9 times at level 20 and 1, 1, 0 and 0 at level 22. Write each value on one line (works at both) |
| `"2" \\| minus: 1` | Level 20: throws "Argument is not numeric"; the assign is skipped and the variable keeps its earlier value. Level 22: parses numeric strings. `""` throws at both | `CountConvictions \\| minus: 1` (N8) writes 5 blocks whatever the count when the value is text or empty at level 20 |
| `\\| default:"NA" \\|  }}` (filter with no name) | Renders at both levels; the value is not escaped | A city containing `&` or `<` makes the output not well-formed |
| `'' \\| escape \\| default: 0` | Gives `0`: the default fires for a missing or empty value | Do not call this a defect; keep it as hygiene (Verify) |
| `\\| append: '.00' \\| default: 0` | The default never fires; `1000.50` becomes `1000.50.00`, blank becomes `.00` | DMS2, DC-LB-56 |
| Level 20 against level 22 for the BX templates | Identical after whitespace normalisation | BX results do not depend on the level |
| **XSD validation** | The `ScheduleDocumentModel` subtree validates against the XSD directly (libxml2 through `lxml`); the `Response` wrapper is not needed | "Valid" can now mean XSD-valid against the Confluence copy |
| libxml2 error counts | Stops at the first error in a content model, so a count is a **lower bound** and fixing an early error can reveal later ones. "VALID" is conclusive. A padded `xs:dateTime` (`> 2026-01-07T00:00:00 <`) is rejected | Prove a count that rises by validating the released output with its elements re-ordered |
| Agreed example outputs against their XSD | BX: NB quote and renewal invitation valid; MTA policy (6 errors), MTA quote (3), NB policy (3) and renewal schedule (1) invalid. D&O: all three valid | Treat an error that the example also shows as a schema question (Layer 5) |
''')
# ---------------------------------------------------------------- section 14 addition
S['14']=append_sec(S['14'],'''16. **Calibrate XSD validation on the agreed examples first.** An error the example also shows is a schema-versus-contract question for Docs & Comms. (W2b)
17. **Error counts are lower bounds.** When a count rises after a fix, validate the released output with the same element order and show the errors are identical (invitation) or explained (the `-wodv` padded date). (W2b)
18. **Run every template at both syntax levels.** A whole family can depend on the level; the BX family does not, the LB family does. (W2b)
19. **Scan multi-line emits too.** The first `Yes`/`No` defaults scan matched single-line emits only and reported 10 in 6 templates; the corrected scan found 18 in 7, and 20 in 8 once the without-DeltaView invitation was added. Re-run a count after changing the scanner or the scope. (W2b)
20. **Check line numbers by grep before citing them.** Copying a pattern from one template to its siblings gave wrong lines for DC-BX-79 in four templates. (W2b)
21. **Choose samples by attribute coverage, label real and synthetic, and keep the fixture recipes.** The recipes are in Section 17.3 because the fixtures themselves are not saved. (W2b)
22. **Before saying a file is missing, search by name, line count and checksum** in the project folder and the uploads, and check the earlier chats; say plainly what was checked. The file attached several times was the renewal *schedule* `-wodv` (byte-identical to the project copy), not the *invitation*; the two names differ only by the word `invitation`. Compare the checksum with the file index. (W2b, `renewalinvitationschedule-wodv`)
23. **Check the carried-in list before raising.** N4, N6, N8, N10, N2 and N17 were already known; the new value was evidence and new sites. (W2b)
24. **A quote-against-policy diff finds one-sided fixes fast.** The sibling pairs are 93.8% to 98.1% identical, so every difference is readable. (W2b)
25. **Report a count only after reading the pages it appears on.** Several plain-terms claims (fixes per template, "no valid output changes") were wrong in the first draft and were corrected against the data. (W2b)
26. **A file added to the project during a chat is not visible in that chat's folder.** Work from the upload, say so, and add the file for the next chat. (W2b)
27. **Check what a field name means in the data dictionary before calling a difference a defect.** The wall and roof `_def` fields are default or derived helpers; the plain names are the dictionary's, so the finding is a choice to confirm (DC-X-15), not a mistake. (W2b)
''')
# ---------------------------------------------------------------- section 15 addition
S['15']=ins_after(S['15'],r'^\| 8 \|',
 "| 9 | `<a>` newline `{{- \"No\" -}}` newline `</a>`: does the host trim at its compatibility level? | `DC-LB-55`, `DC-X-02` |\n| 10 | `{{ \"x\" \\| }}`: nameless filter, and whether the value is escaped | `DC-BX-70`, `DC-LB-58` |\n| 11 | `{{ \"2\" \\| minus: 1 }}` and `{{ \"\" \\| minus: 1 }}` | `DC-BX-71`, `DC-LB-60` |\n| 12 | The real GetEndorsementContent response passed through the Function App unreshaped, and a premise-removal MTA with its response (original or renumbered indexes) | `DC-BX-79`, `DC-BX-73`, `DC-BX-89` |\n| 13 | One correlated BX renewal: raw DeltaView response beside the Docs & Comms action input and the map name | `DC-BX-85`, `DC-BX-90` |")
# ---------------------------------------------------------------- section 16
S['16']='''16. ID ledger and hand-off

- **Next IDs:** BX `DC-BX-93`, LB `DC-LB-68`, cross-product `DC-X-16`, schema questions `SQ-20`. Reserved and unused from W2a: DC-BX-51, 63, 64. IDs from DC-LB-18 and DC-BX-23 (W2a) are provisional until loaded into `findings/W2a.json`.
- **W2b IDs:** `DC-BX-70` to `DC-BX-92` (23), `DC-LB-54` to `DC-LB-67` (14), `DC-X-01` to `DC-X-15`, `SQ-1` to `SQ-19`. All are provisional until Mode E has run and the findings are loaded into `findings/W2b.json` (`W2b_findings_v1_1_251126.json` holds them).
- **Carried-in aliases used in W2b:** N2, N4, N6, N8, N10, N17 (AOMS), CF-2, Q46, C2, DMS2. A "was" alias keeps the earlier ID visible in the register.
- **Seed IDs touched in W2a:** DC-BX-N5, N7, N12, N13, N22, 4_1, 4_2, E4, M4_NB3_RC4_RI5_RDN5_X11, RC3_RI2_RDN3_X9, R1_X12, R5, RDN7, RDN8_X18. R5 appears resolved. RDN8_X18 is Unverified.
- **Layer state (W2a).** `W2a_findings_v1_3_241126.json` holds the layers after verification: 42 / 1 / 5 / 32 in layers 1 / 2 / 3 / 5.
- **Counts to reproduce on reissue (W2a):** 23 templates; 80 findings; 7 High, 41 Medium, 32 Low; 22 proposed versions; 112 audit cases; 259 verification cases.
- **Counts to reproduce on reissue (W2b):** 11 templates plus 1 byte-identical duplicate; 37 findings (BX 23: High 3, Medium 10, Low 10; LB 14: High 3, Medium 4, Low 7); 15 drift items; 19 schema questions; 11 proposed versions; 20 wrong-type `Yes`/`No` defaults in 8 templates.

'''
# ---------------------------------------------------------------- section 17 + 18 (generated)
C=collections.Counter
bx=[f for f in D.FIND.values() if f['id'].startswith('DC-BX')]; lb=[f for f in D.FIND.values() if f['id'].startswith('DC-LB')]
cb=C(f['sev'] for f in bx); cl=C(f['sev'] for f in lb)
heldmap={}
for ids,what,owner in D.HELD:
    for i in ids: heldmap[i]=(what,plain(owner))
def status(f):
    if f['applied']: return f"Fix {f['applied']} in proposed versions"
    if f['id'] in heldmap: return 'Held back: '+heldmap[f['id']][1]
    if f['cls']=='VALIDATE': return 'Validate (owner or sample)'
    return 'Recommended, not applied (low)'
led=['| ID | Severity | Class | Finding | Alias | Status |','|---|---|---|---|---|---|']
for f in sorted(D.FIND.values(),key=lambda x:(x['id'][:5],int(x['id'][-2:]))):
    led.append(f"| `{f['id']}` | {f['sev']} | {f['cls']} | {lead(f['text'])} | {f['was'] or '—'} | {status(f)} |")
dx=['| ID | Topic | Class | Severity |','|---|---|---|---|']+[f"| `{d[0]}` | {plain(d[1])} | {d[3]} | {d[4]} |" for d in D.DRIFT]
sq=['| # | Question | Related |','|---|---|---|']+[f"| `{n}` | {lead(q)} | {plain(r).replace('programme ref 17.5','v10 §17.5 (LB schema reading)').replace('programme ref 17.2','v10 §17.2 (envelope)')} |" for n,q,ev,r in D.SQ]
pv=['| Released | Proposed | Fix groups | Findings |','|---|---|---|---|']
import json as _j
fl=_j.load(open('/home/claude/proposed/fix_log.json'))
for k in ['bx-mtap','bx-mtaq','bx-nbp','bx-nbq','bx-inv','bx-invw','bx-rns','lb-mtap','lb-mtaq','lb-nbp','lb-nbq']:
    p,sn,fn,ver,mod,ln=D.T[k]; pf,pver=D.PROPOSED[k]
    pv.append(f"| `{sn}` ({p}) {ver} | `{pver}` | {', '.join(f for f,ids,ch,rk,ks in D.FIXES if k in ks)} | {', '.join(sorted(set(fl[fn]['applied'])))} |")
fx=['| Fix | Findings | Change | Risk of output change |','|---|---|---|---|']+[f"| {a} | {', '.join(b)} | {plain(c)} | {plain(d)} |" for a,b,c,d,e in D.FIXES]
hd=['| Findings | What | Needs |','|---|---|---|']+[f"| {', '.join(ids)} | {plain(what)} | {plain(owner)} |" for ids,what,owner in D.HELD]
S17=f'''17. W2b result (Docs & Comms schedules) and what is open

### 17.1 Result at a glance (25.11.2026)

- **Scope.** Eleven schedule templates: BX 7 (MTA policy and quote, NB policy and quote, renewal invitation with DeltaView, renewal invitation without DeltaView `-wodv`, renewal schedule `-wodv`) and LB 4 (MTA policy and quote, NB policy and quote). `dc-completecomputer-renewalschedule-transform-request.liquid` is byte-identical to the `-wodv` renewal schedule (D1): reviewed once, to be synced or retired. The without-DeltaView invitation (1.1.0.0) was first thought missing (the file attached earlier was the renewal schedule) and was reviewed later from a chat copy with the checksum the file index lists; the reports were reissued as v1.1.
- **Findings.** 37: BX `DC-BX-70` to `92` (23: High {cb['High']}, Medium {cb['Medium']}, Low {cb['Low']}); LB `DC-LB-54` to `67` (14: High {cl['High']}, Medium {cl['Medium']}, Low {cl['Low']}). 15 drift items (`DC-X-01` to `15`). 19 schema questions (`SQ-1` to `SQ-19`).
- **Reports issued (draft v1.1_251126; the v1.0 files are superseded).** `DC-W2b-NB-schedules_BX-vs-LB_code-audit_v1.1_251126.html`, `DC-W2b-MTA-schedules_BX-vs-LB_code-audit_v1.1_251126.html`, `DC-W2b-Renewal-schedules_BX_code-audit_v1.1_251126.html`, and `DC-W2b_summary-overview_v1.1_251126.html`. A finding that applies in several transaction types appears in each report with that report\'s lines.
- **Proposed versions.** Eleven (Section 17.5), eight fix groups F1 to F8. Verified by rendering released and proposed output on the same cases at both syntax levels and comparing element by element. They change only invalid or missing values, except one element that moves to its XSD position in the three renewal templates. Supplied as `W2b_proposed-templates_v1_1_251126.zip`.
- **Mode E (liquid-verify): not yet run.** The reports are drafts until a fresh-chat verification has been done (Section 18.1).
- **Most serious.** The LB schedules depend on DotLiquid syntax level 22 (`DC-LB-55`); the LB policy schedules print the quote reference where the policy number belongs (`DC-LB-54`); the customer or premises city is not escaped in three policy templates (`DC-BX-70`, `DC-LB-58`); the BX templates read a GetEndorsements shape the API does not return, so premises clauses can go missing silently (`DC-BX-79`); the renewal invitation needs its clause arrays at the root, where the real payload does not put them (`DC-BX-85`).

### 17.2 Inputs used

- **Templates and schemas.** The eleven templates above at BX 1.5.0.0 (renewal schedule 1.0.0.0, without-DeltaView invitation 1.1.0.0) and LB 1.0.0.1 (deployed, Jeff 24.11); `New_Business_Schedule_DT`, `Quote_Schedule_DT`, `Mid_Term_Adjustment_Schedule_DT` and `Renewal_Invitation_Schedule__1_` XSDs (Confluence copies, version unconfirmed; working reading that LB uses the `_DT` set, SQ-19); BX examples (`AOMS_New_Business_Policy_Schedule_v1`, `NewBusinessQuote_Schedule_CC`, `MTA_Policy_schedule_combined_V3_0_26-11-24`, `AOMS_Mid_Term_Adjustment_Quote_Schedule_CC`, `Renewal_Invitation_Schedule__1_`, `Doc_Renewal_Schedule`) and D&O examples (`Amendment_Policy_Schedule_d_o`, `New_Business_Schedule_D_O_1_0`, `Quote_Schedule_d_o`); `DC_Schedule_TransformMap_json.csv`.
- **Samples chosen by attribute coverage.** BX: the MTA Bind and Referred payloads (premises 1,2,3; 72% to 74% of the BX attributes), `BX_GetPolicy_BX30089411` (natural NB), `BX_FF_Export_WDPKKM_MTA_110326`, `BX_FF_MTA_AOMS-EmailAttributes_GYXLBS`. LB: `LB_MTA_3E3JXM` (about 50% of the LB attributes; a working copy with 12 populated conviction and health-named fields removed was used, because no in-scope template reads them), `LB_GetEndorsement_JNVJFQ` (a stub).
- **Chat-only inputs (not in the project; Section 18.2).** `dc-completecomputer-renewalinvitationschedule-wodv-transform-request.liquid` (checksum `4880eb3bfd`, 520 lines by newline count, 521 in the index; the first file attached under a similar name was the renewal schedule `-wodv`); `BX_BX30132816-GetEndorsements_NB-VDS9FP.json` and `..._MTA-GH9YLS.json` (real responses), `BX_GetEndorsementContent_API.yaml` (the OTB contract), `BX_RNL-Quote_G8WMYD.json` (the first natural renewal payload: 2 premises, list `1,2`, premises clause arrays inside the payload, no policy-level arrays), `DT_Integration_Clause_Array_Fl.md` (a secondary summary: clause arrays are DeltaView outputs read at the root by the with-DeltaView invitation; the without-DeltaView variants read GetEndorsements; the mirror-then-replace workaround UTS-19331 is proposed, deployment unconfirmed).
- **Labelled synthetic.** An NB payload (the Referred payload cut to premises 1 and 2, list `1,2`, `IsMTA` false); an LB NB state (the LB MTA payload with `IsMTA` false); S1 (the Bind payload with the middle premise removed and list `1,3`); synthetic current clause arrays; conviction fixtures with placeholder labels (`TEST-CLASS-n`); marker postcodes `ZZ1` to `ZZ3`.

### 17.3 Method (how to repeat the checks; the fixtures are not saved)

1. **Pre-flight** every payload with the data-protection check before rendering (`preflight_data_check.py`). Remove populated sensitive-named fields from a working copy if no in-scope template reads them, and say so.
2. **Engine.** DotLiquid built from source at commit `e1e721a` (net8.0). The render harness takes `{{"docsandcomms": <payload>, "externaldata": [<endorsements>]}}` and an environment variable for the syntax level (20, 21 or 22).
3. **Endorsements.** "Reshaped" (the N10 method): `{{"externalAPIName":"endorsements","topLevel":<topLevel>,"multiItem":{{"multiItem":[{{"VariableValue":<variableValue>,"Instances":<instances>}}]}}}}`. "Raw": the response with only `externalAPIName` added. The LB templates read `topLevel` only.
4. **XSD check.** Parse the render, take the `ScheduleDocumentModel` element, validate it against the XSD with libxml2 (`lxml`). Calibrate on the matching example output first.
5. **Defaults against XSD types.** For every `<El>{{{{ ... }}}}</El>` emit, single-line and multi-line, read the `default:` value and compare it with the element type (numeric, `Yes`/`No` enumeration, boolean, date).
6. **Sibling diffs.** Normalise whitespace, filter spacing and quote style, then diff quote against policy, and BX against LB, per block.
7. **Proposed versions.** Exact-match edits with asserted counts (`build_fixes.py`), header bumped to the next version, then released against proposed on every case at levels 20 and 22: element by element with timestamps masked, XSD error counts before and after, and for the LB set proposed at level 20 equals released at level 22 equals proposed at level 22 (normalised text).
8. **Fixture recipes.** Premises cases: contiguous `1,2,3`; gap `1,3` with an integer and a text index; clause for a removed instance; list with a space; list missing. Convictions: `NoticeOfConvictions` Yes with `CountConvictions` as 2, 2.0, `"2"`, `"1"`, `"0"`, absent, 0. Escaping: city with `&` and `<`; premises clause title with `&`. Defaults: remove the source of each defaulted element, and for gated elements set the gate (for example `PrimaryTrade` "Resident Association", `PTLRequired` Yes, `HealthSafetyEnvironmentalBreachLast5Years` Yes). Renewal: current arrays at root, and a changed current list for Added and Removed.
9. **Reports.** Generated from one data module so IDs, counts and lines cannot drift between the four pages; every diff is asserted to reproduce both file sides exactly.

### 17.4 Findings ledger (provisional until Mode E)

Severity is business impact, not fix size. "Held back" means the fix needs an answer or an approval first (Section 17.6).

{chr(10).join(led)}

**Drift register**

{chr(10).join(dx)}

**Schema questions for Docs & Comms (action; response codes: Already resolved / Known (to-do) / Intentional / Genuine gap)**

{chr(10).join(sq)}

### 17.5 Proposed versions

{chr(10).join(pv)}

{chr(10).join(fx)}

### 17.6 Held back (recommended, not applied)

{chr(10).join(hd)}

### 17.7 Decisions in force (W2b, Jeff 25.11.2026 unless stated)

- Reports split by transaction type with a summary overview; schema questions in their own section as an action for Docs & Comms; one side-by-side example per repeated defect (Section 5, D21 to D23).
- Samples chosen by attribute coverage (D24); the two MTA payloads were added to show how the premises index changes.
- Narrowed approach (24.11) stands: every template gets a code review and fixes; drift is targeted. W2b ran the NB, MTA and renewal reviews with BX as baseline and LB compared.
- LB 1.0.0.1 is the deployed LB version; `Renewal_Invitation_Schedule__1_.xsd` is the renewal contract; the NB policy schedule uses `New_Business_Schedule_DT`; the LB templates use the `_DT` set (working reading, SQ-19).
- IDs continue from the ledger in Section 16. Next-version names follow the W2a pattern (BX `1_5_0_1`, `1_0_0_1`; LB `1_0_0_2`). Released files are never edited in place.
- Mapping variations are flagged once, not resolved (D13): `AnnualPremiumTax` source, `BrokerAccountNumber` source, `RenewalDate` source and format, two BX mapping meanings, LB field names.

### 17.8 Open items: status at the close of W2b

| Topic | Status |
|---|---|
| Mode E verification of the W2b reports and proposed versions | **Open.** Run in a fresh chat (Section 18.1) |
| `renewalinvitationschedule-wodv` (1.1.0.0) | **Closed.** Reviewed from a chat copy (checksum `4880eb3bfd`); still to be added to the project |
| A current payload with wall and roof construction populated | **Open.** Settles DC-X-15 and DC-BX-83 |
| Docs & Comms answers to SQ-1 to SQ-19 | **Open.** Several held-back fixes wait on them (SQ-2, SQ-3, SQ-13, SQ-18) |
| Integration: GetEndorsements reshape; where the renewal arrays arrive; which invitation variant runs live; UTS-19331 deployment; clause index model after a removal | **Open.** One correlated BX renewal run and a premise-removal MTA with its response settle most of it |
| Host: DotLiquid version and syntax level; host tests 9 to 13 | **Open.** Third party, awaited |
| LB policy identifier | **Open.** Waits on SQ-18 |
| Real S1 payload, real BX NB payload for the multi-premises policy, real LB NB payload, policy-level `Current*` arrays | **Open.** Labelled synthetic variants were used |
| LB data dictionary | **Open, not blocking** |
| Approval owner for the D&O example outputs (S13) | **Closed in practice.** The three D&O examples validate against the `_DT` XSDs; their status is still "supplied", for Docs & Comms to confirm (SQ-1) |
| Drift spot-test pair (24.11 proposal) | **Done in effect.** NB, MTA and renewal were all compared; the NB policy pair was included |
| `All_APIs_DeltaMaps` tab | **Open, not blocking** |

### 17.9 Corrections to earlier statements

- The first count of wrong-type `Yes`/`No` defaults (10 in 6 templates, in the NB working note) missed multi-line emits; the corrected count was **18 in 7 templates** (BX 5, LB 13), and is **20 in 8** (BX 7, LB 13) now that the without-DeltaView invitation is in scope.
- The LB templates have no premises or multi-item logic at all (zero `P-LB-PREMISES` hits). An early working statement that the LB path produced `multiItem` errors was wrong: those errors came from the BX templates only.
- Line numbers for DC-BX-79 were first copied across templates and were wrong in four; all cited lines in the reports were then checked against the files.
- The renewal XSD error counts rise after the `TotalLastYearPremium` fix. This is not a regression: fixing the element order lets validation reach errors already present (proved in the renewal report).
- The W2b draft reports cite "programme ref 17.2" (SQ-6) and "programme ref 17.5" (SQ-19). These mean **v10** Sections 17.2 (envelope) and 17.5 (the LB schema reading); in v11 see SQ-6, SQ-19 and Section 17.8. Fix the wording when the reports are reissued as v1.1.
- The without-DeltaView renewal invitation was first reported as not found. The file attached several times was the renewal schedule `-wodv`, byte-identical to the project copy; the invitation (checksum `4880eb3bfd`) arrived last and was reviewed. Its review extended twelve findings, added drift item DC-X-15 and one proposed version, and changed no finding count.
- A first reading of the wall and roof construction field names looked like a defect. The data dictionary shows the plain names are the dictionary's and `_def` is a default or derived helper, so it is recorded as a choice to confirm (DC-X-15, DC-BX-83), not a High finding.
- The first W2b plain-terms texts overstated "no valid output changes" and the number of fixes per template; both were corrected against the data.

'''
S18='''18. Next steps and project clean-up

### 18.1 Do next, in order

1. **Mode E on W2b, in a fresh chat** (liquid-verify; new test cases, not the audit\'s). Give it: `W2b_findings_v1_1_251126.json`, the four W2b reports (v1.1), the eleven released templates and the eleven proposed templates (unzipped), the samples and the six chat-only inputs (Section 18.2), the `_DT` and renewal XSDs, and this file. Output: a verdict per finding, amendments listed separately, and a stated confidence. Then issue the reports as v1.2 (never over v1.1).
2. **Send the Docs & Comms action list** (SQ-1 to SQ-19) and the integration-owner list (Section 10); record both in Questions Log v4 (not yet built).
3. **Run the host tests** 9 to 13 (Section 15) once the Function App configuration is available; they settle `DC-LB-55`, `DC-BX-70`, `DC-BX-71`, `DC-BX-79`, `DC-BX-85` and `DC-BX-90`.
4. **Add `renewalinvitationschedule-wodv`** to the project (the chat copy was used).
5. **Next waves.** W3 (Radar), then W4 (BX-only templates), then W1 (LexisNexis, MDM, Sparta, Salesforce) last, per the Review Plan. Hold the renewal Radar payload `TestExp_payload_VDS9FP-3_2_1-RNL_...` for W3. Apply Section 0 and the W2b method (Section 17.3) to each wave.
6. **Round 2** (performance and optimisation) for Radar, Docs & Comms, DeltaView and ABS, plus the 158 `perf-candidate` loop rows in `09-loops.csv`.

### 18.2 Add to the project (not there at the start of the W2b chat)

| File | Why |
|---|---|
| `Liquid_Programme_Reference_v11_251126.md` | This file |
| `BX_BX30132816-GetEndorsements_NB-VDS9FP.json`, `BX_BX30132816-GetEndorsements_MTA-GH9YLS.json` | Real GetEndorsements responses; DC-BX-79 and the premises tests rest on them |
| `BX_GetEndorsementContent_API.yaml` | The OTB contract for the same response |
| `BX_RNL-Quote_G8WMYD.json` | The natural renewal payload; DC-BX-85 rests on it |
| `DT_Integration_Clause_Array_Fl.md` | The clause-array note (secondary; label it so) |
| `dc-completecomputer-renewalinvitationschedule-wodv-transform-request.liquid` | The without-DeltaView invitation, reviewed from a chat copy; a file added mid-chat is not visible in that chat |
| The eleven `*_PROPOSED_*.liquid` files, unzipped | A zip cannot be read from project knowledge |

In the project at the start of the W2b chat: `W2b_findings_v1_0_251126.json` (superseded by `W2b_findings_v1_1_251126.json`, to be added) and the W2b working notes (MTA v0_2, MTA quote v0_1 and v0_2, NB v0_1 and v0_2). The HTML reports, the zip and the scripts stay in your repo.

### 18.3 Remove once v12 is saved

`Liquid_Programme_Reference_v8_241126.md`, `v9`, `v10`, `v11`; `W2b_findings_v1_0_251126.json`; `W2b_Preflight-Checklist_v1_0_241126.md`; `Mid_Term_Adjustment_Schedule__2_.xsd`; `Renewal_Invitation_Schedule_6-5_xsd.txt`; `dc-completecomputer-mta-confirmation-transform-request.liquid`; the W2b working notes (superseded by the reports and the findings JSON; the NB note carries the superseded default count). Keep for W3: Review Plan v1.2, Guide v1.4, this file, Questions Log v3, the MTA evidence file, the prep-pack files, the dictionary and lineage map.

### 18.4 Close-out of W2b

When Mode E is done and the reports are issued: load the findings into `findings/W2b.json`, update memory, save the proposed templates and the scripts to the repo, then clear the W2b inputs out of project knowledge (keep this file and the schemas and examples until the Docs & Comms answers arrive).

'''
# ---------------------------------------------------------------- document history
hist=S['Document history']
hist=hist.rstrip('\n')+"\n| v11_251126 | 25.11.2026 | W2b reviewed. Section 17 is now the W2b result (findings ledger, drift register, schema questions, proposed versions, held-back items, decisions, open items, corrections); Section 18 is the plan after W2b and the project clean-up. Adds D21 to D24, the W2b watch-list items (Section 9), engine and XSD facts (13.4), lessons 16 to 25 (Section 14), host tests 9 to 13 (Section 15) and the W2b method (17.3). Section 5 is now settled. Updates Sections 0, 1, 2, 3, 6, 10, 11 and 16 |\n"
hist=hist.rstrip('\n')+"\n| v12_251126 | 25.11.2026 | Adds the without-DeltaView renewal invitation (1.1.0.0, reviewed from a chat copy): 11 templates, 11 proposed versions, 15 drift items (new DC-X-15, wall construction percentage source), wrong-type defaults now 20 in 8 templates. Finding IDs and counts unchanged (37). W2b reports reissued as v1.1, findings JSON v1_1, proposed templates v1_1. Adds lessons 26 and 27, corrects the earlier not-found statement, and updates Sections 1, 2, 6, 9, 10, 11, 16, 17 and 18\n"
S['Document history']=hist
S['17']=S17; S['18']=S18
# ---------------------------------------------------------------- assemble
final=['0','1','2','3','4','5','6','7','8','9','10','11','12','13','14','15','16','17','18','Document history']
parts=[H.rstrip('\n')]
for k in final:
    body=S[k].rstrip('\n')
    # headings: sections 0-18 as '## N. title'
    parts.append('\n## '+body+'\n')
text=''.join(parts)
# ensure horizontal rules between big sections where v10 had them are preserved inside bodies; fine
open(OUT,'w',encoding='utf-8').write(text)
print('written',len(text),'chars;',text.count('\n'),'lines')
~~~~

