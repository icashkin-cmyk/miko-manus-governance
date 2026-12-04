#!/usr/bin/env python3
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1]; E=R/'evidence/governance-v9-repair-20261205-r5'; D=R/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9-repaired-candidate-20261205-r5.md'
def ck(n,c,d): print(f'{n}: {"PASS" if c else "FAIL"} :: {d}'); return c
x=[]
for f in ['v8-to-v9-complete-mapping.jsonl','r2-to-r3-complete-mapping.jsonl','original-demand-to-v8-v9-r2-r3.jsonl']: x.append(ck(f,(E/f).exists(), 'exists'))
sha=hashlib.sha256(D.read_bytes()).hexdigest(); b=json.loads((E/'r5-case-evidence-bundle.json').read_text()); req=['Candidate Document SHA-256','Candidate Path','Test ID','Command','Started At','Ended At','Expected','Actual','Exit Code','stdout','stderr','Evidence Path','Evidence SHA-256','Result','Recovery']; good=len(b)==24 and all(all(k in r for k in req) and r['Candidate Document SHA-256']==sha and sha in r['Actual'] and r['Exit Code']==0 and 'stdout' in r and 'stderr' in r for r in b); x.append(ck('provenance-bound-cases',good,f'cases={len(b)} sha={sha}'))
t=D.read_text(); states=['SAVED','DELIVERED','ACCEPTED','IMPLEMENTED','TESTED','RELEASED','INSTALLED','LOADED','RUNTIME_VERIFIED','PINNED_VERSION_READBACK']; x.append(ck('document',all(s in t for s in states) and t.splitlines()[-1]=='流程鎖：通過 9 項／降級 3 項／UNKNOWN 3 項','states and flow lock'))
print('SUMMARY',json.dumps({'tests':len(x),'pass':sum(x),'fail':len(x)-sum(x)})); raise SystemExit(0 if all(x) else 1)
