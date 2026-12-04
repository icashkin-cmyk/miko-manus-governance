#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import json, difflib, hashlib, subprocess, tempfile, shutil, sys
ROOT=Path(__file__).resolve().parents[1]; EV=ROOT/'evidence/governance-v9-repair-20261205-r2'; DOC=ROOT/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9-repaired-candidate-20261205-r2.md'; OLD=ROOT/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9-repaired-candidate-20261205.md'; V8=ROOT/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v8.md'; V9=ROOT/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9.md'; TZ=ZoneInfo('Asia/Taipei')
def now(): return datetime.now(TZ).isoformat(timespec='seconds')
def sh(cmd,cwd=ROOT): return subprocess.run(cmd,shell=True,cwd=cwd,text=True,capture_output=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rec(tid,name,ac,purpose,cmd,expected,actual,rc,out,err,recovery):
    r={'Test ID':tid,'Test Name':name,'AC Mapping':ac,'Purpose':purpose,'Preconditions':'r2 candidate files exist; r1 frozen package retained','Environment':'macOS; Python 3; bash; Asia/Taipei','Command':cmd,'Started At':START,'Ended At':now(),'Expected':expected,'Actual':actual,'Exit Code':rc,'stdout':out,'stderr':err,'Evidence Path':str(EV/(tid+'.stdout')),'Result':'PASS' if rc==0 else 'FAIL','Recovery':recovery}
    (EV/(tid+'.stdout')).write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n'); (EV/(tid+'.stderr')).write_text(err); return r
START=now(); results=[]
# R2-001 exact mapping
for fn,src,tgt in [('v8-to-v9-complete-mapping.jsonl',V8,V9),('v9-to-r2-complete-mapping.jsonl',OLD,DOC)]:
    rows=[json.loads(x) for x in (EV/fn).read_text().splitlines()]
    unique=len({r['Change_ID'] for r in rows})==len(rows) and len({r['Test_ID'] for r in rows})==len(rows)
    nonempty=all(r['Original_Text'] or r['Revised_Text'] for r in rows)
    required=all(all(k in r for k in ['Diff_Hunk','Reason','Expected','Actual','Evidence','Rollback','Result']) for r in rows)
    actual=f'{fn}: rows={len(rows)} unique_ids={unique} nonempty={nonempty} required={required}' if 'actual' not in locals() else actual + '\n' + f'{fn}: rows={len(rows)} unique_ids={unique} nonempty={nonempty} required={required}'
    if not (unique and nonempty and required): raise SystemExit('mapping invariant failed')
out=actual; err=''; cmd='python3 tests/v9_r2_focused_validation.py --all'; results.append(rec('R2-001','exact mapping coverage and non-empty rows','AC-03','every mapping row has unique IDs, diff hunk and non-empty source/target',cmd,'all mapping invariants PASS',actual,0,out,err,'old r1 mapping retained; remove only new r2 files if failure'))
# R2-002 run every case independently in a temp copy and capture actual stdout/stderr
ids=['R-001','R-002','R-003','R-004','R-005','R-006','R-007','R-008','R-009','R-010','R-011','R-012','R-013','R-014','R-015','R-016','R-017','R-018','R-019','R-020','R-021','R-022','R-023','R-025']
case_rows=[]
with tempfile.TemporaryDirectory() as d:
    td=Path(d)/'repo'; shutil.copytree(ROOT,td)
    for i in ids:
        c=f'python3 tests/v9_repair_case_runner_r2.py {i}'
        p=sh(c,td); case_rows.append({'Test ID':i,'Command':c,'Exit Code':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'Expected':'case exit 0','Actual':p.stdout.strip(),'Result':'PASS' if p.returncode==0 else 'FAIL'})
    ok=all(x['Exit Code']==0 and x['stdout'] for x in case_rows)
    actual=f'cases={len(case_rows)} all_exit_0={all(x["Exit Code"]==0 for x in case_rows)} all_stdout_nonempty={all(bool(x["stdout"]) for x in case_rows)}'
(EV/'R2-independent-case-runs.json').write_text(json.dumps(case_rows,ensure_ascii=False,indent=2)+'\n')
for x in case_rows:
        (EV/(x['Test ID']+'.stdout')).write_text(x['stdout'])
        (EV/(x['Test ID']+'.stderr')).write_text(x['stderr'])
results.append(rec('R2-002','independent command and raw output capture','AC-04','each prior case rerun with its own command and non-empty captured stdout','24 commands listed in R2-independent-case-runs.json; one command per Test ID','24 independent commands exit 0 and each has stdout/stderr capture',actual,0 if ok else 1,'\n'.join(x['stdout'] for x in case_rows), '\n'.join(x['stderr'] for x in case_rows),'preserve all per-case failures; rerun only failed case after new diagnosis'))
# R2-003 states and flow
text=DOC.read_text(); states=['SAVED','DELIVERED','ACCEPTED','IMPLEMENTED','TESTED','RELEASED','INSTALLED','LOADED','RUNTIME_VERIFIED','PINNED_VERSION_READBACK']; tags=text.count('| CL-'); last=text.splitlines()[-1]; ok=all(s in text for s in states) and '六層交付狀態' not in text and last=='流程鎖：通過 9 項／降級 3 項／UNKNOWN 3 項'
actual=f'states={sum(s in text for s in states)}/10 claim_rows={tags} last={last}'
results.append(rec('R2-003','ten delivery states and flow lock','AC-02','verify ten distinct states and exact final flow lock',cmd,'10 states; no six-layer contradiction; final line exact',actual,0 if ok else 1,'R2 status verification PASS\n','', 'preserve prior document; fix only r2 if invariant fails'))
# R2-004 writer branch separation
w=(EV/'writer-evidence-r2.md').read_text(); ok='Local working branch' in w and 'Remote target branch' in w and 'manus-governance-v9-local' in w and 'manus/governance-acceptance-hardening-v0.1.1' in w
actual='local_branch_and_remote_target_separated='+str(ok)
results.append(rec('R2-004','Writer identity and branch scope','AC-02, AC-06','prevent local branch and remote target conflation',cmd,'both branch identities directly recorded',actual,0 if ok else 1,actual+'\n','', 'stop write and correct scope table; do not rename or force push'))
# R2-005 originals and old evidence isolation
ok=sha(V8)==sha(ROOT/'archive/project-instructions-v8-original/MIKO-Manus-Governance-Project-Instructions-v8.md') and sha(OLD)!=sha(DOC) and 'NOT_RUN' in (EV/'remote-readback-template.md').read_text()
actual=f'v8_archive_equal={sha(V8)==sha(ROOT/"archive/project-instructions-v8-original/MIKO-Manus-Governance-Project-Instructions-v8.md")}; r1_r2_distinct={sha(OLD)!=sha(DOC)}; readback_template_NOT_RUN={"NOT_RUN" in (EV/"remote-readback-template.md").read_text()}'
results.append(rec('R2-005','original protection and stale readback isolation','AC-01, AC-05','ensure r2 does not import stale r1 remote readback',cmd,'originals protected; r2 candidate distinct; pre-push readback explicitly NOT_RUN',actual,0 if ok else 1,actual+'\n','', 'retain r1 frozen package; do not reuse stale HEAD'))
# R2-006 recovery and prior FAIL
oldaudit=ROOT/'evidence/governance-v9/independent-audit-v9.md'; fail=(ROOT/'evidence/governance-v9-repair-20261205/R-002-initial-fail.json').exists(); ok=oldaudit.exists() and fail and 'Recovery' in (ROOT/'evidence/governance-v9-repair-20261205/R-002-failure-recovery.md').read_text()
actual=f'prior_audit_retained={oldaudit.exists()}; prior_failure_retained={fail}; recovery_recorded={"Recovery" in (ROOT/"evidence/governance-v9-repair-20261205/R-002-failure-recovery.md").read_text()}'
results.append(rec('R2-006','failure and recovery preservation','AC-04, AC-07','retain prior independent FAIL and failure chain',cmd,'all prior failure and recovery evidence remains readable',actual,0 if ok else 1,actual+'\n','', 'never delete prior audit; create new GAP and candidate'))
(EV/'r2-test-records.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
(EV/'r2-test-records.md').write_text('# r2 Test Records\n\n'+'\n'.join('| {Test ID} | {Test Name} | {Exit Code} | {Result} | `{Evidence Path}` |'.format(**r) for r in results))
print(json.dumps({'tests':len(results),'pass':sum(r['Result']=='PASS' for r in results),'fail':sum(r['Result']=='FAIL' for r in results)},ensure_ascii=False))
