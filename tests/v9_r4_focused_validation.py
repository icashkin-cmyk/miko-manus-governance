#!/usr/bin/env python3
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1]; E=R/'evidence/governance-v9-repair-20261205-r4'; D=R/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9-repaired-candidate-20261205-r4.md'
def ck(n,c,d): print(f'{n}: {"PASS" if c else "FAIL"} :: {d}'); return c
x=[]
for f in ['v8-to-v9-complete-mapping.jsonl','r2-to-r3-complete-mapping.jsonl','original-demand-to-v8-v9-r2-r3.jsonl']:
 rows=[json.loads(z) for z in (E/f).read_text().splitlines()]; x.append(ck(f,bool(rows),'rows='+str(len(rows))))
b=json.loads((E/'r4-case-evidence-bundle.json').read_text()); req=['Test ID','Command','Started At','Ended At','Expected','Actual','Exit Code','stdout','stderr','Evidence Path','Evidence SHA-256','Result','Recovery']; good=len(b)==24 and all(all(k in r for k in req) and r['Evidence Path'].startswith('r4-case-evidence-bundle.json#') and r['Exit Code']==0 and r['stdout'] for r in b)
x.append(ck('portable-bundle',good,f'cases={len(b)}'))
t=D.read_text(); states=['SAVED','DELIVERED','ACCEPTED','IMPLEMENTED','TESTED','RELEASED','INSTALLED','LOADED','RUNTIME_VERIFIED','PINNED_VERSION_READBACK']; x.append(ck('document',all(s in t for s in states) and t.splitlines()[-1]=='流程鎖：通過 9 項／降級 3 項／UNKNOWN 3 項','states and flow lock'))
x.append(ck('v8-archive',hashlib.sha256((R/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v8.md').read_bytes()).hexdigest()==hashlib.sha256((R/'archive/project-instructions-v8-original/MIKO-Manus-Governance-Project-Instructions-v8.md').read_bytes()).hexdigest(),'hash equal'))
print('SUMMARY',json.dumps({'tests':len(x),'pass':sum(x),'fail':len(x)-sum(x)})); raise SystemExit(0 if all(x) else 1)
