#!/usr/bin/env python3
from pathlib import Path
import json,hashlib,difflib,subprocess
R=Path(__file__).resolve().parents[1]; E=R/'evidence/governance-v9-repair-20261205-r3'; D=R/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9-repaired-candidate-20261205-r3.md'
def ok(name,cond,detail):
 print(f'{name}: {"PASS" if cond else "FAIL"} :: {detail}')
 return cond
checks=[]
# mapping
for f in ['v8-to-v9-complete-mapping.jsonl','r2-to-r3-complete-mapping.jsonl']:
 rows=[json.loads(x) for x in (E/f).read_text().splitlines()]
 fields=['Change_ID','Test_ID','Original_Text','Revised_Text','Evidence','Expected','Actual','Result','Rollback']
 checks.append(ok(f, bool(rows) and all(all(k in r for k in fields) for r in rows) and all(r['Original_Text']!='' and r['Revised_Text']!='' for r in rows), f'rows={len(rows)} unique_change={len({r["Change_ID"] for r in rows})==len(rows)}'))
rows=[json.loads(x) for x in (E/'original-demand-to-v8-v9-r2-r3.jsonl').read_text().splitlines()]
fields=['Demand_ID','Original_Demand','v8_Clause','v9_Clause','r2_Clause','r3_Clause','Change_ID','Test_ID','Evidence','Expected','Actual','Result','Rollback']
checks.append(ok('original-demand-chain',len(rows)==12 and all(all(k in r for k in fields) and all(r[k]!='' for k in fields) for r in rows) and len({r['Demand_ID'] for r in rows})==12,'12 complete demand rows'))
# cases
rows=json.loads((E/'r3-independent-case-runs.json').read_text()); required=['Test ID','Command','Started At','Ended At','Expected','Actual','Exit Code','stdout','stderr','Evidence Path','Result','Recovery']
checks.append(ok('r3-independent-case-runs',len(rows)==24 and all(all(k in r for k in required) and r['Exit Code']==0 and Path(R/r['Evidence Path']).exists() for r in rows),f'cases={len(rows)}'))
# doc
text=D.read_text(); states=['SAVED','DELIVERED','ACCEPTED','IMPLEMENTED','TESTED','RELEASED','INSTALLED','LOADED','RUNTIME_VERIFIED','PINNED_VERSION_READBACK']; checks.append(ok('document',all(x in text for x in states) and text.splitlines()[-1]=='流程鎖：通過 9 項／降級 3 項／UNKNOWN 3 項', 'ten states and final flow lock'))
checks.append(ok('v8-archive',hashlib.sha256((R/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v8.md').read_bytes()).hexdigest()==hashlib.sha256((R/'archive/project-instructions-v8-original/MIKO-Manus-Governance-Project-Instructions-v8.md').read_bytes()).hexdigest(),'hash equal'))
print('SUMMARY',json.dumps({'tests':len(checks),'pass':sum(checks),'fail':len(checks)-sum(checks)}))
raise SystemExit(0 if all(checks) else 1)
