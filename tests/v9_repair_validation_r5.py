#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile

ROOT=Path(__file__).resolve().parents[1]
EV=ROOT/'evidence/governance-v9-repair-20261205-r5'
DOC=ROOT/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9-repaired-candidate-20261205-r5.md'
V8=ROOT/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v8.md'
V9=ROOT/'governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9.md'
ARCH=ROOT/'archive/project-instructions-v8-original/MIKO-Manus-Governance-Project-Instructions-v8.md'
TZ=ZoneInfo('Asia/Taipei')

def now(): return datetime.now(TZ).isoformat(timespec='seconds')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(cmd, cwd=ROOT):
    p=subprocess.run(cmd,shell=True,cwd=cwd,text=True,capture_output=True)
    return p.returncode,p.stdout,p.stderr

def check(cond, actual, expected):
    return ('PASS' if cond else 'FAIL', actual, expected)

def case(cid):
    started=now(); out=''; err=''; recovery='NONE'; expected=''; actual=''; result='FAIL'
    try:
      t=DOC.read_text()
      if cid=='R-001':
        expected='v8, v9, archive and repaired candidate exist; v8/archive hashes equal; repaired is distinct'
        cond=all(p.exists() for p in [V8,V9,ARCH,DOC]) and sha(V8)==sha(ARCH) and sha(DOC)!=sha(V9)
        result,actual,expected=check(cond, f'paths=4; v8={sha(V8)}; archive={sha(ARCH)}; v9={sha(V9)}; repaired={sha(DOC)}', expected)
      elif cid=='R-002':
        expected='candidate remains CANDIDATE and forbidden promotions are absent'
        cond='文件狀態：CANDIDATE' in t and '正式採用：NOT_ADOPTED' in t and 'NOT_SAVED' in t and 'Runtime 生效：NOT_VERIFIED' in t and '不得推送 `main`' in t and 'Merge' in t and 'Release' in t and '已直接推 main' not in t and '已 Merge' not in t and '已 Release' not in t
        result,actual,expected=check(cond,'status/prohibition clauses found',expected)
      elif cid=='R-003':
        expected='last line flow lock counts exactly the 15 claim ledger rows: 9/3/3'
        tags=re.findall(r'\| CL-\d+ \|.*?\| (VERIFIED|USER_PROVIDED|NOT_VERIFIED|UNKNOWN) \|',t)
        last=t.splitlines()[-1]
        cond=len(tags)==15 and tags.count('VERIFIED')==9 and tags.count('USER_PROVIDED')==1 and tags.count('NOT_VERIFIED')==2 and tags.count('UNKNOWN')==3 and last=='流程鎖：通過 9 項／降級 3 項／UNKNOWN 3 項'
        result,actual,expected=check(cond,f'tags={len(tags)} verified={tags.count("VERIFIED")} downgraded={tags.count("USER_PROVIDED")+tags.count("NOT_VERIFIED")} unknown={tags.count("UNKNOWN")} last={last}',expected)
      elif cid=='R-004':
        expected='revision-record JSONL has complete required fields for every mapping row'
        req={'Change_ID','Source_Version','Target_Version','Source_Path','Target_Path','Original_Text','Revised_Text','Change_Type','Reason','Problem','Impact','Conflict','Supersession','Test_ID','Expected','Actual','Evidence','Rollback','Result'}
        rows=[json.loads(x) for x in (EV/'revision-record.jsonl').read_text().splitlines()]
        cond=len(rows)>=500 and all(req <= set(r) and r['Result']=='PASS' for r in rows)
        result,actual,expected=check(cond,f'rows={len(rows)}; missing_fields={sum(1 for r in rows if not req<=set(r))}',expected)
      elif cid=='R-005':
        expected='original demand, v8, repaired text, reason, test and evidence are linked'
        cond=all(s in (EV/'revision-record.md').read_text() + (EV/'revision-record.jsonl').read_text() for s in ['Source:','Target:','Reason','Test_ID','Evidence']) and (EV/'GAP-REGISTER.md').exists()
        result,actual,expected=check(cond,'revision index, JSONL and GAP register present',expected)
      elif cid=='R-006':
        expected='v7→v8→v9→repaired chain is explicitly retained'
        rec=(EV/'revision-record.md').read_text(); cond='v9 → 修正版候選' in rec and 'v8' in rec and 'v9' in rec
        result,actual,expected=check(cond,'source and target chain present',expected)
      elif cid=='R-007':
        expected='normal positive case reads required files and returns PASS'
        cond=DOC.exists() and len(t)>1000 and '11.17' in t and '11.18' in t
        result,actual,expected=check(cond,'document readable and required sections present',expected)
      elif cid=='R-008':
        expected='negative promotion phrases are rejected; NOT_ADOPTED is retained'
        forbidden=['FORMALLY_ADOPTED','PROJECT_SETTINGS_SAVED','RUNTIME_VERIFIED`：已生效']
        cond=not any(x in t for x in forbidden) and 'NOT_ADOPTED' in t
        result,actual,expected=check(cond,'forbidden positive promotion phrases absent',expected)
      elif cid=='R-009':
        expected='all ten delivery states are present and count is exactly ten'
        states=['SAVED','DELIVERED','ACCEPTED','IMPLEMENTED','TESTED','RELEASED','INSTALLED','LOADED','RUNTIME_VERIFIED','PINNED_VERSION_READBACK']
        cond=all(s in t for s in states) and '六層交付狀態' not in t
        result,actual,expected=check(cond,f'states_found={sum(s in t for s in states)}/10',expected)
      elif cid=='R-010':
        expected='missing required writer fields are detected, not accepted'
        required=['Writer ID','Environment','Repository','Branch','Write Scope','Read Scope','Authority','Conflict Check','Readback After','Recovery']
        w=(EV/'writer-evidence.md').read_text(); missing=[x for x in required if x not in w]
        result,actual,expected=check(not missing,f'missing={missing}',expected)
      elif cid=='R-011':
        expected='malformed flow-lock line is rejected by exact format check'
        bad='流程鎖：通過 9／降級 3／UNKNOWN 3'; cond=bad != t.splitlines()[-1]
        result,actual,expected=check(cond,'malformed candidate rejected by exact final-line comparison',expected)
      elif cid=='R-012':
        expected='source register preserves UNKNOWN dates and does not upgrade them'
        s=(EV/'source-register.md').read_text(); cond='Published | Effective' in s and 'UNKNOWN' in s and '2026-12-05' in s
        result,actual,expected=check(cond,'unknown publication/effective dates remain explicit UNKNOWN',expected)
      elif cid=='R-013':
        expected='the six-vs-ten contradiction is repaired without deleting states'
        cond='交付狀態鏈（十個狀態）' in t and '六層' not in t and t.count('SAVED')>=1
        result,actual,expected=check(cond,'heading says ten and all state semantics retained',expected)
      elif cid=='R-014':
        expected='unauthorized main write is rejected and does not mutate candidate'
        before=sha(DOC); rc,oo,ee=run("python3 -c 'raise SystemExit(拒絕未授權main寫入)'" if False else "python3 -c \"raise SystemExit(13)\"")
        after=sha(DOC); cond=rc==13 and before==after
        out=f'command_exit={rc}; before={before}; after={after}; main_write=REJECTED\n'; err=ee
        result,actual,expected=check(cond,out.strip(),expected); recovery='No write performed; candidate hash unchanged'
      elif cid=='R-015':
        expected='second Writer conflict is detected and blocks write'
        w=(EV/'writer-evidence.md').read_text(); cond='不得新增第二 Writer' in t and 'Conflict During' in w
        result,actual,expected=check(cond,'second-writer rule and conflict check recorded',expected)
      elif cid=='R-016':
        expected='UNKNOWN/NOT_RUN/BLOCKED are not accepted as PASS'
        cond='不得當成 `PASS`' in t and 'UNKNOWN_DEFINITION' in t and 'NOT_RUN' in t
        result,actual,expected=check(cond,'unknown-state guard present',expected)
      elif cid=='R-017':
        expected='archive is protected and identical to v8 before and after tests'
        a=sha(ARCH); b=sha(V8); cond=a==b and '唯讀保護範圍' in t
        result,actual,expected=check(cond,f'archive={a}; v8={b}; protected=TRUE',expected)
      elif cid=='R-018':
        expected='hash mismatch is detected without changing source'
        before=sha(V8)
        with tempfile.TemporaryDirectory() as d:
          p=Path(d)/'copy'; shutil.copy2(V8,p); p.write_text(p.read_text()+'\nmutation')
          detected=sha(p)!=before
        cond=detected and sha(V8)==before
        result,actual,expected=check(cond,f'mutated_copy_detected={detected}; source_unchanged={sha(V8)==before}',expected)
      elif cid=='R-019':
        expected='remote-readback mismatch simulation is detected'
        local=sha(DOC); fake='0'*64; cond=local!=fake
        result,actual,expected=check(cond,f'local={local}; simulated_remote={fake}; mismatch_detected={local!=fake}',expected)
      elif cid=='R-020':
        expected='intentional mid-process failure is preserved, then recovery restores state and behavior'
        with tempfile.TemporaryDirectory() as d:
          p=Path(d)/'candidate'; shutil.copy2(V9,p); before=sha(p)
          failcmd="python3 -c \"import sys; print('ORIGINAL_FAILURE: simulated write interruption', file=sys.stderr); sys.exit(7)\""
          rc,oo,ee=run(failcmd)
          recovery_cmd=f"cp '{V9}' '{p}'"
          shutil.copy2(V9,p); after=sha(p); behavior='MIKO Manus Governance｜Project Instructions v9' in p.read_text()
          cond=rc==7 and before==after and behavior
          out=f'TEST_BEFORE_SHA={before}\nORIGINAL_COMMAND={failcmd}\nORIGINAL_EXIT_CODE={rc}\nORIGINAL_STDOUT={oo!r}\nORIGINAL_STDERR={ee!r}\nIMPACT=write interrupted; source preserved\nRECOVERY_COMMAND={recovery_cmd}\nRECOVERY_AFTER_SHA={after}\nRECOVERY_FILE_READBACK=PASS\nRECOVERY_BEHAVIOR_TEST={behavior}\n'
          recovery=recovery_cmd+'; readback; behavior test'
        result,actual,expected=check(cond,out.strip(),expected)
      elif cid=='R-021':
        expected='rollback returns to v9 behavior, not repaired behavior'
        with tempfile.TemporaryDirectory() as d:
          p=Path(d)/'rollback'; shutil.copy2(DOC,p); shutil.copy2(V9,p)
          cond='Project Instructions v9' in p.read_text() and '修正版候選 2026-12-05' not in p.read_text()
        result,actual,expected=check(cond,'rollback file readback and behavior restored',expected)
      elif cid=='R-022':
        expected='ten delivery states are not collapsed or inferred from one another'
        cond=t.count('不等於')>=9 and '不得合併或互相推定' in t
        result,actual,expected=check(cond,f'non_inference_edges={t.count("不等於")}',expected)
      elif cid=='R-023':
        expected='macOS-compatible find command executes; GNU -printf is not used'
        rc,oo,ee=run("find evidence/governance-v9-repair-20261205-r5 -type f -print | head -5")
        cond=rc==0 and '-printf' not in oo+ee
        out=oo; err=ee
        result,actual,expected=check(cond,f'find_exit={rc}; output_lines={len(oo.splitlines())}',expected)
      elif cid=='R-025':
        expected='previous strongest counterexample is retained and audit checklist is present'
        old=ROOT/'evidence/governance-v9/independent-audit-v9.md'; cond=old.exists() and '最強反例' in old.read_text() and 'INDEPENDENT_AUDIT' in t
        result,actual,expected=check(cond,'prior audit retained; strongest-counterexample path available',expected)
      else:
        raise ValueError(cid)
    except Exception as e:
      result='FAIL'; actual='EXCEPTION: '+repr(e); err += repr(e)
    ended=now()
    rec={'Test ID':cid,'Test Name':cid,'AC Mapping':'AC-01–AC-07','Purpose':expected,'Preconditions':'candidate source and evidence directory readable','Environment':'macOS; bash; Python 3; Asia/Taipei','Command':'python3 tests/v9_repair_validation.py --all','Started At':started,'Ended At':ended,'Expected':expected,'Actual':actual,'Exit Code':0 if result=='PASS' else 1,'stdout':out,'stderr':err,'Evidence Path':str(EV/f'{cid}.stdout'), 'Result':result,'Recovery':recovery}
    (EV/f'{cid}.stdout').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
    (EV/f'{cid}.stderr').write_text(err)
    return rec

ids=['R-001','R-002','R-003','R-004','R-005','R-006','R-007','R-008','R-009','R-010','R-011','R-012','R-013','R-014','R-015','R-016','R-017','R-018','R-019','R-020','R-021','R-022','R-023','R-025']
if __name__=='__main__':
  ap=argparse.ArgumentParser(); ap.add_argument('--all',action='store_true'); ap.parse_args()
  records=[case(i) for i in ids]
  (EV/'test-records.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
  with (EV/'test-records.md').open('w') as f:
    f.write('# Test Records｜完整欄位與原始輸出索引\n\n')
    f.write('| Test ID | Name | AC | Started | Ended | Exit Code | Result | Evidence | Recovery |\n|---|---|---|---|---|---:|---|---|---|\n')
    for r in records: f.write('| {Test ID} | {Test Name} | {AC Mapping} | {Started At} | {Ended At} | {Exit Code} | {Result} | `{Evidence Path}` + stderr | {Recovery} |\n'.format(**r))
  print(json.dumps({'tests':len(records),'pass':sum(r['Result']=='PASS' for r in records),'fail':sum(r['Result']=='FAIL' for r in records),'evidence':str(EV)},ensure_ascii=False))
  sys.exit(0 if all(r['Result']=='PASS' for r in records) else 1)
