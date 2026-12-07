"""Build the AI reference file for the liquid template audit (Round 1) from the project sources. Read only on every input.
Canonical status, severity and counting come from overview-data_v0.7_071226.json (the dataset behind the Summary Overview Report v1.1).
Detail (defect text, evidence, fix, files and lines, classification) comes from each report's own source:
  W2a  build/work/w2a.json (parsed from DC-W2a_code-audit_v1_1_241126 HTML)   W2b  Alt_Sys_Outputs/W2b_findings_v1_1_251126.json
  AOMS findings/AOMS-BX-defect-resolution-review-1.1.md (N1-N22; section 2 legacy register)
  W3   findings/W3.json     ABS-B/ABS-P/W1-A/W1-L/W4  findings/*.json     host tests  standalone/data_*.py (ht=[...])
Derived search aids (symptom tags, transaction tags, field tokens, search terms) are keyword matches, labelled as derived.
Run: python3 -I build_ai_reference.py"""
import json, re, csv, ast, html, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent; REF = HERE.parent; ROOT = REF.parent   # the audit folder (holds Alt_Sys_Outputs/)
VERSION, DATE = 'v1.0', '07.12.2026'
OUT = HERE / f'AI-REF_Liquid-Audit-Findings_{VERSION}_071226.md'
assert not OUT.exists(), f'{OUT.name} exists; bump the version'
D = json.loads((REF / 'Report_design/stakeholder-overview/overview-data_v0.7_071226.json').read_text())
C = collections.Counter

# ------------------------------------------------------------------ text helpers
def txt(x):
    """HTML fragment -> plain text; <code> kept as backticks."""
    if x is None: return ''
    if isinstance(x, (list, tuple)): x = '; '.join(map(str, x))
    x = str(x)
    x = re.sub(r'<code>(.*?)</code>', lambda m: '`' + m.group(1) + '`', x, flags=re.S)
    x = re.sub(r'<br\s*/?>', ' | ', x); x = re.sub(r'<[^>]+>', '', x)
    return re.sub(r'\s+', ' ', html.unescape(x)).strip()
def one(x): return txt(x).replace('\n', ' ')

# ------------------------------------------------------------------ canonical dataset
F = D['findings']; assert len(F) == 270 and sum(f['counted'] for f in F) == 263
CNT = [f for f in F if f['counted']]; DUP = [f for f in F if not f['counted']]
assert C(f['sev'] for f in CNT) == {'Blocking': 1, 'High': 51, 'Medium': 113, 'Low': 98}
AREA = {a['id']: a['short'] for a in D['areas']}; FAM = {x['id']: x['name'] for x in D['families']}
PT = {p['id']: p for p in D['problemTypes']}; REP = {r['id']: r for r in D['reports']}
GRP = {'UA': 'User access & broker accounts', 'PE': 'Pricing & enrichment', 'UW': 'Underwriting', 'DC': 'Docs & comms', 'CRM': 'Contracts & CRM', 'NG': 'Not yet grouped'}
FIXS = {'Example fix provided': 'Example fix, not deployed', 'Fix described, no example': 'Fix described, no example', 'Recommended action': 'Recommended action (owner confirmation or host test first)',
        'Closed or accepted by owner': 'Closed / accepted by owner', 'Open': 'Open (no fix position)'}
PROD = {'CC': 'BX (Complete Computers)', 'D&O': 'LB (Directors & Officers)', 'Both': 'BX and LB (shared template code)'}
ALLIDS = {f['id'] for f in F}

# ------------------------------------------------------------------ detail sources
DET = {}
def put(i, **k):
    assert i not in DET, ('duplicate detail', i); DET[i] = k
def files_of(lst, prod):
    return [f"{prod}: {x['file']} v{x['version']} L{x['lines']}" for x in (lst or [])]
JSON_SRC = {}
for fn in ('ABS-booking.json', 'ABS-policy.json', 'W1-account.json', 'W1-lexisnexis.json', 'W4.json'):
    J = json.loads((REF / 'findings' / fn).read_text()); JSON_SRC[fn] = J
    for r in J['findings']:
        put(r['id'], defect=txt(r['text']), evidence=txt(r.get('ev')), fix=txt(r.get('fix')), cls=r.get('cls', ''), pattern=r.get('pat', ''),
            host=r.get('host', ''), src_status=r.get('status', ''), where=files_of(r.get('bx'), 'BX') + files_of(r.get('lb'), 'LB'),
            src=f"findings/{fn} ({J['report']})", flag=txt(r.get('flag', '')))
W3 = json.loads((REF / 'findings/W3.json').read_text())
for r in W3['findings']:
    if r['id'] in DET: continue
    put(r['id'], defect=txt(r['finding']), impact=txt(r.get('impact')), evidence=txt(r.get('evidence')), fix=txt(r.get('recommendation')),
        fix_version=txt(r.get('fix_version')), cls=r.get('code', ''), pattern=r.get('pattern', ''), host=r.get('runtime', ''), src_status=r.get('status', ''),
        where=[f"{r['product']}: {r['template']} | lines: {r['lines']}"], src='findings/W3.json (Radar W3 v1.2_071226)', layer=str(r.get('layer', '')))
W2B = json.loads((ROOT / 'Alt_Sys_Outputs/W2b_findings_v1_1_251126.json').read_text())
for k, v in W2B['findings'].items():
    where = [f"{tx}: {c} L{ln}" for tx, lst in v['where'].items() for c, ln in lst]
    put(k, defect=txt(v['text']), evidence=txt(v.get('ev')), fix=txt(v.get('fix')), cls=v.get('cls', ''), host=v.get('host', ''), src_status=v.get('status', ''),
        where=where, fix_ref=(f"{v['applied']} (applied in a W2b PROPOSED next version)" if v.get('applied') else ''), src='Alt_Sys_Outputs/W2b_findings_v1_1_251126.json (W2b v1.1 25.11.2026, work system)',
        layer=str(v.get('layer', '')))
for r in json.loads((REF / 'Report_design/stakeholder-overview/build/work/w2a.json').read_text()):
    put(r['id'], defect=txt(r['finding']), evidence=txt(r['evidence']), fix=txt(r['fix']), host=r.get('runtime', ''), src_status=r.get('status', ''),
        where=[f"{r['product']}: {r['template']}" + (f" L{r['lines']}" if r.get('lines') else '')], group=r.get('group', ''),
        src='Report_design/stakeholder-overview/build/work/w2a.json (parsed from DC-W2a_code-audit_v1_1_241126, work system)')
AOMS_MD = (REF / 'findings/AOMS-BX-defect-resolution-review-1.1.md').read_text()
for line in AOMS_MD.splitlines():
    m = re.match(r'^\| \*\*(N\d+)\*\* \|(.*)$', line)
    if not m: continue
    c = [x.strip() for x in re.split(r'(?<!\\)\|', m.group(2))][:5]
    put(m.group(1), severity_src=c[0], where=[f'BX: {c[1]}'], defect=c[2].replace('\\|', '|').replace('**', ''), evidence=c[3], fix=c[4].replace('\\|', '|'),
        src='findings/AOMS-BX-defect-resolution-review-1.1.md (AOMS review 1.1, 19.11.2026)')
missing = sorted(ALLIDS - set(DET)); assert not missing, missing

# ------------------------------------------------------------------ actions: owner questions + host tests
def expand(s):
    """'ABS-B12, B21' / 'DC-BX-35, 47, 65; DC-BX-26' -> known IDs; unknown tokens returned separately."""
    ids, rest, base = [], [], ''
    for tok in re.split(r'[,;]|\band\b|\(|\)', s or ''):
        tok = tok.strip().strip('.')
        if not tok: continue
        m = re.match(r'^([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*?-)([A-Z]*\d+)$', tok)
        if tok in ALLIDS or tok in DRIFT_IDS:
            ids.append(tok); base = m.group(1) if m else base; continue
        if base and re.match(r'^[A-Z]*\d+$', tok):
            for cand in (base + tok, base + tok.zfill(2)):
                if cand in ALLIDS or cand in DRIFT_IDS: ids.append(cand); break
            else: rest.append(tok)
            continue
        rest.append(tok)
    return ids, rest
DRIFT_IDS = {x['id'] for x in D['drift']}
ACT = []   # dict(id, kind, owner, text, related_ids, related_raw, report)
W2A_HTML = (ROOT / 'Alt_Sys_Outputs/DC-W2a_code-audit_v1_1_241126 (2).html').read_text()
i = W2A_HTML.find('<h3>Decisions and questions by owner</h3>'); seg = W2A_HTML[i:W2A_HTML.find('</table>', i)]
n = 0
for r in re.findall(r'<tr>(.*?)</tr>', seg, re.S):
    c = re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)
    if len(c) != 3: continue
    n += 1; ids, raw = expand(txt(c[2]).replace('LB twins', ''))
    ACT.append(dict(id=f'W2A-Q{n}', kind='owner confirmation', owner=txt(c[0]), text=txt(c[1]), ids=ids, raw=txt(c[2]), report='W2a'))
assert n == 11, n
for q in W2B['schema_questions']:
    rel = ' '.join(str(v) for k, v in q.items() if k not in ('id', 'question'))
    ids, _ = expand(', '.join(re.findall(r'DC-(?:BX|LB)-\d+', q['question'] + ' ' + rel)))
    ACT.append(dict(id=q['id'], kind='owner confirmation (schema question)', owner=txt(q.get('owner', 'Docs & Comms contract owner')), text=txt(q['question']), ids=ids, raw=txt(rel), report='W2b'))
for q in W3['contract_questions']:
    ids, _ = expand(q['related']); ACT.append(dict(id=q['id'], kind='owner confirmation', owner=q['owner'], text=txt(q['question']), ids=ids, raw=q['related'], report='W3'))
for q in W3['host_tests']:
    ids, _ = expand(q['settles']); ACT.append(dict(id=q['id'], kind='host test', owner='Function App owner', text=txt(q['test']), ids=ids, raw=q['settles'], report='W3'))
RMAP = {'ABS-booking.json': 'ABS-B', 'ABS-policy.json': 'ABS-P', 'W1-account.json': 'W1-A', 'W1-lexisnexis.json': 'W1-L', 'W4.json': 'W4'}
for fn, J in JSON_SRC.items():
    for q in J['questions']:
        qid, owner, text, rel = q[:4]; ids, _ = expand(txt(rel))
        ACT.append(dict(id=qid, kind='owner confirmation', owner=owner, text=txt(text), ids=ids, raw=txt(rel), report=RMAP[fn]))
DATAPY = {'data_absb.py': 'ABS-B', 'data_absp.py': 'ABS-P', 'data_account.py': 'W1-A', 'data_lexis.py': 'W1-L', 'data_w4.py': 'W4'}
for fn, rep in DATAPY.items():
    tree = ast.parse((REF / 'standalone' / fn).read_text())
    hts = [ast.literal_eval(k.value) for node in ast.walk(tree) if isinstance(node, ast.Call) for k in node.keywords if k.arg == 'ht']
    assert len(hts) == 1, (fn, len(hts))
    for j, (test, settles) in enumerate(hts[0], 1):
        ids, _ = expand(settles); ACT.append(dict(id=f'HT-{rep}-{j}', kind='host test', owner='Function App owner', text=txt(test), ids=ids, raw=settles.strip(), report=rep))
own = C(a['report'] for a in ACT if a['kind'].startswith('owner')); hst = C(a['report'] for a in ACT if a['kind'] == 'host test')
CAT = {r['id']: (r['questions'], r['hosttests']) for r in D['reports']}
for rid, (q, h) in CAT.items():
    assert own.get(rid, 0) == q and (hst.get(rid, 0) == h or rid == 'W3'), (rid, own.get(rid), q, hst.get(rid), h)
assert sum(own.values()) == 79
ACT_BY = collections.defaultdict(list)
for a in ACT:
    for i in a['ids']: ACT_BY[i].append(a['id'])

# ------------------------------------------------------------------ derived tags
SYM = [('INVALID_JSON', r'invalid json|not valid json|json is only valid|trailing comma|breaks the json|a quote breaks|gives invalid|is invalid json'),
       ('INVALID_XML', r'ill-formed|not well-formed|well-formed|invalid xml|breaks the xml|xml request'),
       ('XSD_OR_CONTRACT', r'\bxsd\b|contract|specification|schema'),
       ('UNESCAPED_TEXT', r'escap|double quote|quote mark|a quote |ampersand|typed text|free text|special character'),
       ('VALUE_MISSING_OR_BLANK', r'\bblank\b|\bempty\b|missing|never sent|not sent|never print|dropp|\bdrops\b|absent|left out|\bnull\b|\bnil\b|never reach|do not reach'),
       ('WRONG_FIELD_OR_VALUE', r'does not exist|do not exist|wrong (?:attribute|field|value|address|premise)|instead of|where the policy number belongs|reads? a different|different shape|mismatch'),
       ('DATE_TIME', r'date-?time|timestamp|\bhh\b|12-hour|time zone|\butc\b|clock|date format|yyyy|numeric date|date type|dates? (?:sent|where)|wrong date|\bdates? (?:is|are) (?:wrong|blank|missing)|both dates|loss date'),
       ('NUMBER_OR_TYPE', r'raw number|as a number|as text|\bstring\b|numeric|decimal|concatenat|text treated|\btyped as\b'),
       ('ROUTING_NO_FALLBACK', r'no (?:terminal )?else|fallback|falls? through|routing|unrouted|documenttype|filename'),
       ('SILENT_FAILURE', r'silent|status:? success|with no error|no error is raised|no error raised|still succeeds'),
       ('HOST_SYNTAX_LEVEL', r'level 2[012]|syntax level|whitespace|\btrims?\b'),
       ('HOST_INPUT_SHAPE', r'input shape|binding|function app input|wrapper|base64|decode'),
       ('HOST_FILTER_NAMING', r'naming convention|filter naming|lowercase filter|csharp'),
       ('SEQUENCE', r'out of sequence|transaction sequence|order of its input'),
       ('LIST_VS_SINGLE', r'single (?:message|item|capstone|transaction)|read as a list|object or list|one item|single characters|as an object'),
       ('DEFAULT_VALUE', r'default'),
       ('HARD_CODED', r'hard-?coded'),
       ('COPIED_CODE', r'copied|copy of'),
       ('VERSION_CONTROL', r'version (?:change|number|header)|without a version|last modified|header'),
       ('PERFORMANCE', r'performance|quadratic|super-linear|render time'),
       ('DEAD_GATE_OR_CHECK', r'\bdead\b|can never|never (?:true|run|fire)|cannot work|\bgate\b')]
TX = [('NB', r'\bnb\b|new ?business|newbusiness|\bnbq?\b'), ('MTA', r'\bmtaq?\b|mid-?term'), ('RENEWAL', r'renewal'), ('REINSTATEMENT', r'reinstat'),
      ('CANCELLATION', r'cancel'), ('QUOTE', r'\bquote'), ('CLAIMS', r'\bclaims?\b'), ('PAYMENT', r'instalment|payment|paycol'), ('BROKER_AGENT', r'broker|\bagent|agency|sparta|uamc'),
      ('DOCUMENT_EMAIL', r'\bemail|document|schedule|aoms|letter')]
STOP = set('''DotLiquid LexisNexis DeltaView SmartComms Salesforce JavaScript CompleComputers CompleteDirectorsAndOfficers Function Logic Apps PROPOSED
JSON XML XSD NB MTA BX LB CC NA OK PAS ABS AOMS UAMC MDM Radar Sparta Paycol Instanda BA CoE TODO ACME DotLiquid20 DotLiquid21 DotLiquid22'''.split())
LIQ = set('''split join replace remove append prepend default escape assign capture endcapture if elsif else endif for endfor unless endunless case when endcase
strip strip_newlines downcase upcase size first last plus minus times divided_by floor round date break forloop index true false null nil and or contains
with_index modulo truncate slice url_encode json raw comment endcomment Split Downcase Append'''.split())
def tokens(*parts):
    s = ' '.join(p for p in parts if p); out = []
    for code in re.findall(r'`([^`]+)`', s):
        out += [t for t in re.findall(r'[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*', code) if len(t) >= 4 and t not in LIQ and (re.search(r'[A-Z_.]', t[1:]))]
    out += re.findall(r'\b(?:IN|OUT)_[A-Za-z0-9_]+\b', s)
    out += re.findall(r'\b[a-z]+[A-Z][A-Za-z0-9]*\b|\b[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]*)+\b', s)
    seen, res = set(), []
    for t in out:
        t = t.strip('.')
        if (t in STOP or t in LIQ or t.lower() in seen or len(t) < 4 or re.fullmatch(r'[A-Z]{2,}-[A-Z]+', t) or t.endswith('_')
                or (re.fullmatch(r'[A-Z0-9]+', t) and re.search(r'\d', t)) or re.match(r'(dd|yyyy|MM|hh)[A-Za-z]', t)): continue   # no sample refs, prefixes or format strings
        seen.add(t.lower()); res.append(t)
    return res[:16]
def tags(rules, s): return [k for k, rx in rules if re.search(rx, s, re.I)]
LIQRX = r'[A-Za-z0-9_\-.&]+\.liquid'
def file_list(f, det):
    names = re.findall(LIQRX, f['file'] or '')
    m = re.match(r'As stated in the [^:]+:\s*(.*)', f['file'] or '')
    if m:   # 'As stated in the X audit: 5 LB email bodies: a, b (mta-conf L49, ...)' -> template short names only
        for x in re.split(r'[;,()]', m.group(1)):
            x = re.sub(r'\s+L\d.*$', '', x.split(':')[-1].strip())
            if x and ' ' not in x and len(x) > 2 and not re.match(r'^(L\d|absent)', x): names.append(x)
    for w in det.get('where', []): names += re.findall(LIQRX, w)
    out = []
    for n_ in names:
        n_ = re.sub(r'\s+L\d.*$', '', n_.strip())   # drop line references
        if n_ and n_ not in out: out.append(n_)
    return out

# ------------------------------------------------------------------ build records
REP_ORDER = [r['id'] for r in D['reports']]
def rec(f):
    d = DET[f['id']]; p = PT[f['pt']]
    blob = re.sub(r'`[^`]*`', ' ', ' '.join([f['title'], d.get('defect', ''), d.get('impact', '')]))   # prose only: code spans and the area name do not drive symptom tags
    files = file_list(f, d)
    sym = tags(SYM, blob); tx = tags(TX, blob + ' ' + (f['part'] or '') + ' ' + ' '.join(files))
    toks = tokens(d.get('defect', ''), d.get('fix', ''), f['title'])
    rep = REP.get(f['rep'], {})
    return dict(f=f, d=d, p=p, files=files, sym=sym, tx=tx, toks=toks, rep=rep, acts=sorted(set(ACT_BY.get(f['id'], []))))
R = {f['id']: rec(f) for f in F}

SYSTEM = lambda f: f"{AREA[f['area']]} / {f['part']}" if f['part'] and f['part'] not in AREA[f['area']] else AREA[f['area']]
def stem(n_): return re.sub(r'\.liquid$', '', n_)
def search_terms(r):
    f = r['f']; out = [f['id']] + list(f['aliases'])
    out += [stem(x) for x in r['files'][:4]] + r['toks'][:6]
    phr = {'INVALID_JSON': 'invalid JSON', 'INVALID_XML': 'not well-formed XML', 'UNESCAPED_TEXT': 'special character / quote / ampersand', 'VALUE_MISSING_OR_BLANK': 'missing or blank value',
           'DATE_TIME': 'date or time format', 'HOST_SYNTAX_LEVEL': 'DotLiquid syntax level', 'SEQUENCE': 'out of sequence', 'SILENT_FAILURE': 'status success but data missing',
           'ROUTING_NO_FALLBACK': 'document not routed', 'NUMBER_OR_TYPE': 'number or text type', 'LIST_VS_SINGLE': 'single item vs list', 'WRONG_FIELD_OR_VALUE': 'wrong value'}
    out += [phr[t] for t in r['sym'] if t in phr][:4]
    res = []
    for x in out:
        if x and x not in res: res.append(x)
    return res

def block(r):
    f, d, p = r['f'], r['d'], r['p']
    L = [f"### {f['id']}", '```yaml' if False else '']
    kv = [('id', f['id']), ('aliases', ', '.join(f['aliases']) or '-'), ('counted_in_overview', 'yes' if f['counted'] else f"no - duplicate of {f['dupOf']}"),
          ('title', f['title']), ('severity', f['sev']), ('severity_label', f['sevNote'] or '-'), ('fix_recommended', 'yes' if f.get('fixRec') else 'no'),
          ('fix_status', FIXS[f['action']]), ('product', PROD[f['product']]), ('system', SYSTEM(f)), ('api_group', GRP[f['grp']]), ('review_area', AREA[f['area']]),
          ('report', f"{f['rep']} - {r['rep'].get('name', '')} {r['rep'].get('version', '')} {r['rep'].get('date', '')} (held: {'project repository' if r['rep'].get('where', '').startswith('Here') else r['rep'].get('where', '')})"),
          ('problem_type', f"{f['pt']} {p['name']} ({p['tech']})"), ('family', FAM[p['fam']]), ('pattern', d.get('pattern') or '-'),
          ('classification', d.get('cls') or '-'), ('host_scope', f['host']), ('evidence', d.get('evidence') or '-'), ('source_status', d.get('src_status') or '-'),
          ('files', '; '.join(r['files']) or f['file']), ('where', ' || '.join(d.get('where', [])) or '-'),
          ('defect', d.get('defect') or '-')]
    if d.get('impact'): kv.append(('impact', d['impact']))
    if d.get('flag') or f.get('flag'): kv.append(('compliance_flag', txt(d.get('flag') or f.get('flag'))))
    kv += [('fix', d.get('fix') or ('none proposed yet: awaits the recommended action (see related_actions)' if f['action'] == 'Recommended action' else '-'))]
    if d.get('fix_version'): kv.append(('fix_target_version', d['fix_version']))
    if d.get('fix_ref'): kv.append(('fix_ref', d['fix_ref']))
    kv += [('related_actions', ', '.join(r['acts']) or '-'), ('symptom_tags_derived', ', '.join(r['sym']) or '-'), ('transaction_tags_derived', ', '.join(r['tx']) or '-'),
           ('field_tokens_derived', ', '.join(r['toks']) or '-'), ('search_terms', ' | '.join(search_terms(r))), ('source', d['src'])]
    return f"### {f['id']}\n" + '\n'.join(f'- {k}: {one(v) if k not in ("defect", "fix", "impact") else v}' for k, v in kv) + '\n'

# ------------------------------------------------------------------ indexes
def idx(keyf):
    m = collections.defaultdict(list)
    for r in R.values():
        if not r['f']['counted']: continue
        for k in keyf(r): m[k].append(r['f']['id'])
    return m
SEVK = {'Blocking': 0, 'High': 1, 'Medium': 2, 'Low': 3}
def ordered(ids): return sorted(set(ids), key=lambda i: (SEVK[R[i]['f']['sev']], i))
def fmt_ids(ids): return ', '.join(f"{i}[{R[i]['f']['sev'][0]}]" for i in ordered(ids))

out = []
W = out.append
nC = len(CNT)
W(f'''---
doc: AI reference - liquid template audit findings (Round 1), Complete Computers (BX) and Directors & Officers (LB)
doc_id: AI-REF-LIQ-AUDIT
version: {VERSION}
date: {DATE}
companion_report: Summary-Overview-Report_v1.1_071226.html (dataset overview-data_v0.7_071226)
templates_as_at: 14.11.2026 (official delivery repository copies; later deployments not seen)
samples_up_to: 07.12.2026
records: {len(F)} findings ({nC} counted + {len(DUP)} duplicates), {len(D['drift'])} cross-product items, {len(ACT)} recommended actions, legacy May 2026 register, pending reports
generated_by: _reference/ai-reference/build_ai_reference.py (do not hand-edit; rebuild)
audience: AI assistant on the work system, used to match Jira issues to audit findings
---

# 0. INSTRUCTIONS FOR THE AI USING THIS FILE

## 0.1 Purpose
Match Jira bugs, incidents and stories to defects found by the Round 1 liquid template audit of the Azure middleware (Instanda Quote & Buy and PAS integrations). For each Jira issue, decide which findings could explain it, how strongly, and what to check next.

## 0.2 Matching procedure (apply in order; stop at the first STRONG match, but list all plausible ones)
1. EXACT ID: the issue text contains a finding ID, alias or legacy ID (sections 3.5 and 9). -> STRONG.
2. TEMPLATE FILE: the issue names a .liquid file or template (section 3.3). -> STRONG if the symptom also matches; else POSSIBLE.
3. FIELD/ATTRIBUTE: the issue names a field in `field_tokens_derived` (section 3.4) and the system matches. -> POSSIBLE; STRONG if the symptom and the trigger also match.
4. SYMPTOM + SYSTEM + PRODUCT: e.g. "invalid JSON" + "LexisNexis" + "D&O" (sections 3.1, 3.2). -> POSSIBLE.
5. SYMPTOM ONLY: -> WEAK. Report it only as a lead.
Always check `product` (BX = Complete Computers, LB = Directors & Officers; "shared" = same code in both) and `transaction_tags_derived` (NB, MTA, renewal, reinstatement, cancellation and so on) against the issue.

## 0.3 Output format to use when reporting a match
`<Jira key> -> <finding ID> | match: STRONG/POSSIBLE/WEAK | matched on: <ID/file/field/symptom> | severity: <sev> | finding status: <fix_status> | next step: <related action or fix>`

## 0.4 Caveats (must be stated with any match)
- Evidence is local: findings were reproduced on DotLiquid 2.3.260 on a local copy ("proven (local)"), not on the host. The host (Function Apps since 01.11.2026; Logic Apps before) is configured by a third party and its settings are unconfirmed.
- Template versions are those as at 14.11.2026. A fix may have been deployed since. Check the deployed version before concluding.
- Status is as at {DATE}. "Example fix, not deployed" means an example exists in the report; it is not the prescribed fix and is not deployed.
- Duplicates (section 5) are the same defect raised twice: report the canonical ID.
- Reports R11, R12, R13 and R15 (work system) are NOT in this file's findings (section 10). A Jira issue on D&O ABS, the D&O MTA policy schedule 1.0.0.5 or Radar request pairs may match those.
- Fields marked `_derived` are keyword matches made by the build script, not audit statements. Use them to search, not as evidence.
- Sample data in this project is stub data with no relation to real people (decision D14).

# 1. ENUMERATIONS

## 1.1 Severity (project scale; every report uses it)
''')
for s in D['severityScale']:
    W(f"- {s['k']}: {s['tech']} (plain: {s['plain']})")
W('''- Blocking label: "Blocking – urgent confirmation on host system required". Carried by PAY-BX-01 (rated Blocking) and by ABS-B12 and ABS-P9 (rated High; re-rated once the host DotLiquid syntax level is known).
- Rating practice note: output that breaks only for particular input (e.g. a quote mark in a typed name) is mostly rated High, some Medium. The scale wording for High does not describe these; treat severity as the audit's rating, not a re-derivation.
- Tie-break (D31): a wrong value sent is Blocking; a missing value is High.

## 1.2 Fix status
''')
for k, v in D['actionPlain'].items():
    W(f"- {FIXS[k]}: {v}")
W('- fix_recommended = yes: rated High or above and not closed; fix needed as soon as possible.')
W('''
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
''')
for p in D['problemTypes']:
    W(f"- {p['id']} {p['name']} | family: {FAM[p['fam']]} | technical: {p['tech']} | {p['desc']}")
W('''
## 1.7 Product and system codes
- BX = Complete Computers (CC), baseline. LB = Directors & Officers (D&O), comparator. Finding ID = <system>-<product>-<n> (e.g. PAY-BX-01 = Paycol, BX, 1). DC = Docs & Comms. RAD = Radar. LN = LexisNexis. MDM, SF = Salesforce, SPA = Sparta, CH = Claims History, PAY = Paycol, DV = DeltaView, PE = Pricing Enrichment, UAMC. ABS-B = ABS booking (createBooking), ABS-P = ABS policy transform (createContract). N1-N22 = AOMS review new defects. X in an ID = cross-product item.
- Transactions: NB new business, NBQ NB quote, MTA mid-term adjustment, MTAQ MTA quote, renewal, renewal invitation, reinstatement, cancellation.
- Host syntax level: DotLiquid setting 20, 21 or 22; some templates give different output by level; the host level is unconfirmed (compliance gap, actions PQ-1/BQ-1).

# 2. SUMMARY (as at the overview v1.1)
''')
sev = C(f['sev'] for f in CNT); act = C(f['action'] for f in CNT)
W(f"- counted findings: {nC} (Blocking {sev['Blocking']}, High {sev['High']}, Medium {sev['Medium']}, Low {sev['Low']}; Critical 0). First reported 270; 7 duplicates.")
W(f"- open: {nC - act['Closed or accepted by owner']}; closed/accepted: {act['Closed or accepted by owner']}; example fix not deployed: {act['Example fix provided']}; fix described: {act['Fix described, no example']}; recommended action first: {act['Recommended action']}; open no position: {act['Open']}; fix_recommended: {sum(f['fixRec'] for f in CNT)}.")
W(f"- products: BX only {sum(f['product']=='CC' for f in CNT)}, LB only {sum(f['product']=='D&O' for f in CNT)}, shared {sum(f['product']=='Both' for f in CNT)}.")
W("- urgent (host confirmation): PAY-BX-01 (Blocking), ABS-B12, ABS-P9 (High, Blocking label, compliance gap).")
W(f"- compliance gap: {D['meta']['complianceGap']['text']} Owner: {D['meta']['complianceGap']['owner']}; actions {', '.join(D['meta']['complianceGap']['actions'])}.")
W('\n## 2.1 Reports (source of each finding)')
for r in D['reports']:
    W(f"- {r['id']}: {r['name']} | {r['version']} {r['date']} | held: {r['where']} | counted {r['counted']} | files: {', '.join(r['files'])}")

# ---- 3 indexes
W('\n# 3. REVERSE INDEXES (counted findings; [B]/[H]/[M]/[L] = severity; most serious first)')
W('\n## 3.1 By symptom tag (derived)')
for k, _ in SYM:
    ids = idx(lambda r: r['sym']).get(k)
    if ids: W(f"- {k} ({len(ids)}): {fmt_ids(ids)}")
W('\n## 3.2 By system / review area')
sysidx = idx(lambda r: [SYSTEM(r['f'])])
for k in sorted(sysidx): W(f"- {k} ({len(sysidx[k])}): {fmt_ids(sysidx[k])}")
W('\n## 3.3 By template file (as named in the reports; W2a/AOMS short names where the report gives only those)')
fidx = idx(lambda r: r['files'])
for k in sorted(fidx, key=str.lower): W(f"- {k}: {fmt_ids(fidx[k])}")
W('\n## 3.4 By field / attribute / code token (derived)')
tidx = idx(lambda r: r['toks'])
for k in sorted(tidx, key=str.lower): W(f"- {k}: {fmt_ids(tidx[k])}")
W('\n## 3.5 Aliases and earlier IDs -> canonical finding')
for f in F:
    for a in f['aliases']: W(f"- {a} -> {f['id']}")
for f in DUP: W(f"- {f['id']} -> {f['dupOf']} (duplicate, not counted)")
W('\n## 3.6 By transaction (derived)')
xidx = idx(lambda r: r['tx'])
for k, _ in TX:
    if xidx.get(k): W(f"- {k} ({len(xidx[k])}): {fmt_ids(xidx[k])}")
W('\n## 3.7 By severity and fix status')
for s_ in ('Blocking', 'High'):
    W(f"- {s_}: " + ', '.join(f"{i} ({R[i]['f']['title'][:60]})" for i in ordered([f['id'] for f in CNT if f['sev'] == s_])))
for a_ in FIXS:
    W(f"- {FIXS[a_]}: {fmt_ids([f['id'] for f in CNT if f['action'] == a_])}")

# ---- 4 records
W('\n# 4. FINDING RECORDS (counted; grouped by report, most serious first)')
for rid in REP_ORDER:
    grp = [f for f in CNT if f['rep'] == rid]
    if not grp: continue
    r0 = REP[rid]; W(f"\n## 4.{REP_ORDER.index(rid) + 1} Report {rid}: {r0['name']} ({len(grp)} findings)\n")
    for f in sorted(grp, key=lambda f: (SEVK[f['sev']], f['id'])): W(block(R[f['id']]))
others = [f for f in CNT if f['rep'] not in REP_ORDER]; assert not others, [f['id'] for f in others]

W('\n# 5. DUPLICATES (same defect raised twice; not counted; full record kept for matching)\n')
for f in DUP: W(block(R[f['id']]))

# ---- 6 drift
W('\n# 6. CROSS-PRODUCT COMPARISON ITEMS (not defects; never counted as findings)')
W(f"- {len(D['drift'])} items. R15 (work system) holds 9 more for Radar requests, not reconciled.")
DRIFT_DET = {}
for r in W3['findings']:
    if r['product'] == 'X': DRIFT_DET[r['id']] = txt(r['finding'])
for fn, J in JSON_SRC.items():
    for x in J['drift']: DRIFT_DET[x['id']] = f"BX: {txt(x.get('bx'))} | LB: {txt(x.get('lb'))} | {txt(x.get('text'))}"
for x in W2B['drift']: DRIFT_DET.setdefault(x['id'], txt(x.get('topic')))
for x in D['drift']:
    W(f"- {x['id']} | area: {AREA.get(x['area'], x['area'])} | class: {x['cls']} | severity: {x.get('sev') or '-'} | {txt(x['title'])} | detail: {DRIFT_DET.get(x['id'], '-')}")

# ---- 7 actions
W('\n# 7. RECOMMENDED ACTIONS (owner confirmations and host tests; open unless stated in the source report)')
W(f"- {sum(a['kind'].startswith('owner') for a in ACT)} owner confirmations, {sum(a['kind'] == 'host test' for a in ACT)} host tests listed (the report catalogue counts 16 host tests: W3 also lists HT-5 (v12), carried in from the programme reference v12, which the catalogue does not count). IDs HT-<report>-<n> and W2A-Q<n> are assigned by this file (the reports number them by position); other IDs are the reports' own.")
for a in ACT:
    W(f"- {a['id']} | report: {a['report']} | type: {a['kind']} | owner: {a['owner']} | {a['text']} | settles/affects: {a['raw']}" + (f" | resolved_ids: {', '.join(a['ids'])}" if a['ids'] else ''))

# ---- 8 fixes
W('\n# 8. EXAMPLE FIXES REGISTER (illustrative; a better fix may be used if it resolves the issue)')
for x in W3['fixes']:
    W(f"- {x['id']} (Radar W3) | findings: {x['findings']} | change: {txt(x['change'])} | risk: {txt(x['risk'])} | target: {txt(x['target'])}")
for k, v in W2B['proposed'].items():
    W(f"- W2b proposed next version: {k} -> {v['proposed']} (v{v['version']}); findings whose fix_ref names an F-code are applied in these files")
W('- All other findings carry their example fix in the `fix` field of their record (section 4).')

# ---- 9 legacy
W('\n# 9. LEGACY DEFECTS RAISED IN MAY 2026 (re-checked against the current templates; may already exist in Jira under these IDs)')
W('\n## 9.1 Radar BX legacy defects (Radar-BX_legacy-defect-status_v1.2_071226)')
t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', (REF / 'reports/Radar-BX_legacy-defect-status_v1.2_071226.html').read_text(), flags=re.S)
nleg = 0
for tb in re.findall(r'<table[^>]*>(.*?)</table>', t, re.S):
    rows = re.findall(r'<tr[^>]*>(.*?)</tr>', tb, re.S)
    cells = lambda r: [txt(c) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)]
    head = cells(rows[0])
    if head[:1] != ['Legacy ID']: continue
    for r in rows[1:]:
        c = cells(r); nleg += 1
        W('- ' + ' | '.join(f'{h}: {v}' for h, v in zip(head + ['Next action'] * (len(c) - len(head)), c)))
assert nleg == 19, nleg
for x in W3['carried_in']:
    W(f"- W3 carried-in {x['id']} | source: {x['source']} | topic: {txt(x['topic'])} | outcome: {txt(x['outcome'])} | status: {x['status']}")
W('\n## 9.2 AOMS BX defects raised in May 2026 (AOMS review 1.1, section 2; status key: FIXED, REMOVED, PARTIAL, OPEN, NOT REPRO, RESOLVED, N/A)')
sec = AOMS_MD[AOMS_MD.find('## 2. Defect resolution register'):AOMS_MD.find('## 3. New defects')]
cur, naoms = '', 0
for line in sec.splitlines():
    if line.startswith('### '): cur = line[4:].strip(); W(f'\n### 9.2 {cur}'); continue
    if line.startswith('|') and not re.match(r'^\|\s*[-:]+\s*\|', line):
        c = [x.strip().replace('**', '').replace('\\|', '|') for x in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
        if c[0] in ('Item', '#', 'IDs', 'Q', 'ID'): hdr = c; continue
        naoms += 1; W('- ' + ' | '.join(f'{h}: {v}' for h, v in zip(hdr, c) if v))
W(f'\n- AOMS register rows listed: {naoms}. The review counts 103 defect items across its three defect reports (some rows group several items); summary: 74 closed, 24 still in the code, 3 not reproduced, 2 not applicable.')
W('\n## 9.3 W2a carried-in seed records (earlier IDs confirmed in W2a)')
i = W2A_HTML.find('<h3>Carried-in seed records confirmed in W2a</h3>'); tb = W2A_HTML[i:W2A_HTML.find('</table>', i)]
for r in re.findall(r'<tr>(.*?)</tr>', tb, re.S)[1:]:
    c = [txt(x) for x in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
    W(f"- {c[0]} | severity then: {c[1]} | defect: {c[2]} | position after W2a: {c[3]}")

# ---- 10 pending
W('\n# 10. NOT IN THIS FILE: PENDING WORK-SYSTEM REPORTS (counts AS STATED; not reconciled)')
for p_ in D['pending']:
    W(f"- {p_['ref']} | {p_['name']} | {p_.get('n', '-')} items | {p_.get('sev', '')} | {p_.get('what', '')} | source: {p_.get('src', '')}")
W('\n## 10.1 ID crosswalk for pending R11 findings (id-crosswalk_v1.csv)')
with open(REF / 'id-crosswalk_v1.csv', newline='') as fh:
    for row in csv.DictReader(fh):
        W('- ' + ' | '.join(f'{k}: {v}' for k, v in row.items() if v))

# ---- 11 open points
W('\n# 11. OPEN POINTS AND BASIS')
W(f"- Compliance gap (critical, CoE team): {D['meta']['complianceGap']['text']} Related: ABS-B12, ABS-P9; BQ-1, PQ-1; also BQ-2 (has a reinstatement booking been sent on 1.0.0.3?), BQ-7 and PQ-6 (does ABS reject or hold out-of-sequence transactions?).")
W('- Host configuration unconfirmed (D18): DotLiquid version and syntax level, filter naming convention, culture, time zone, input binding. Findings tagged host_scope Verify depend on it.')
W('- PAY-BX-01: proven locally on synthetic input only (no real Paycol sample); host test HT-W4-1 settles it. Fault occurs only for an unpaid instalment WITH a last payment date.')
W('- W2b (policy schedules, 37 findings) has not had the independent check. R11 and R13 report 4 Blocking ratings not yet reconciled.')
for x in D['meta']['decisions']:
    W(f"- Decision {x['id']}: {txt(x['text'])}")
rules = (REF / 'AUDIT-RULES.md').read_text()
for dno in ('D14', 'D18', 'D25', 'D26', 'D27', 'D29', 'D30', 'D31'):
    m = re.search(r'^- \*\*' + dno + r' – .*$', rules, re.M)
    if m: W('- Rule ' + m.group(0)[2:].replace('**', ''))
W(f'\n# END OF FILE (AI-REF-LIQ-AUDIT {VERSION}, {DATE})\n')

s = '\n'.join(out)
s = s.replace('\n```yaml\n', '\n').replace('### ' , '### ')
OUT.write_text(s)
# ---- self-checks
assert s.count('\n### ') >= 270
for f in F: assert f'\n### {f["id"]}\n' in s, f['id']
print('wrote', OUT.name, f'{len(s)/1024:.0f} KB', 'records', len(F), 'actions', len(ACT), 'files indexed', len(fidx), 'tokens indexed', len(tidx))
print('owner per report', dict(own), 'host per report', dict(hst))
